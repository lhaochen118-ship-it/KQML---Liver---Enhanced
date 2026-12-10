#!/usr/bin/env python3
"""Autonomous experiment orchestrator (Master Prompt V3.2 §18.2) — local CPU + Kaggle CPU backends.

Lifecycle of a job: manifest -> plan (deterministic jobs) -> bundle (code+data at a fixed commit, embedded in a
self-contained kernel script) -> submit (local process or `kaggle kernels push`) -> monitor (poll with backoff)
-> collect (download, verify job_meta.json, merge files into the repo) -> recover (classify failures, bounded retry)
-> resume (all state is an append-only event log in experiments/job_registry.jsonl; nothing lives only in memory).

Commands (run from the repo root with the project venv):
  orch.py plan     [--exp E]                 list jobs, units and estimates; nothing is submitted
  orch.py status                             per-experiment and per-backend state (replayed from the registry)
  orch.py run      [--backend local|kaggle|auto] [--local-slots N] [--once] [--max-hours H] [--exp E ...]
                                             scheduler loop: reconcile -> collect -> retry -> fill free slots
  orch.py accounts                           check Kaggle credentials of the authorised accounts (no submission)
  orch.py smoke    [--backend local|kaggle]  tiny end-to-end job (manifest experiment SMOKE)
  orch.py retry JOB_ID                       allow a job that needs attention to be scheduled again
  orch.py cancel JOB_ID                      mark a job cancelled (local process is killed)
  orch.py report                             write reports/compute_utilization.md
Credentials: never stored in the repo. See scripts/orchestration/README.md.
"""
from __future__ import annotations

import argparse
import base64
import fnmatch
import glob
import hashlib
import io
import itertools
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tarfile
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "configs" / "experiment_manifest.yaml"
ACCOUNTS = [ROOT / "configs" / "kaggle_accounts.yaml", ROOT / "configs" / "kaggle_accounts.local.yaml"]
REGISTRY = ROOT / "experiments" / "job_registry.jsonl"
RESOURCES = ROOT / "experiments" / "kaggle_resources.json"
WORK = ROOT / ".orch"
TEMPLATE = Path(__file__).with_name("kernel_template.py")
ACTIVE = {"submitted", "queued", "running"}
FINISHED = {"finished", "failed", "cancelled", "lost"}  # kernel/process level; job status is set at collection
RETRIABLE = {"api", "quota", "lost", "dependency", "infra"}
KAGGLE_BIN = str(Path(sys.executable).with_name("kaggle"))


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def ts(s: str) -> float:
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).timestamp()


def git(*args) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True).stdout.strip()


# ----------------------------------------------------------------------------------------------- planner
def load_manifest(path: Path = MANIFEST) -> dict:
    m = yaml.safe_load(path.read_text())
    d = m.get("defaults", {})
    exps = {}
    for eid, e in m["experiments"].items():
        e = {**d, **e, "id": eid}
        keys = list(e.get("matrix", {}).keys())
        combos = list(itertools.product(*[e["matrix"][k] for k in keys])) if keys else [()]
        units = []
        for c in combos:
            vals = dict(zip(keys, c))
            key = "|".join(f"{k}={str(v).replace('/', 'of')}" for k, v in vals.items()) or "all"
            units.append({"key": key, "vals": vals, "command": e["command"].format(cpu="{cpu}", **vals)})
        e["units"] = units
        exps[eid] = e
    return exps


def plan_jobs(exps: dict, only: list[str] | None = None) -> list[dict]:
    jobs = []
    for eid, e in exps.items():
        if only and eid not in only:
            continue
        if not e.get("enabled", True) and not only:
            continue
        k = int(e.get("units_per_job", 1))
        for i in range(0, len(e["units"]), k):
            us = e["units"][i:i + k]
            h = hashlib.sha1(json.dumps([eid, [u["key"] for u in us]]).encode()).hexdigest()[:8]
            jobs.append({"job_id": f"{eid}-{h}", "exp": eid, "units": us, "priority": e.get("priority", 0),
                         "est_min": float(e.get("est_min_per_unit", 10)) * len(us)})
    return jobs


# ---------------------------------------------------------------------------------------------- registry
def log_event(**ev):
    ev = {"ts": now(), **ev}
    REGISTRY.parent.mkdir(parents=True, exist_ok=True)
    with open(REGISTRY, "a") as f:
        f.write(json.dumps(ev, sort_keys=True) + "\n")
    return ev


def replay() -> dict:
    """job_id -> {"runs": {run_id: {...latest fields...}}, "reset_after": attempt, "cancelled": bool}."""
    jobs: dict = {}
    if not REGISTRY.exists():
        return jobs
    for line in REGISTRY.read_text().splitlines():
        if not line.strip():
            continue
        ev = json.loads(line)
        j = jobs.setdefault(ev["job_id"], {"runs": {}, "reset_after": 0, "cancelled": False})
        if ev["event"] == "reset":
            j["reset_after"] = ev.get("attempt", 0)
            j["cancelled"] = False
            continue
        if ev["event"] == "job_cancelled":
            j["cancelled"] = True
            continue
        r = j["runs"].setdefault(ev["run_id"], {"events": []})
        r["events"].append((ev["event"], ev["ts"]))
        for k, v in ev.items():
            if k not in ("event", "ts"):
                r[k] = v
        if ev["event"] in ACTIVE | FINISHED:
            r["state"] = ev["event"]
        if ev["event"] == "collected":
            r["collected"] = True
        if ev["event"] in ("collect_failed", "submit_failed"):
            r["collect_failed"] = True
            r["state"] = r.get("state") if ev["event"] == "collect_failed" else "submit_failed"
    return jobs


def job_state(j: dict | None, max_attempts: int) -> tuple[str, int]:
    """-> (state, next_attempt). state in done|active|pending|attention|cancelled."""
    if not j:
        return "pending", 1
    if j["cancelled"]:
        return "cancelled", 0
    runs = sorted(j["runs"].values(), key=lambda r: r["attempt"])
    if any(r.get("collected") and r.get("job_status") == "succeeded" for r in runs):
        return "done", 0
    if any(r.get("state") in ACTIVE or (r.get("state") in FINISHED and not r.get("collected")
                                         and not r.get("collect_failed")) for r in runs):
        return "active", 0
    last = runs[-1] if runs else None
    n = max([r["attempt"] for r in runs] + [0])
    counted = [r for r in runs if r["attempt"] > j["reset_after"]
               and not (r.get("state") == "submit_failed" and r.get("failure_class") in RETRIABLE)]
    if last and last["attempt"] > j["reset_after"]:
        cls = last.get("failure_class")
        if cls and cls not in RETRIABLE:
            return "attention", 0
        if len(counted) >= max_attempts:
            return "attention", 0
    return "pending", n + 1


# ------------------------------------------------------------------------------------------------ bundle
def bundle_bytes(paths: list[str], extra_files: list[Path]) -> tuple[bytes, dict]:
    files = set()
    for p in paths:
        for f in glob.glob(str(ROOT / p), recursive=True):
            fp = Path(f)
            if fp.is_dir():
                files |= {x for x in fp.rglob("*") if x.is_file() and "__pycache__" not in x.parts}
            elif fp.is_file():
                files.add(fp)
    files |= {f for f in extra_files if f.is_file()}
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz", compresslevel=9) as tf:
        for f in sorted(files):
            ti = tf.gettarinfo(str(f), arcname=str(f.relative_to(ROOT)))
            ti.mtime, ti.uid, ti.gid, ti.uname, ti.gname = 0, 0, 0, "", ""
            with open(f, "rb") as fh:
                tf.addfile(ti, fh)
    rel = sorted(str(f.relative_to(ROOT)) for f in files)
    tracked = [r for r in rel if not any(fnmatch.fnmatch(r, g) for g in ("experiments/*/runs/*", "*.jsonl"))]
    dirty = bool(git("status", "--porcelain", "--", *tracked)) if tracked else False
    info = {"commit": git("rev-parse", "HEAD"), "dirty": dirty, "n_files": len(rel),
            "files_sha256": hashlib.sha256("".join(rel).encode()).hexdigest()[:16]}
    return buf.getvalue(), info


def make_kernel(job: dict, exp: dict, attempt: int, backend: str, cpu: int, allow_dirty: bool,
                account: dict | None = None) -> tuple[Path, dict]:
    run_id = f"{job['job_id']}-a{attempt}"
    seeds = []
    if exp.get("seed_collected", False):
        # seed_pattern (per-unit format string, e.g. "runs/{dataset}_{arm}_n{n}_r{rep}.jsonl") ships only this job's own
        # collected outputs; without it every collected file is shipped, which can exceed Kaggle's script size limit.
        pats = ([exp["seed_pattern"].format(**u.get("vals", {})) for u in job["units"]] if exp.get("seed_pattern")
                else exp.get("collect", []))
        for pattern in pats:
            seeds += [Path(f) for f in glob.glob(str(ROOT / pattern), recursive=True)]
    raw, info = bundle_bytes(exp.get("bundle", []) + exp.get("bundle_extra", []), seeds)
    if info["dirty"] and backend == "kaggle" and not allow_dirty:
        raise RuntimeError("bundle files have uncommitted changes; commit first (or --allow-dirty)")
    spec = {"run_id": run_id, "job_id": job["job_id"], "exp": job["exp"], "attempt": attempt, "backend": backend,
            "cpu": cpu, "units": job["units"], "collect": exp.get("collect", []),
            "timeout_min": exp.get("timeout_min", 600), "bundle_info": info}
    sha = hashlib.sha256(raw).hexdigest()
    b64 = base64.b64encode(raw).decode()
    code = (TEMPLATE.read_text().replace("__BUNDLE_B64__", b64).replace("__BUNDLE_SHA__", sha)
            .replace("__SPEC_JSON__", json.dumps(spec)).replace("__PIP_JSON__", json.dumps(exp.get("pip", [])))
            .replace("__PIP_UNINSTALL_JSON__", json.dumps(exp.get("pip_uninstall", [])))
            .replace("__RUN_ID__", run_id).replace("__COMMIT__", info["commit"] + (" (dirty)" if info["dirty"] else "")))
    lim = float(exp.get("max_script_mb", 2.0))  # E044_B: a ~6 MB script was refused by Kaggle (SaveKernel 400)
    if backend == "kaggle" and len(code) > lim * 2**20:
        raise RuntimeError(f"bundle too large: script {len(code) / 2**20:.1f} MB > {lim} MB "
                           "(use seed_pattern / seed_collected: false or trim bundle_extra)")
    kdir = WORK / "runs" / run_id / "kernel"
    if kdir.exists():
        shutil.rmtree(kdir)
    kdir.mkdir(parents=True)
    (kdir / "kqml_job.py").write_text(code)
    slug = re.sub(r"[^a-z0-9-]", "-", f"kqml-{run_id}".lower())[:50].strip("-")
    if account:
        (kdir / "kernel-metadata.json").write_text(json.dumps({
            "id": f"{account['username']}/{slug}", "title": slug, "code_file": "kqml_job.py", "language": "python",
            "kernel_type": "script", "is_private": True, "enable_gpu": False, "enable_tpu": False,
            "enable_internet": bool(exp.get("pip")), "dataset_sources": [], "competition_sources": [],
            "kernel_sources": [], "model_sources": []}, indent=2))
    meta = {"run_id": run_id, "slug": slug, "bundle_sha256": sha, "kernel_bytes": len(code), **info}
    return kdir, meta


# ---------------------------------------------------------------------------------------------- backends
class LocalBackend:
    """Runs the generated kernel script locally (KQML_EMULATE=1: no pip, project venv) as a detached process."""
    name = "local"

    def __init__(self, slots: int, cpu: int):
        self.slots, self.cpu = slots, cpu

    def capacity(self, active_runs: list[dict]) -> list[tuple[str | None, int]]:
        n = sum(1 for r in active_runs if r.get("backend") == "local")
        return [(None, max(0, self.slots - n))]

    def submit(self, kdir: Path, run_id: str, account=None) -> dict:
        rdir = kdir.parent
        env = {**os.environ, "KQML_EMULATE": "1", "KQML_WORK": str(rdir)}
        log = open(rdir / "process.log", "w")
        p = subprocess.Popen([sys.executable, str(kdir / "kqml_job.py")], cwd=rdir, env=env, stdout=log,
                             stderr=subprocess.STDOUT, start_new_session=True)
        (rdir / "pid").write_text(str(p.pid))
        return {"pid": p.pid}

    def poll(self, run: dict) -> tuple[str, str]:
        rdir = WORK / "runs" / run["run_id"]
        if (rdir / "out" / "bootstrap.json").exists():
            return "finished", ""
        try:  # reap finished children of this orchestrator process
            while os.waitpid(-1, os.WNOHANG)[0] > 0:
                pass
        except ChildProcessError:
            pass
        try:
            pid = int((rdir / "pid").read_text())
            os.kill(pid, 0)
            # zombie check: /proc/<pid>/stat state 'Z' means finished but not reaped
            st = Path(f"/proc/{pid}/stat")
            if st.exists() and st.read_text().split(")")[-1].split()[0] == "Z":
                return "lost", "zombie without output"
            return "running", ""
        except (FileNotFoundError, ProcessLookupError, ValueError):
            return "lost", "process gone without output (container restarted?)"

    def fetch(self, run: dict) -> Path:
        return WORK / "runs" / run["run_id"] / "out"

    def cancel(self, run: dict):
        try:
            os.killpg(int((WORK / "runs" / run["run_id"] / "pid").read_text()), signal.SIGTERM)
        except Exception:
            pass


class KaggleBackend:
    """Kaggle CPU kernels through the official CLI. One token per account, injected per subprocess only."""
    name = "kaggle"
    STATUS = {"CANCEL_REQUESTED": "cancelled", "CANCEL_ACKNOWLEDGED": "cancelled", "ERROR": "failed",
              "COMPLETE": "finished", "RUNNING": "running", "QUEUED": "queued", "NEW": "queued"}

    def __init__(self, accounts: list[dict], min_interval: float = 2.0):
        self.accounts = {a["alias"]: a for a in accounts}
        self.min_interval, self.last_call = min_interval, {}

    def _env(self, acc: dict) -> dict:
        cfg = WORK / "kaggle_cfg" / acc["alias"]
        cfg.mkdir(parents=True, exist_ok=True)
        env = {k: v for k, v in os.environ.items() if not k.startswith("KAGGLE_")}
        env["KAGGLE_CONFIG_DIR"] = str(acc.get("config_dir") or cfg)
        if acc.get("token_env") and os.environ.get(acc["token_env"]):
            env["KAGGLE_API_TOKEN"] = os.environ[acc["token_env"]]
        return env

    def _call(self, acc: dict, *args, timeout=300) -> tuple[int, str]:
        delay = 0.0
        for attempt in range(5):
            wait = self.min_interval - (time.time() - self.last_call.get(acc["alias"], 0)) + delay
            if wait > 0:
                time.sleep(wait)
            self.last_call[acc["alias"]] = time.time()
            try:
                p = subprocess.run([KAGGLE_BIN, *args], env=self._env(acc), capture_output=True, text=True,
                                   timeout=timeout)
                out = (p.stdout + p.stderr).strip()
            except subprocess.TimeoutExpired:
                p, out = None, "timeout calling kaggle CLI"
            if p is not None and not re.search(r"(?i)\b(429|502|503)\b|too many requests|temporarily unavailable", out):
                return p.returncode, out
            delay = min(300, 15 * 2 ** attempt)  # bounded exponential backoff on rate limits / transient errors
        return 1, out

    @staticmethod
    def usable(acc: dict) -> bool:
        has_cred = bool(acc.get("token_env") and os.environ.get(acc["token_env"])) or bool(
            acc.get("config_dir") and Path(acc["config_dir"]).exists())
        return bool(acc.get("authorized")) and has_cred and bool(acc.get("username"))

    def capacity(self, active_runs: list[dict]) -> list[tuple[str | None, int]]:
        out = []
        for alias, a in self.accounts.items():
            if not self.usable(a) or a.get("paused_until", 0) > time.time():
                continue
            n = sum(1 for r in active_runs if r.get("backend") == "kaggle" and r.get("account") == alias)
            out.append((alias, max(0, int(a.get("max_slots", 1)) - n)))
        return out

    def submit(self, kdir: Path, run_id: str, account: str | None = None) -> dict:
        acc = self.accounts[account]
        rc, out = self._call(acc, "kernels", "push", "-p", str(kdir))
        m = re.search(r"kaggle\.com/code/([^/\s]+/[^/\s.,]+)", out)
        if rc != 0 or not (m or re.search(r"(?i)successfully pushed", out)):
            raise RuntimeError(f"push failed: {out[-600:]}")
        ref = m.group(1) if m else json.loads((kdir / "kernel-metadata.json").read_text())["id"]
        v = re.search(r"version\s+(\d+)", out, re.I)
        return {"kernel_ref": ref, "kernel_version": int(v.group(1)) if v else None}

    def poll(self, run: dict) -> tuple[str, str]:
        acc = self.accounts.get(run.get("account"))
        if acc is None or not self.usable(acc):
            return "unknown", "no credentials for this account in the current environment"
        rc, out = self._call(acc, "kernels", "status", run["kernel_ref"])
        if rc != 0:
            return "unknown", out[-300:]
        m = re.search(r'status\s+"?(?:KernelWorkerStatus\.)?([A-Z_]+)', out, re.I)
        st = self.STATUS.get(m.group(1).upper()) if m else None
        return (st or "unknown"), out[-200:]

    def fetch(self, run: dict) -> Path:
        acc = self.accounts[run["account"]]
        rdir = WORK / "runs" / run["run_id"]
        dl = rdir / "download"
        if dl.exists():
            shutil.rmtree(dl)
        dl.mkdir(parents=True)
        rc, out = self._call(acc, "kernels", "output", run["kernel_ref"], "-p", str(dl), timeout=1800)
        if rc != 0:
            raise RuntimeError(f"output download failed: {out[-400:]}")
        metas = list(dl.rglob("job_meta.json"))
        if not metas:
            rc2, logs = self._call(acc, "kernels", "logs", run["kernel_ref"])
            (rdir / "kaggle_logs.txt").write_text(logs)
            raise RuntimeError("no job_meta.json in kernel output")
        return metas[0].parent

    def cancel(self, run: dict):
        pass  # the CLI has no cancel command; the run is left to finish and its result ignored


# --------------------------------------------------------------------------------------------- collector
def classify(meta: dict, text: str = "") -> str:
    blob = text + json.dumps(meta)[-20000:]
    if meta.get("bootstrap_error") and "pip" in meta["bootstrap_error"]:
        return "dependency"
    if re.search(r"MemoryError|Killed|out of memory|OOM", blob):
        return "ram"
    if re.search(r"TIMEOUT after|TimeoutExpired", blob):
        return "timeout"
    if re.search(r"ModuleNotFoundError|ImportError|No module named", blob):
        return "dependency"
    if re.search(r"(?i)quota|session count|maximum.*sessions", blob):
        return "quota"
    if re.search(r"bundle too large", blob):
        return "bundle"
    if re.search(r"ConnectionError|HTTPError|Temporary failure", blob):
        return "infra"
    return "code"


def merge_into_repo(out_dir: Path, run_id: str) -> list[str]:
    changed = []
    files = out_dir / "files"
    if not files.exists():
        return changed
    for f in sorted(p for p in files.rglob("*") if p.is_file()):
        rel = f.relative_to(files)
        dst = ROOT / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if f.suffix == ".jsonl":  # append-only results: union of lines, original order kept
            old = dst.read_text().splitlines() if dst.exists() else []
            seen = set(old)
            new = [ln for ln in f.read_text().splitlines() if ln.strip() and ln not in seen]
            if new:
                with open(dst, "a") as fh:
                    if old and not dst.read_text().endswith("\n"):
                        fh.write("\n")
                    fh.write("\n".join(new) + "\n")
                changed.append(f"{rel} (+{len(new)} lines)")
        elif not dst.exists():
            shutil.copy2(f, dst)
            changed.append(str(rel))
        elif dst.read_bytes() != f.read_bytes():
            alt = dst.with_name(f"{dst.stem}.{run_id}{dst.suffix}")
            shutil.copy2(f, alt)
            changed.append(f"{alt.relative_to(ROOT)} (conflict copy)")
    return changed


# --------------------------------------------------------------------------------------------- scheduler
def load_token_file():
    """Load KAGGLE_API_TOKEN__<ALIAS>=... lines from a private file outside the repo (never printed/logged)."""
    f = Path(os.environ.get("KQML_TOKENS_FILE", Path.home() / ".config" / "kqml" / "kaggle_tokens.env"))
    if f.exists():
        for line in f.read_text().splitlines():
            k, _, v = line.strip().partition("=")
            if k.startswith("KAGGLE_API_TOKEN__") and v and k not in os.environ:
                os.environ[k] = v


def load_accounts() -> list[dict]:
    load_token_file()
    accs = []
    for p in ACCOUNTS:
        if p.exists():
            accs += (yaml.safe_load(p.read_text()) or {}).get("accounts", [])
    for a in accs:
        if not a.get("username") and a.get("username_env"):
            a["username"] = os.environ.get(a["username_env"])
        a.setdefault("token_env", f"KAGGLE_API_TOKEN__{a['alias'].upper()}")
    return accs


def active_runs(state: dict) -> list[dict]:
    return [r for j in state.values() for r in j["runs"].values() if r.get("state") in ACTIVE]


def scheduler_pass(exps, jobs, backends: dict, args, all_jobs=None) -> dict:
    state = replay()
    stats = {"submitted": 0, "collected": 0, "failed": 0, "active": 0}
    by_id = {j["job_id"]: j for j in jobs}
    # 1) reconcile active runs
    for r in active_runs(state):
        be = backends.get(r["backend"])
        if be is None:
            continue
        st, detail = be.poll(r)
        if st in ("queued", "running") and st != r.get("state"):
            log_event(event=st, job_id=r["job_id"], run_id=r["run_id"], attempt=r["attempt"])
        elif st in FINISHED:  # job success is decided only at collection (job_meta.json)
            log_event(event=st, job_id=r["job_id"], run_id=r["run_id"], attempt=r["attempt"], detail=detail[-300:])
    # 2) collect finished runs
    state = replay()
    for j in state.values():
        for r in j["runs"].values():
            if r.get("state") not in FINISHED or r.get("collected") or r.get("collect_failed"):
                continue
            be = backends.get(r["backend"])
            if be is None:
                continue
            if r["state"] in ("lost", "cancelled"):
                log_event(event="collect_failed", job_id=r["job_id"], run_id=r["run_id"], attempt=r["attempt"],
                          failure_class="lost" if r["state"] == "lost" else "infra", job_status="failed")
                stats["failed"] += 1
                continue
            try:
                out = be.fetch(r)
                meta = json.loads((out / "job_meta.json").read_text())
                boot = json.loads((out / "bootstrap.json").read_text()) if (out / "bootstrap.json").exists() else {}
                changed = merge_into_repo(out, r["run_id"])
                status = meta.get("status", "failed")
                fc = None if status == "succeeded" else classify({**meta, **boot})
                exp = exps.get(r["exp"], {})
                if status == "succeeded" and exp.get("collect") and meta.get("n_files", 0) == 0:
                    status, fc = "failed", "code"  # verification: a successful job must produce output files
                log_event(event="collected", job_id=r["job_id"], run_id=r["run_id"], attempt=r["attempt"],
                          job_status=status, failure_class=fc, changed=changed[:50], seconds=meta.get("seconds"),
                          unit_seconds=[u.get("seconds") for u in meta.get("units", [])],
                          env=meta.get("env", {}).get("packages"), python=meta.get("env", {}).get("python"),
                          boot_seconds=boot.get("seconds"))
                stats["collected"] += 1
                stats["failed"] += status != "succeeded"
            except Exception as e:  # noqa: BLE001 — recorded and retried by policy
                log_event(event="collect_failed", job_id=r["job_id"], run_id=r["run_id"], attempt=r["attempt"],
                          failure_class="api", job_status="failed", detail=repr(e)[-400:])
                stats["failed"] += 1
    # 3) fill free slots with ready jobs (priority, then longest-first)
    state = replay()
    all_jobs = all_jobs or jobs
    done_exps = {e for e in exps if all(job_state(state.get(j["job_id"]), exps[e].get("max_attempts", 3))[0] == "done"
                                        for j in all_jobs if j["exp"] == e)}
    ready = []
    for j in jobs:
        e = exps[j["exp"]]
        st, nxt = job_state(state.get(j["job_id"]), int(e.get("max_attempts", 3)))
        if st == "pending" and all(d in done_exps for d in e.get("depends_on", [])):
            ready.append((j, nxt))
    ready.sort(key=lambda t: (-t[0]["priority"], -t[0]["est_min"]))
    act = active_runs(state)
    for bname, be in backends.items():
        if args.max_submit is not None and stats["submitted"] >= args.max_submit:
            break
        for alias, free in be.capacity(act):
            while free > 0 and ready:
                j, attempt = ready.pop(0)
                e = exps[j["exp"]]
                cpu = int(e.get("cpu_local", 1)) if bname == "local" else int(e.get("cpu", 4))
                try:
                    acc = be.accounts[alias] if bname == "kaggle" else None
                    kdir, kmeta = make_kernel(j, e, attempt, bname, cpu, args.allow_dirty, acc)
                    info = be.submit(kdir, kmeta["run_id"], alias)
                    log_event(event="submitted", job_id=j["job_id"], exp=j["exp"], attempt=attempt, backend=bname,
                              account=alias, cpu=cpu, units=[u["key"] for u in j["units"]], est_min=j["est_min"],
                              **kmeta, **info)
                    stats["submitted"] += 1
                    free -= 1
                    act.append({"backend": bname, "account": alias})
                except Exception as ex:  # noqa: BLE001
                    fc = classify({}, repr(ex))
                    log_event(event="submit_failed", job_id=j["job_id"], run_id=f"{j['job_id']}-a{attempt}", exp=j["exp"],
                              attempt=attempt, backend=bname, account=alias, failure_class=fc,
                              detail=repr(ex)[-600:], job_status="failed")
                    if fc == "quota" and bname == "kaggle":
                        be.accounts[alias]["paused_until"] = time.time() + 600
                        break
    stats["active"] = len(active_runs(replay()))
    return stats


# --------------------------------------------------------------------------------------------------- CLI
def summarize(exps, jobs):
    state = replay()
    rows = {}
    for j in jobs:
        st, _ = job_state(state.get(j["job_id"]), int(exps[j["exp"]].get("max_attempts", 3)))
        rows.setdefault(j["exp"], {}).setdefault(st, 0)
        rows[j["exp"]][st] += 1
    return rows


def cmd_report(exps, jobs):
    state = replay()
    lines = ["# Compute utilization (tự sinh bởi `scripts/orchestration/orch.py report`; không sửa tay)", "",
             f"Cập nhật: {now()} · nguồn: `experiments/job_registry.jsonl`", ""]
    per = {}
    t_first, t_last = None, None
    for jid, j in state.items():
        for r in j["runs"].values():
            key = (r.get("backend", "?"), r.get("account") or "-")
            d = per.setdefault(key, {"runs": 0, "ok": 0, "fail": 0, "unit_s": 0.0, "units": 0, "wait": [],
                                     "wall": 0.0, "classes": {}})
            d["runs"] += 1
            times = {}
            for e, t in r["events"]:
                times.setdefault(e, t)
            if r.get("collected"):
                ok = r.get("job_status") == "succeeded"
                d["ok" if ok else "fail"] += 1
                us = [s for s in (r.get("unit_seconds") or []) if s]
                d["unit_s"] += sum(us)
                d["units"] += len(us)
            elif r.get("state") in FINISHED or r.get("collect_failed") or r.get("job_status") == "failed":
                d["fail"] += 1
            if r.get("failure_class"):
                d["classes"][r["failure_class"]] = d["classes"].get(r["failure_class"], 0) + 1
            if "submitted" in times and "running" in times:
                d["wait"].append(ts(times["running"]) - ts(times["submitted"]))
            if "submitted" in times and "collected" in times:
                d["wall"] += ts(times["collected"]) - ts(times["submitted"])
                t_first = min(t_first or 1e18, ts(times["submitted"]))
                t_last = max(t_last or 0, ts(times["collected"]))
    lines += ["| Backend | Account (alias) | Runs | OK | Failed | Units | Unit CPU-h* | Mean queue wait (s) | "
              "Failure classes |", "|---|---|---|---|---|---|---|---|---|"]
    for (b, a), d in sorted(per.items()):
        w = f"{sum(d['wait']) / len(d['wait']):.0f}" if d["wait"] else "-"
        lines.append(f"| {b} | {a} | {d['runs']} | {d['ok']} | {d['fail']} | {d['units']} | "
                     f"{d['unit_s'] / 3600:.2f} | {w} | {d['classes'] or '-'} |")
    span = (t_last - t_first) / 3600 if t_first and t_last else 0
    tot_units = sum(d["units"] for d in per.values())
    lines += ["", f"Wall-clock span (submit đầu → collect cuối): {span:.2f} h; units hoàn thành: {tot_units}; "
              f"throughput: {tot_units / span:.1f} units/h" if span else "Chưa có run hoàn tất.", "",
              "*Unit CPU-h = tổng thời gian chạy của các unit × (CPU mỗi job = 1 với local; Kaggle: 4 lõi/phiên) — "
              "là wall-time của unit, chưa nhân số lõi.", "", "## Trạng thái theo experiment", "",
              "| Experiment | " + " | ".join(["done", "active", "pending", "attention", "cancelled"]) + " |",
              "|---|---|---|---|---|---|"]
    for e, c in summarize(exps, jobs).items():
        lines.append(f"| {e} | " + " | ".join(str(c.get(k, 0)) for k in
                                                ["done", "active", "pending", "attention", "cancelled"]) + " |")
    att = [(jid, r) for jid, j in state.items() for r in j["runs"].values()
           if job_state(j, 3)[0] == "attention" and r.get("job_status") == "failed"]
    if att:
        lines += ["", "## Cần xử lý (attention)", ""] + [f"- `{jid}` {r['run_id']}: {r.get('failure_class')} — "
                                                          f"{str(r.get('detail', ''))[:160]}" for jid, r in att[-20:]]
    out = ROOT / "reports" / "compute_utilization.md"
    out.write_text("\n".join(lines) + "\n")
    print(out)


def cmd_accounts():
    res = {"checked_at": now(), "accounts": []}
    accs = load_accounts()
    be = KaggleBackend(accs)
    for a in accs:
        row = {"alias": a["alias"], "authorized": bool(a.get("authorized")), "max_slots_claimed": a.get("max_slots"),
               "credentials_present": bool(os.environ.get(a["token_env"])) or bool(
                   a.get("config_dir") and Path(a["config_dir"]).exists()),
               "username_known": bool(a.get("username"))}
        if KaggleBackend.usable(a):
            rc, out = be._call(a, "kernels", "list", "--mine", "--page-size", "1")
            row["auth_ok"] = rc == 0 and "Authentication required" not in out
            row["detail"] = out[-200:] if not row["auth_ok"] else ""
        res["accounts"].append(row)
    RESOURCES.write_text(json.dumps(res, indent=2))
    print(json.dumps(res, indent=2))
    if not accs:
        print("No accounts configured: copy configs/kaggle_accounts.example.yaml to configs/kaggle_accounts.local.yaml")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["plan", "status", "run", "accounts", "smoke", "retry", "cancel", "report"])
    ap.add_argument("job", nargs="?")
    ap.add_argument("--manifest", default=str(MANIFEST))
    ap.add_argument("--exp", action="append")
    ap.add_argument("--backend", default="local", choices=["local", "kaggle", "auto"])
    ap.add_argument("--local-slots", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    ap.add_argument("--once", action="store_true", help="one scheduling pass then exit (state persists)")
    ap.add_argument("--max-hours", type=float, default=48)
    ap.add_argument("--poll", type=float, default=30)
    ap.add_argument("--max-submit", type=int, default=None)
    ap.add_argument("--allow-dirty", action="store_true")
    args = ap.parse_args()
    exps = load_manifest(Path(args.manifest))
    only = args.exp
    if args.cmd == "smoke":
        only = ["SMOKE_KAGGLE" if args.backend == "kaggle" else "SMOKE"]
    jobs = plan_jobs(exps, only)
    if args.cmd == "plan":
        for j in jobs:
            print(f"{j['job_id']:<40} prio={j['priority']:<4} est={j['est_min']:.0f}min units={[u['key'] for u in j['units']]}")
        print(f"{len(jobs)} jobs, {sum(len(j['units']) for j in jobs)} units, est {sum(j['est_min'] for j in jobs) / 60:.1f} h (1 slot)")
        return
    if args.cmd == "status":
        for e, c in summarize(exps, jobs).items():
            print(f"{e:<28} {c}")
        for r in active_runs(replay()):
            print("  active:", r["run_id"], r.get("backend"), r.get("account"), r.get("state"), r.get("kernel_ref", ""))
        return
    if args.cmd == "report":
        return cmd_report(exps, plan_jobs(exps, None))
    if args.cmd == "accounts":
        return cmd_accounts()
    if args.cmd in ("retry", "cancel"):
        st = replay().get(args.job)
        if args.cmd == "retry":
            n = max([r["attempt"] for r in st["runs"].values()] + [0]) if st else 0
            log_event(event="reset", job_id=args.job, run_id="-", attempt=n)
        else:
            for r in (st or {"runs": {}})["runs"].values():
                if r.get("state") in ACTIVE and r.get("backend") == "local":
                    LocalBackend(1, 1).cancel(r)
            log_event(event="job_cancelled", job_id=args.job, run_id="-")
        return
    WORK.mkdir(exist_ok=True)
    lock = WORK / "lock"
    if lock.exists():
        try:
            os.kill(int(lock.read_text()), 0)
            sys.exit(f"another orchestrator (pid {lock.read_text()}) is running")
        except (ProcessLookupError, ValueError):
            pass
    lock.write_text(str(os.getpid()))
    try:
        backends = {}
        if args.backend in ("local", "auto"):
            backends["local"] = LocalBackend(args.local_slots, 1)
        accs = load_accounts()
        if args.backend in ("kaggle", "auto") or any(r.get("backend") == "kaggle" for r in active_runs(replay())):
            backends["kaggle"] = KaggleBackend(accs)
            if args.backend == "kaggle" and not any(KaggleBackend.usable(a) for a in accs):
                print("WARNING: no usable Kaggle account (authorized + username + token env var); see README")
        if args.backend == "kaggle":
            backends.pop("local", None)
        t_end = time.time() + args.max_hours * 3600
        while True:
            s = scheduler_pass(exps, jobs, backends, args, plan_jobs(exps, None))
            print(now(), s, {e: c for e, c in summarize(exps, jobs).items()}, flush=True)
            pending = any(c.get("pending") for c in summarize(exps, jobs).values())
            if args.once or time.time() > t_end or (s["active"] == 0 and not pending):
                break
            if s["active"] == 0 and pending and s["submitted"] == 0:
                print("pending jobs but no capacity/dependencies satisfied; stopping")
                break
            time.sleep(args.poll)
    finally:
        lock.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
