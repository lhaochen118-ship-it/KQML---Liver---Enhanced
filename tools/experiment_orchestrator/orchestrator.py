"""Scheduler / job queue / monitor / collector (V3.2 §18.3-18.7).

One `tick()`:
  1. reconcile + poll every active job (local pid / Kaggle status), with per-job exponential poll backoff;
  2. finished jobs -> collect -> validate (schema, rows, checksum) -> copy to dest -> 'validated' + results manifest;
  3. failures -> bounded retry (retry_wait with backoff) or failed_final; quota -> requeue + executor cooldown;
     auth -> executor blocked (blocker, no further dispatch);
  4. dispatch ready jobs (all deps validated) by priority into free slots (backfill), writing state before and after.
`run()` repeats ticks until every job is terminal or `max_ticks` is reached; state is durable, so the process can be
killed and resumed at any time (`resume` = run again: active jobs are reconciled first, never blindly re-submitted).
"""
from __future__ import annotations

import json
import shutil
import time
from pathlib import Path

import yaml

from .executors import AuthError, FatalError, QuotaError, TransientError, _rel, make_executor
from .spec import ROOT, JobSpec, OutputSpec, git_head, load_jobset
from .store import ACTIVE, Store, iso, now
from .validate import validate_output

MANIFEST_DIR = ROOT / "results/manifest"
DEFAULT_CFG = ROOT / "configs/execution.yaml"


def load_cfg(path: Path = DEFAULT_CFG) -> dict:
    cfg = yaml.safe_load(path.read_text()) if path.exists() else {}
    kag = cfg.get("executors", {}).get("kaggle", {})
    if isinstance(kag.get("owner"), list):
        raise ValueError("executors.kaggle.owner must be ONE account (multi-account pooling is not allowed, §18.2)")
    return cfg


def _spec_from_manifest(m: dict) -> JobSpec:
    m = dict(m)
    outs = [OutputSpec(**o) for o in m.pop("outputs", [])]
    for k in ("job_id", "config_hash"):
        m.pop(k, None)
    return JobSpec(outputs=outs, **m)


class Orchestrator:
    def __init__(self, jobset_path: str | Path, executor: str | None = None, cfg_path: Path = DEFAULT_CFG,
                 dry_run: bool = False, cfg: dict | None = None, state_dir: Path | None = None,
                 manifest_dir: Path | None = None):
        self.cfg = cfg if cfg is not None else load_cfg(cfg_path)
        self.jobset, specs = load_jobset(jobset_path)
        self.store = Store(self.jobset, state_dir) if state_dir else Store(self.jobset)
        self.manifest_dir = manifest_dir or MANIFEST_DIR
        self.dry_run = dry_run
        ex_cfg = self.cfg.get("executors", {})
        names = [executor] if executor else [n for n, c in ex_cfg.items() if c.get("enabled", n == "local")]
        self.executors = {n: make_executor(n, ex_cfg) for n in names}
        pol = self.cfg.get("policy", {})
        self.poll_initial = float(pol.get("poll_initial_s", 30))
        self.poll_max = float(pol.get("poll_max_s", 600))
        self.retry_base = float(pol.get("retry_backoff_base_s", 120))
        self.quota_cooldown = float(pol.get("quota_cooldown_s", 900))
        head = git_head()
        for s in specs:
            if not s.commit:
                s.commit = head
            self.store.upsert_planned(s.manifest())
        self.store.save()

    # ------------------------------------------------------------------ helpers
    def spec(self, jid: str) -> JobSpec:
        return _spec_from_manifest(self.store.get(jid)["manifest"])

    def _deps_ok(self, jid: str) -> bool:
        names = {v["manifest"]["name"]: v["state"] for v in self.store.jobs().values()}
        return all(names.get(d) == "validated" for d in self.store.get(jid)["manifest"]["depends_on"])

    def _pick_executor(self, s: JobSpec):
        cands = [self.executors[s.executor]] if s.executor in self.executors else (
            list(self.executors.values()) if s.executor == "any" else [])
        for ex in cands:
            if ex.free_slots(self.store) > 0:
                return ex
        return None

    # ------------------------------------------------------------------ main loop
    def tick(self) -> dict:
        st = self.store
        # 1-3: monitor active jobs
        for jid in st.by_state(*ACTIVE, "finished"):
            j = st.get(jid)
            run = j.get("run", {})
            ex = self.executors.get(run.get("executor"))
            if ex is None:
                continue  # executor not enabled in this process; leave untouched
            if j["state"] != "finished" and now() < run.get("next_poll", 0):
                continue
            s = self.spec(jid)
            try:
                state, info = (("finished", {}) if j["state"] == "finished" else ex.poll(s, run))
            except TransientError as e:
                st.log(jid, "poll_transient", error=str(e))
                run["poll_interval"] = min(self.poll_max, 2 * run.get("poll_interval", self.poll_initial))
                run["next_poll"] = now() + run["poll_interval"]
                st.save()
                continue
            except AuthError as e:
                self._auth_block(ex, str(e))
                continue
            if state in ("queued", "running", "submitted"):
                if state != j["state"]:
                    st.transition(jid, state, **info)
                run["poll_interval"] = min(self.poll_max, 1.5 * run.get("poll_interval", self.poll_initial))
                run["next_poll"] = now() + run["poll_interval"]
                st.save()
            elif state == "finished":
                if j["state"] != "finished":
                    st.transition(jid, "finished", finished_at=now(), **info)
                self._collect(jid, s, ex)
            else:  # failed / cancelled / timed_out
                st.transition(jid, state if state != "cancelled" else "cancelled", ended_at=now(), **info)
                if state != "cancelled":
                    self._retry_or_fail(jid, s, info.get("error", state))
        # retry_wait -> planned when backoff elapsed
        for jid in st.by_state("retry_wait"):
            if now() >= st.get(jid).get("retry_at", 0):
                st.transition(jid, "planned", reason="retry backoff elapsed")
        # 4: dispatch by priority (backfill free slots)
        ready = sorted((jid for jid in st.by_state("planned") if self._deps_ok(jid)),
                       key=lambda k: (-st.get(k)["manifest"]["priority"], k))
        for jid in ready:
            s = self.spec(jid)
            ex = self._pick_executor(s)
            if ex is None:
                continue
            if self.dry_run:
                st.log(jid, "dry_run_would_dispatch", executor=ex.name)
                continue
            j = st.get(jid)
            j["attempts"] += 1
            st.transition(jid, "dispatching", executor=ex.name, attempt=j["attempts"])
            try:
                run = ex.submit(s, j["attempts"], st) if ex.name == "kaggle" else ex.submit(s, j["attempts"])
            except QuotaError as e:
                j["attempts"] -= 1
                st.executor_state(ex.name)["cooldown_until"] = now() + self.quota_cooldown
                st.transition(jid, "planned", reason="quota/rate limit; requeued", error=str(e))
                continue
            except AuthError as e:
                j["attempts"] -= 1
                st.transition(jid, "planned", reason="auth error; requeued", error=str(e))
                self._auth_block(ex, str(e))
                continue
            except TransientError as e:
                st.transition(jid, "failed", error=str(e))
                self._retry_or_fail(jid, s, str(e))
                continue
            except FatalError as e:
                st.transition(jid, "failed", error=str(e))
                self._retry_or_fail(jid, s, str(e), fatal=True)
                continue
            run.update(poll_interval=self.poll_initial, next_poll=now() + self.poll_initial, submitted_at=iso())
            st.get(jid)["run"] = run
            st.transition(jid, "submitted" if ex.name == "kaggle" else "running", **{"executor": ex.name})
        return self.report()

    def _auth_block(self, ex, msg: str):
        es = self.store.executor_state(ex.name)
        es.update(auth_blocked=True, auth_error=msg[:300], auth_blocked_at=iso())
        self.store.log(None, "executor_auth_blocked", executor=ex.name)
        self.store.save()

    def _retry_or_fail(self, jid: str, s: JobSpec, err: str, fatal: bool = False):
        j = self.store.get(jid)
        if not fatal and j["attempts"] <= s.max_retries:
            delay = self.retry_base * 2 ** (j["attempts"] - 1)
            j["retry_at"] = now() + delay
            self.store.transition(jid, "retry_wait", reason=f"retry in {delay:.0f}s", error=err[:500])
        else:
            self.store.transition(jid, "failed_final", reason="fatal" if fatal else "max retries", error=err[:500])

    def _collect(self, jid: str, s: JobSpec, ex):
        st = self.store
        try:
            files = ex.collect(s, st.get(jid)["run"])
        except (FatalError, TransientError) as e:
            st.transition(jid, "failed", error=f"collect: {e}")
            self._retry_or_fail(jid, s, str(e), fatal=isinstance(e, FatalError))
            return
        checks = []
        for o in s.outputs:
            f = files.get(o.remote)
            v = validate_output(Path(f) if f else Path("/nonexistent"), o)
            checks.append(v)
            if v["ok"] and ex.name != "local":
                dest = ROOT / (o.dest or o.remote)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, dest)
                v["stored_at"] = _rel(dest)
        ok = all(c["ok"] for c in checks)
        self.manifest_dir.mkdir(parents=True, exist_ok=True)
        man = {"job": s.manifest(), "run": st.get(jid)["run"], "validated": ok, "checks": checks, "at": iso()}
        (self.manifest_dir / f"{jid}.json").write_text(json.dumps(man, indent=1, default=str))
        if ok:
            st.transition(jid, "validated", validated_at=now())
        else:
            errs = "; ".join(e for c in checks for e in c["errors"])
            st.transition(jid, "failed", error=f"validation: {errs}")
            self._retry_or_fail(jid, s, errs)

    def run(self, max_ticks: int | None = None, sleep_s: float = 15, verbose: bool = True) -> dict:
        self.store.acquire_lock()
        n = 0
        while True:
            rep = self.tick()
            n += 1
            if verbose:
                print(json.dumps({"t": iso(), **rep["counts"]}), flush=True)
            live = self.store.by_state(*ACTIVE, "finished", "retry_wait", "planned")
            blocked = all(self.store.executor_state(e).get("auth_blocked") for e in self.executors)
            if not live or (max_ticks and n >= max_ticks) or (blocked and not self.store.by_state(*ACTIVE)):
                return rep
            time.sleep(sleep_s)

    def cancel(self, job_id: str, reason: str = "cancelled by operator") -> str:
        """Stop a job (local: kill its process group; Kaggle: the public CLI cannot cancel -> record only)."""
        self.store.acquire_lock()
        j = self.store.get(job_id)
        if j is None:
            raise KeyError(job_id)
        run = j.get("run", {})
        ex = self.executors.get(run.get("executor"))
        if ex is not None and j["state"] in ACTIVE:
            ex.cancel(run)
        self.store.transition(job_id, "cancelled", reason=reason)
        return j["state"]

    # ------------------------------------------------------------------ reporting (§18.7)
    def report(self) -> dict:
        st = self.store
        c = st.counts()
        jobs = st.jobs().values()
        submitted = sum(1 for j in jobs if j.get("attempts", 0) > 0)
        cpu_s = 0.0
        for j in jobs:
            r = j.get("run", {})
            if j["state"] == "validated" and r.get("started") and r.get("finished_at"):
                cpu_s += (r["finished_at"] - r["started"]) * float(j["manifest"].get("resources", {}).get("cpus", 1))
        return {"jobset": self.jobset, "counts": {"planned_total": len(st.jobs()), "submitted_ever": submitted, **c},
                "cpu_hours_validated": round(cpu_s / 3600, 3),
                "executors": {k: {kk: vv for kk, vv in st.executor_state(k).items() if "error" not in kk}
                              for k in self.executors},
                "failures": {k: v.get("last_error", "")[:200] for k, v in st.jobs().items()
                             if v["state"] in ("failed_final", "retry_wait")}}
