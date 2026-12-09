"""Durable job state (V3.2 §18.6): one JSON state file per jobset (atomic replace) + append-only event log.

State is written *before* and *after* every dispatch, so a crashed/killed orchestrator can be resumed: on resume,
jobs in an active state are reconciled with the executor (local pid / Kaggle kernel status) before anything is
re-submitted. Both files live in experiments/registry/state/ and are committed, so a handoff carries the queue.
No credential is ever written here.
"""
from __future__ import annotations

import fcntl
import json
import os
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STATE_DIR = ROOT / "experiments/registry/state"

# lifecycle: planned -> dispatching -> submitted -> queued -> running -> finished -> validated
#                                   \-> failed / cancelled / timed_out (-> retry_wait -> planned)
ACTIVE = {"dispatching", "submitted", "queued", "running"}
TERMINAL_OK = {"validated"}
TERMINAL_BAD = {"failed_final", "cancelled"}
ALL_STATES = ["planned", "blocked", "dispatching", "submitted", "queued", "running", "finished", "validated",
              "retry_wait", "failed", "failed_final", "cancelled", "timed_out"]


def now() -> float:
    return time.time()


def iso(t: float | None = None) -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t if t is not None else now()))


class Store:
    def __init__(self, jobset: str, state_dir: Path = STATE_DIR):
        self.jobset = jobset
        state_dir.mkdir(parents=True, exist_ok=True)
        self.path = state_dir / f"{jobset}.state.json"
        self.events = state_dir / f"{jobset}.events.jsonl"
        self.data = json.loads(self.path.read_text()) if self.path.exists() else {
            "jobset": jobset, "created": iso(), "jobs": {}, "executors": {}}

    # ---------------- single-writer lock ----------------
    def acquire_lock(self):
        """Exclusive, non-blocking: two orchestrator processes must never write the same jobset state."""
        self._lockf = open(self.path.with_suffix(".lock"), "w")
        try:
            fcntl.flock(self._lockf, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as e:
            raise RuntimeError(f"another orchestrator process holds {self.jobset}; stop it first") from e

    # ---------------- persistence ----------------
    def save(self):
        self.data["updated"] = iso()
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.data, indent=1, sort_keys=True, default=str))
        os.replace(tmp, self.path)

    def log(self, job_id: str | None, event: str, **kw):
        rec = {"t": iso(), "job_id": job_id, "event": event, **kw}
        with open(self.events, "a") as f:
            f.write(json.dumps(rec, default=str) + "\n")

    # ---------------- jobs ----------------
    def jobs(self) -> dict:
        return self.data["jobs"]

    def get(self, job_id: str) -> dict | None:
        return self.data["jobs"].get(job_id)

    def upsert_planned(self, manifest: dict) -> bool:
        """Register a job if new. Returns True if newly added. Existing jobs (same id = same config hash) are kept."""
        jid = manifest["job_id"]
        if jid in self.data["jobs"]:
            self.data["jobs"][jid]["manifest"] = manifest  # refresh non-hashed fields (priority, notes, commit)
            return False
        self.data["jobs"][jid] = {"state": "planned", "manifest": manifest, "attempts": 0, "history": [],
                                  "planned_at": iso()}
        self.log(jid, "planned", name=manifest["name"])
        return True

    def transition(self, job_id: str, state: str, **info):
        assert state in ALL_STATES, state
        j = self.data["jobs"][job_id]
        prev = j["state"]
        j["state"] = state
        j.setdefault("history", []).append({"t": iso(), "from": prev, "to": state,
                                            **{k: v for k, v in info.items() if k in ("reason", "error")}})
        j.setdefault("run", {}).update({k: v for k, v in info.items() if k not in ("reason", "error")})
        if "error" in info:
            j["last_error"] = info["error"]
        self.log(job_id, "state", frm=prev, to=state, **info)
        self.save()

    def by_state(self, *states) -> list[str]:
        return [k for k, v in self.data["jobs"].items() if v["state"] in states]

    def counts(self) -> dict:
        c = {s: 0 for s in ALL_STATES}
        for v in self.data["jobs"].values():
            c[v["state"]] += 1
        return {k: v for k, v in c.items() if v}

    # ---------------- executor-level state (e.g. verified quota, cooldown) ----------------
    def executor_state(self, name: str) -> dict:
        return self.data["executors"].setdefault(name, {})
