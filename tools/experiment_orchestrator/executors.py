"""Executors: LocalExecutor (subprocesses on this machine) and KaggleExecutor (CPU Commit Sessions through the
official Kaggle CLI; V3.2 §18.2-18.3).

Error classes drive the retry policy (§18.6): TransientError -> bounded retry with backoff; QuotaError -> job goes
back to the queue, dispatch pauses (never routed around the quota); AuthError -> stop dispatching, blocker;
FatalError -> job fails (needs a code/data fix), no blind retry.
Credentials: the Kaggle CLI reads them from its own official sources (env KAGGLE_API_TOKEN, or KAGGLE_USERNAME +
KAGGLE_KEY, or ~/.kaggle/). This module never reads, prints or stores a credential value.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

from .spec import ROOT, JobSpec, git_dirty, git_head, sha256_file
from .store import Store, iso, now

LOG_ROOT = ROOT / "results/raw_logs"
BUNDLE_PATHS = ["src", "experiments", "data/raw", "env", "tools"]  # code + data shipped to Kaggle


class TransientError(Exception):
    pass


class QuotaError(Exception):
    pass


class AuthError(Exception):
    pass


class FatalError(Exception):
    pass


def _boot_id() -> str:
    try:
        return Path("/proc/sys/kernel/random/boot_id").read_text().strip()
    except OSError:
        return "unknown"


# ======================================================================================================
class LocalExecutor:
    name = "local"

    def __init__(self, cfg: dict):
        self.slots = int(cfg.get("slots", max(1, (os.cpu_count() or 2) - 1)))
        self.python = cfg.get("python", str(ROOT / ".venv/bin/python"))
        self.threads = str(cfg.get("threads_per_job", 1))
        self.log_root = ROOT / cfg.get("log_root", LOG_ROOT)

    def free_slots(self, store: Store) -> int:
        """Slots are shared by ALL jobsets on this machine: count active local jobs in every state file."""
        busy = 0
        for f in store.path.parent.glob("*.state.json"):
            data = store.data if f == store.path else json.loads(f.read_text())
            for j in data["jobs"].values():
                if j["state"] in ("dispatching", "submitted", "queued", "running") and \
                        j.get("run", {}).get("executor") == self.name and j.get("run", {}).get("boot_id", _boot_id()) == _boot_id():
                    busy += int(j["manifest"].get("resources", {}).get("cpus", 1))
        return max(0, self.slots - busy)

    def submit(self, job: JobSpec, attempt: int) -> dict:
        logdir = self.log_root / job.job_id
        logdir.mkdir(parents=True, exist_ok=True)
        log = logdir / f"attempt{attempt}.log"
        exitf = logdir / f"attempt{attempt}.exit"
        exitf.unlink(missing_ok=True)
        env = {**os.environ, **{k: str(v) for k, v in job.env.items()},
               "OMP_NUM_THREADS": self.threads, "MKL_NUM_THREADS": self.threads, "OPENBLAS_NUM_THREADS": self.threads,
               "ORCH_JOB_ID": job.job_id, "ORCH_CONFIG_HASH": job.config_hash}
        cmd = [self.python, job.entry, *job.args, *job.run_args]
        wrapper = ["bash", "-c", '"$@"; echo $? > "$EXITF"', "_", *cmd]
        with open(log, "ab") as f:
            f.write(f"# {iso()} job={job.job_id} attempt={attempt} cmd={' '.join(cmd)}\n".encode())
            p = subprocess.Popen(wrapper, cwd=ROOT, stdout=f, stderr=subprocess.STDOUT, start_new_session=True,
                                 env={**env, "EXITF": str(exitf)})
        return {"executor": self.name, "pid": p.pid, "boot_id": _boot_id(), "log": _rel(log),
                "exit_file": _rel(exitf), "started": now(), "cmd": cmd}

    def poll(self, job: JobSpec, run: dict) -> tuple[str, dict]:
        exitf = ROOT / run["exit_file"]
        if exitf.exists():
            code = int(exitf.read_text().strip() or -1)
            return ("finished" if code == 0 else "failed"), {"exit_code": code}
        alive = run.get("boot_id") == _boot_id() and Path(f"/proc/{run['pid']}").exists()
        if not alive:
            return "failed", {"error": "process vanished without exit code (container restart?)", "retryable": True}
        if now() - run["started"] > job.timeout_s:
            self.cancel(run)
            return "timed_out", {"error": f"timeout {job.timeout_s}s"}
        return "running", {}

    def cancel(self, run: dict):
        try:
            os.killpg(run["pid"], signal.SIGTERM)
        except (ProcessLookupError, PermissionError):
            pass

    def collect(self, job: JobSpec, run: dict) -> dict[str, Path]:
        return {o.remote: ROOT / o.remote for o in job.outputs}


# ======================================================================================================
_STATUS_RE = re.compile(r'has status "(?:KernelWorkerStatus\.)?([A-Za-z_]+)"')
_VERSION_RE = re.compile(r"[Vv]ersion\s+(\d+)")


class KaggleExecutor:
    """One Kaggle *script* kernel per job: kernel slug derived from the job id (idempotent), private, CPU only.

    Code+data reach the kernel through a private Kaggle dataset `<owner>/<bundle_slug>` built from a clean git
    commit (BUNDLE_MANIFEST.json carries the commit); the kernel refuses to run if the bundle commit differs from the
    job's commit, so a job can never silently run the wrong code version.
    """
    name = "kaggle"
    TERMINAL_MAP = {"COMPLETE": "finished", "ERROR": "failed", "CANCEL_ACKNOWLEDGED": "cancelled",
                    "CANCEL_REQUESTED": "running", "QUEUED": "queued", "RUNNING": "running", "NEW_SCRIPT": "queued"}

    def __init__(self, cfg: dict):
        self.cfg = cfg
        self.cli = cfg.get("cli", "kaggle")
        self.owner = os.environ.get("KAGGLE_OWNER") or cfg.get("owner") or os.environ.get("KAGGLE_USERNAME")
        self.bundle_slug = cfg.get("bundle_slug", "kqml-liver-orch-bundle")
        self.max_concurrency = int(cfg.get("max_concurrency", 5))
        self.work = ROOT / cfg.get("workdir", "kaggle/dist/orchestrator")
        self.out_root = ROOT / cfg.get("outputs_dir", "results/kaggle_outputs")
        self.request_gap = float(cfg.get("min_seconds_between_requests", 2.0))
        self._last_req = 0.0
        self.enable_internet = bool(cfg.get("enable_internet", True))
        self.pip_pins = cfg.get("pip_pins", [])

    # ---------------------------------------------------------------- CLI plumbing
    def _cli(self, *args, timeout=300) -> str:
        wait = self.request_gap - (time.time() - self._last_req)
        if wait > 0:
            time.sleep(wait)
        self._last_req = time.time()
        try:
            p = subprocess.run([self.cli, *args], capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired as e:
            raise TransientError(f"kaggle {args[:2]} timed out") from e
        except FileNotFoundError as e:
            raise FatalError(f"Kaggle CLI not found at {self.cli!r}") from e
        out = (p.stdout or "") + (p.stderr or "")
        low = out.lower()
        if p.returncode != 0 or "error" in low[:200]:
            if any(s in low for s in ("401", "403", "unauthorized", "forbidden", "could not find kaggle.json",
                                      "authenticate", "credentials")):
                raise AuthError(_short(out))
            if any(s in low for s in ("429", "too many requests", "rate limit")):
                raise QuotaError("rate limited: " + _short(out))
            if any(s in low for s in ("maximum number", "concurrent", "quota", "limit exceeded")):
                raise QuotaError(_short(out))
            if any(s in low for s in ("timed out", "connection", "temporarily", "502", "503", "504", "500")):
                raise TransientError(_short(out))
            if p.returncode != 0:
                raise FatalError(_short(out))
        return out

    def free_slots(self, store: Store) -> int:
        es = store.executor_state(self.name)
        if es.get("cooldown_until", 0) > now() or es.get("auth_blocked"):
            return 0
        verified = es.get("verified_quota")  # set by preflight / observed ceiling; None = unverified
        limit = min(self.max_concurrency, verified) if verified else 1  # unverified quota: one job at a time
        busy = len([j for j in store.by_state("dispatching", "submitted", "queued", "running")
                    if store.get(j).get("run", {}).get("executor") == self.name])
        return max(0, limit - busy)

    def slug(self, job: JobSpec) -> str:
        s = re.sub(r"[^a-z0-9-]", "-", f"orch-{job.job_id}".lower())
        return re.sub(r"-+", "-", s)[:50].strip("-")

    # ---------------------------------------------------------------- preflight
    def preflight(self) -> dict:
        rep = {"cli": shutil.which(self.cli) or self.cli, "owner": self.owner}
        rep["cli_version"] = self._cli("--version").strip()
        has_cred = bool(os.environ.get("KAGGLE_API_TOKEN") or (os.environ.get("KAGGLE_USERNAME")
                        and os.environ.get("KAGGLE_KEY")) or Path("~/.kaggle/kaggle.json").expanduser().exists()
                        or Path("~/.kaggle/access_token").expanduser().exists())
        rep["credential_source_present"] = has_cred  # presence only, never the value
        if not self.owner:
            raise FatalError("Kaggle owner unknown: set KAGGLE_OWNER or executors.kaggle.owner")
        rep["auth_check"] = _short(self._cli("kernels", "list", "--mine", "--page-size", "1"))
        return rep

    # ---------------------------------------------------------------- bundle (code + data as private dataset)
    def ensure_bundle(self, store: Store, commit: str) -> str:
        es = store.executor_state(self.name)
        if es.get("bundle_commit") == commit:
            return commit
        dirty = git_dirty(BUNDLE_PATHS)
        if dirty:
            raise FatalError(f"refusing to bundle a dirty tree (commit first): {dirty[:5]}")
        dist = self.work / "bundle"
        if dist.exists():
            shutil.rmtree(dist)
        dist.mkdir(parents=True)
        for rel in BUNDLE_PATHS:
            src = ROOT / rel
            shutil.copytree(src, dist / rel, ignore=shutil.ignore_patterns(
                "__pycache__", "*.pyc", "*.jsonl", "*.log", "runs", "catboost_info", "state", "tests"))
        files = {str(p.relative_to(dist)): sha256_file(p) for p in sorted(dist.rglob("*")) if p.is_file()}
        (dist / "BUNDLE_MANIFEST.json").write_text(json.dumps({"git_commit": commit, "files": files}, indent=1))
        (dist / "dataset-metadata.json").write_text(json.dumps({
            "title": "KQML-Liver orchestrator bundle", "id": f"{self.owner}/{self.bundle_slug}",
            "licenses": [{"name": "other"}],
            "description": "Code + public ILPD (UCI) for KQML-Liver-Enhanced experiments; private."}, indent=1))
        if not es.get("bundle_created"):
            out = self._cli("datasets", "create", "-p", str(dist), "-r", "zip", timeout=900)
            es["bundle_created"] = True
        else:
            out = self._cli("datasets", "version", "-p", str(dist), "-r", "zip", "-m", commit, timeout=900)
        es.update(bundle_commit=commit, bundle_pushed_at=iso(), bundle_push_msg=_short(out))
        store.save()
        return commit

    # ---------------------------------------------------------------- dispatch / monitor / collect
    def kernel_dir(self, job: JobSpec) -> Path:
        d = self.work / "kernels" / self.slug(job)
        d.mkdir(parents=True, exist_ok=True)
        template = (Path(__file__).parent / "kaggle_kernel_template.py").read_text()
        job_blob = json.dumps({**job.manifest(), "pip_pins": self.pip_pins}, default=str)
        (d / "run_job.py").write_text(template.replace("__JOB_JSON__", repr(job_blob)))
        (d / "kernel-metadata.json").write_text(json.dumps({
            "id": f"{self.owner}/{self.slug(job)}", "title": self.slug(job), "code_file": "run_job.py",
            "language": "python", "kernel_type": "script", "is_private": True, "enable_gpu": False,
            "enable_tpu": False, "enable_internet": self.enable_internet,
            "dataset_sources": [f"{self.owner}/{self.bundle_slug}"], "competition_sources": [],
            "kernel_sources": []}, indent=1))
        return d

    def remote_status(self, job: JobSpec) -> tuple[str | None, str]:
        try:
            out = self._cli("kernels", "status", f"{self.owner}/{self.slug(job)}")
        except FatalError as e:
            if "404" in str(e) or "not found" in str(e).lower():
                return None, str(e)
            raise
        m = _STATUS_RE.search(out)
        return (m.group(1).upper() if m else None), _short(out)

    def submit(self, job: JobSpec, attempt: int, store: Store) -> dict:
        self.ensure_bundle(store, job.commit)
        # idempotency: if this exact kernel is already queued/running remotely, adopt it instead of re-pushing
        st, _ = self.remote_status(job)
        if st in ("QUEUED", "RUNNING", "NEW_SCRIPT"):
            return {"executor": self.name, "kernel": f"{self.owner}/{self.slug(job)}", "adopted": True,
                    "started": now()}
        d = self.kernel_dir(job)
        out = self._cli("kernels", "push", "-p", str(d), "-t", str(job.timeout_s), timeout=600)
        m = _VERSION_RE.search(out)
        return {"executor": self.name, "kernel": f"{self.owner}/{self.slug(job)}",
                "version": int(m.group(1)) if m else None, "push_msg": _short(out), "started": now()}

    def poll(self, job: JobSpec, run: dict) -> tuple[str, dict]:
        st, msg = self.remote_status(job)
        if st is None:
            return "submitted", {"status_msg": msg}
        state = self.TERMINAL_MAP.get(st, "running")
        info = {"remote_status": st}
        if state == "failed":
            info["error"] = msg
        if state in ("running", "queued") and now() - run.get("started", now()) > job.timeout_s + 3600:
            return "timed_out", {"error": "exceeded timeout + 1h grace", **info}
        return state, info

    def collect(self, job: JobSpec, run: dict) -> dict[str, Path]:
        dest = self.out_root / job.job_id
        if dest.exists():
            shutil.rmtree(dest)
        dest.mkdir(parents=True)
        self._cli("kernels", "output", run["kernel"], "-p", str(dest), "-o", timeout=1800)
        try:
            (dest / "kernel.log").write_text(self._cli("kernels", "logs", run["kernel"], timeout=600))
        except Exception as e:  # logs are best-effort
            (dest / "kernel.log.error").write_text(repr(e))
        res_file = next(dest.rglob("JOB_RESULT.json"), None)
        if res_file is None:
            raise FatalError("JOB_RESULT.json missing from kernel output")
        res = json.loads(res_file.read_text())
        if res.get("job_id") != job.job_id or res.get("config_hash") != job.config_hash:
            raise FatalError(f"output belongs to another job/config: {res.get('job_id')}")
        if res.get("bundle_commit") != job.commit:
            raise FatalError(f"bundle commit mismatch: {res.get('bundle_commit')} != {job.commit}")
        files = {}
        for o in job.outputs:
            f = res_file.parent / "outputs" / o.remote
            exp = res.get("outputs", {}).get(o.remote, {}).get("sha256")
            if f.exists() and exp and sha256_file(f) != exp:
                raise FatalError(f"checksum mismatch for {o.remote}")
            files[o.remote] = f
        return files

    def cancel(self, run: dict):  # the public CLI has no cancel; record only
        pass


def _rel(p: Path) -> str:
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return str(p)


def _short(s: str, n: int = 600) -> str:
    s = re.sub(r"\s+", " ", s or "").strip()
    return s[:n]


def make_executor(name: str, cfg: dict):
    if name == "local":
        return LocalExecutor(cfg.get("local", {}))
    if name == "kaggle":
        return KaggleExecutor(cfg.get("kaggle", {}))
    raise ValueError(name)


_ = sys
