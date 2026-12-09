"""CLI.  python -m tools.experiment_orchestrator <command> ...

  plan      <jobset.yaml>                      register jobs (idempotent), print manifest summary
  run       <jobset.yaml> [--executor local|kaggle] [--max-ticks N] [--sleep S] [--dry-run]
            dispatch/monitor/collect until all jobs are terminal; safe to kill and re-run (= resume)
  status    <jobset.yaml>                      counts planned/submitted/queued/running/validated/failed + failures
  cancel    <jobset.yaml> <job_id> [--reason R] stop a job (kills a local process group) and mark it cancelled
  preflight [--kaggle]                         env, git, data checksum, CLI version, auth (no secret is printed)
"""
from __future__ import annotations

import argparse
import json
import sys

from .orchestrator import Orchestrator, load_cfg
from .spec import ROOT, git_dirty, git_head, sha256_file


def preflight(kaggle: bool) -> dict:
    rep = {"git_head": git_head(), "dirty_tracked": git_dirty(["src", "experiments", "tools", "configs", "data/raw"])}
    data = ROOT / "data/raw/IndianLiverPatientDataset(ILPD).csv"
    rep["ilpd_sha256_ok"] = sha256_file(data).startswith("087742ae")
    try:
        import importlib
        rep["research_env"] = {m: importlib.import_module(m).__version__ for m in ("torch", "sklearn", "pennylane")}
    except Exception as e:  # noqa: BLE001
        rep["research_env"] = f"unavailable: {e!r}"
    if kaggle:
        from .executors import KaggleExecutor
        try:
            rep["kaggle"] = KaggleExecutor(load_cfg().get("executors", {}).get("kaggle", {})).preflight()
        except Exception as e:  # noqa: BLE001
            rep["kaggle"] = {"ok": False, "error": f"{type(e).__name__}: {str(e)[:300]}"}
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(prog="experiment_orchestrator")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("plan", "run", "status"):
        p = sub.add_parser(c)
        p.add_argument("jobset")
        p.add_argument("--executor", default=None)
        p.add_argument("--max-ticks", type=int, default=None)
        p.add_argument("--sleep", type=float, default=15)
        p.add_argument("--dry-run", action="store_true")
    p = sub.add_parser("cancel")
    p.add_argument("jobset")
    p.add_argument("job_id")
    p.add_argument("--reason", default="cancelled by operator")
    p = sub.add_parser("preflight")
    p.add_argument("--kaggle", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "preflight":
        print(json.dumps(preflight(a.kaggle), indent=1))
        return
    if a.cmd == "cancel":
        orch = Orchestrator(a.jobset)
        print(a.job_id, orch.cancel(a.job_id, a.reason), "-> cancelled")
        return
    orch = Orchestrator(a.jobset, executor=a.executor, dry_run=a.dry_run)
    if a.cmd == "plan":
        for jid, j in orch.store.jobs().items():
            m = j["manifest"]
            print(f"{jid:45s} {j['state']:12s} prio={m['priority']:3d} exec={m['executor']:6s} deps={m['depends_on']}")
    elif a.cmd == "status":
        print(json.dumps(orch.report(), indent=1, default=str))
    else:
        rep = orch.run(max_ticks=1 if a.dry_run else a.max_ticks, sleep_s=a.sleep)
        print(json.dumps(rep, indent=1, default=str))


if __name__ == "__main__":
    sys.exit(main())
