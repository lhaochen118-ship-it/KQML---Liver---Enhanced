"""Job wrapper: runs every unit of one orchestrator job inside an extracted bundle and writes a standard output.

Runs identically on the local backend (staging copy of the repo) and inside a Kaggle CPU kernel.
Usage: python scripts/orchestration/job_entry.py <job_spec.json> <out_dir>

Output schema (<out_dir>/):
  job_meta.json        run_id, status (succeeded|failed), per-unit rc/seconds/log tail, env versions, bundle info
  logs/<unit>.log      stdout+stderr of each unit
  files/<repo path>    every file matching the experiment's `collect` globs after the units ran
Exit code: 0 if all units returned 0, else 1.
Only the standard library is used here, so the wrapper itself has no dependency to install.
"""
from __future__ import annotations

import glob
import json
import os
import platform
import shlex
import shutil
import subprocess
import sys
import time
from pathlib import Path

PKGS = ["numpy", "pandas", "scipy", "scikit-learn", "torch", "pykan", "pennylane", "xgboost", "lightgbm",
        "catboost", "interpret"]


def pkg_versions() -> dict:
    try:
        from importlib.metadata import PackageNotFoundError, version
    except ImportError:  # pragma: no cover
        return {}
    out = {}
    for p in PKGS:
        try:
            out[p] = version(p)
        except PackageNotFoundError:
            pass
    return out


def safe(s: str) -> str:
    return "".join(c if c.isalnum() or c in "-_." else "_" for c in s)[:120]


def main(spec_path: str, out_dir: str) -> int:
    spec = json.loads(Path(spec_path).read_text())
    out = Path(out_dir)
    (out / "logs").mkdir(parents=True, exist_ok=True)
    root = Path.cwd()
    cpu = str(spec.get("cpu", 1))
    env = {**os.environ, "OMP_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1",
           "KQML_RUN_ID": spec["run_id"], "PYTHONUNBUFFERED": "1"}
    meta = {"run_id": spec["run_id"], "job_id": spec["job_id"], "exp": spec["exp"], "attempt": spec["attempt"],
            "backend": spec.get("backend"), "started": time.time(), "units": [],
            "env": {"python": sys.version.split()[0], "platform": platform.platform(), "nproc": os.cpu_count(),
                    "packages": pkg_versions()},
            "bundle": spec.get("bundle_info", {})}
    status = "succeeded"
    for u in spec["units"]:
        argv = [a.replace("{cpu}", cpu) for a in shlex.split(u["command"])]
        unit_env = dict(env)
        while argv and "=" in argv[0] and argv[0].split("=", 1)[0].isidentifier():  # leading VAR=value tokens
            k, v = argv.pop(0).split("=", 1)
            unit_env[k] = v
        if argv and argv[0] in ("python", "python3"):
            argv[0] = sys.executable
        log_path = out / "logs" / f"{safe(u['key'])}.log"
        t0 = time.time()
        timeout = float(spec.get("timeout_min", 600)) * 60
        try:
            with open(log_path, "w") as lf:
                rc = subprocess.run(argv, cwd=root, env=unit_env, stdout=lf, stderr=subprocess.STDOUT,
                                    timeout=timeout).returncode
        except subprocess.TimeoutExpired:
            rc = -9
            with open(log_path, "a") as lf:
                lf.write(f"\n[job_entry] TIMEOUT after {timeout:.0f}s\n")
        tail = log_path.read_text(errors="replace")[-2000:]
        meta["units"].append({"key": u["key"], "argv": argv[1:], "rc": rc, "seconds": round(time.time() - t0, 2),
                              "log_tail": tail})
        if rc != 0:
            status = "failed"
    n_files = 0
    for pattern in spec.get("collect", []):
        for f in glob.glob(str(root / pattern), recursive=True):
            p = Path(f)
            if p.is_file():
                dst = out / "files" / p.relative_to(root)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(p, dst)
                n_files += 1
    meta.update(status=status, ended=time.time(), n_files=n_files)
    meta["seconds"] = round(meta["ended"] - meta["started"], 2)
    (out / "job_meta.json").write_text(json.dumps(meta, indent=2))
    print(f"[job_entry] {spec['run_id']}: {status}; {len(spec['units'])} unit(s); {n_files} file(s) collected",
          flush=True)
    return 0 if status == "succeeded" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
