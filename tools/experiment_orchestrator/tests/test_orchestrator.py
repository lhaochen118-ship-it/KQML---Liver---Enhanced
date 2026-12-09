"""Offline tests of the orchestrator state machine (no network, no credentials).

  .venv/bin/python -m tools.experiment_orchestrator.tests.test_orchestrator

Covers: DAG dependencies + local execution + validation; bounded retry -> failed_final; Kaggle path through a fake
CLI (bundle -> push -> QUEUED -> RUNNING -> COMPLETE -> output -> checksum/job-id/commit checks -> validated);
quota refusal -> requeue + cooldown (no failure counted); resume with a fresh process does not re-push an active
kernel; unverified Kaggle quota => at most 1 active job; multi-account owner list rejected.
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
from pathlib import Path

import yaml

from tools.experiment_orchestrator import executors as exmod
from tools.experiment_orchestrator.orchestrator import Orchestrator, load_cfg
from tools.experiment_orchestrator.spec import ROOT

HERE = Path(__file__).parent
TOY = "tools/experiment_orchestrator/smoke/toy_job.py"


def write_jobset(tmp: Path, name: str, jobs: list[dict], defaults: dict | None = None) -> Path:
    d = {"experiment": "TEST", "hypothesis": "-", "method": "toy", "dataset": "-", "split": "-", "seed": "0",
         "timeout_s": 600, **(defaults or {})}
    p = tmp / f"{name}.yaml"
    p.write_text(yaml.safe_dump({"jobset": name, "defaults": d, "jobs": jobs}))
    return p


def cfg(tmp: Path, kaggle: bool = False) -> dict:
    c = {"executors": {"local": {"enabled": True, "slots": 2, "python": sys.executable, "log_root": str(tmp / "logs")}},
         "policy": {"poll_initial_s": 0, "poll_max_s": 0, "retry_backoff_base_s": 0, "quota_cooldown_s": 0}}
    if kaggle:
        c["executors"]["kaggle"] = {"enabled": True, "cli": str(HERE / "fake_kaggle_cli.py"), "owner": "testowner",
                                    "workdir": str(tmp / "kwork"), "outputs_dir": str(tmp / "kout"),
                                    "min_seconds_between_requests": 0, "pip_pins": []}
    return c


def make(tmp, js, **kw):
    return Orchestrator(js, cfg=kw.pop("c"), state_dir=tmp / "state", manifest_dir=tmp / "manifest", **kw)


def test_local_dag_and_retry(tmp: Path):
    out = tmp / "out"
    js = write_jobset(tmp, "t_local", [
        {"name": "a", "entry": TOY, "args": [str(out / "a.jsonl"), "3"], "executor": "local",
         "outputs": [{"remote": str(out / "a.jsonl"), "expected_rows": 3, "unique_keys": ["i"]}]},
        {"name": "b", "entry": TOY, "args": [str(out / "b.jsonl"), "2"], "executor": "local", "depends_on": ["a"],
         "outputs": [{"remote": str(out / "b.jsonl"), "expected_rows": 2}]},
        {"name": "bad", "entry": TOY, "args": [str(out / "c.jsonl"), "2"], "executor": "local", "max_retries": 1,
         "env": {"TOY_FAIL": "1"}, "outputs": [{"remote": str(out / "c.jsonl")}]},
    ])
    o = make(tmp, js, c=cfg(tmp), executor="local")
    rep = o.run(max_ticks=60, sleep_s=0.2, verbose=False)
    st = {v["manifest"]["name"]: v for v in o.store.jobs().values()}
    assert st["a"]["state"] == "validated", st["a"]
    assert st["b"]["state"] == "validated", st["b"]
    assert st["bad"]["state"] == "failed_final" and st["bad"]["attempts"] == 2, st["bad"]
    order = [json.loads(line) for line in o.store.events.read_text().splitlines()]
    t_a = next(e["t"] for e in order if e.get("to") == "validated" and e["job_id"].startswith("a-"))
    t_b = next(e["t"] for e in order if e.get("to") == "dispatching" and e["job_id"].startswith("b-"))
    assert t_a <= t_b, "dependency violated"
    return rep["counts"]


def test_kaggle_fake(tmp: Path):
    os.environ["FAKE_KAGGLE_ROOT"] = str(tmp / "fake_kaggle")
    os.environ["FAKE_QUOTA_FAIL_FIRST"] = "1"
    exmod.git_dirty = lambda paths: []  # the test tree is being edited; the real run refuses dirty trees
    js = write_jobset(tmp, "t_kaggle", [
        {"name": f"k{i}", "entry": TOY, "args": [f"results/_toy/k{i}.jsonl", "4"], "executor": "kaggle",
         "outputs": [{"remote": f"results/_toy/k{i}.jsonl", "dest": str(tmp / f"dest/k{i}.jsonl"),
                      "expected_rows": 4, "unique_keys": ["i"]}]} for i in range(2)])
    o = make(tmp, js, c=cfg(tmp, kaggle=True), executor="kaggle")
    # tick 1: quota refusal on first push -> requeued, cooldown, nothing failed
    o.tick()
    ev = [json.loads(line) for line in o.store.events.read_text().splitlines()]
    assert any("quota" in str(e.get("reason", "")) for e in ev), "quota refusal not recorded"
    assert not o.store.by_state("failed", "failed_final")
    # next ticks: one job at a time (unverified quota => 1 slot)
    max_active = 0
    o2 = None
    for t in range(40):
        cur = o2 or o
        cur.tick()
        active = cur.store.by_state("dispatching", "submitted", "queued", "running")
        max_active = max(max_active, len(active))
        if t == 2 and o2 is None:  # simulate orchestrator crash + resume from durable state
            o2 = make(tmp, js, c=cfg(tmp, kaggle=True), executor="kaggle")
        if len(cur.store.by_state("validated")) == 2:
            break
    cur = o2 or o
    states = {v["manifest"]["name"]: v["state"] for v in cur.store.jobs().values()}
    assert states == {"k0": "validated", "k1": "validated"}, (states, cur.report())
    assert max_active <= 1, max_active
    fake = json.loads((tmp / "fake_kaggle/state.json").read_text())
    assert fake["pushes"] == 3, f"expected 1 refused + 2 real pushes, got {fake['pushes']} (duplicate push?)"
    for i in range(2):
        rows = (tmp / f"dest/k{i}.jsonl").read_text().splitlines()
        assert len(rows) == 4
    mans = list((tmp / "manifest").glob("*.json"))
    assert len(mans) == 2 and all(json.loads(m.read_text())["validated"] for m in mans)
    return cur.report()["counts"]


def test_owner_list_rejected(tmp: Path):
    p = tmp / "exec.yaml"
    p.write_text(yaml.safe_dump({"executors": {"kaggle": {"owner": ["a", "b"]}}}))
    try:
        load_cfg(p)
    except ValueError:
        return "rejected"
    raise AssertionError("multi-account owner list accepted")


if __name__ == "__main__":
    os.chdir(ROOT)
    for fn in (test_local_dag_and_retry, test_kaggle_fake, test_owner_list_rejected):
        with tempfile.TemporaryDirectory() as d:
            print(fn.__name__, "OK", fn(Path(d)), flush=True)
