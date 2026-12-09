#!/usr/bin/env python3
"""Offline stand-in for the Kaggle CLI (only the subcommands the orchestrator uses), for state-machine tests.
State lives in $FAKE_KAGGLE_ROOT. A pushed kernel is QUEUED on the 1st status call, RUNNING on the 2nd and
executed (run_job.py, for real, against the uploaded bundle) on the 3rd -> COMPLETE/ERROR.
$FAKE_QUOTA_FAIL_FIRST=1 makes the first push fail with a concurrency-limit message."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

R = Path(os.environ["FAKE_KAGGLE_ROOT"])
R.mkdir(parents=True, exist_ok=True)
S = R / "state.json"
st = json.loads(S.read_text()) if S.exists() else {"kernels": {}, "pushes": 0}
a = sys.argv[1:]


def save():
    S.write_text(json.dumps(st))


def arg(flag):
    return a[a.index(flag) + 1]


if a[:1] == ["--version"]:
    print("Kaggle CLI 2.2.5 (fake)")
elif a[:2] == ["kernels", "list"]:
    print("ref title author lastRunTime totalVotes")
elif a[:1] == ["datasets"]:
    src = Path(arg("-p"))
    dst = R / "input" / "bundle"
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)
    print("Dataset version is being created. Please check progress at https://www.kaggle.com/fake")
elif a[:2] == ["kernels", "push"]:
    st["pushes"] += 1
    if os.environ.get("FAKE_QUOTA_FAIL_FIRST") == "1" and st["pushes"] == 1:
        save()
        print("409 Conflict: You have reached the maximum number of concurrent sessions")
        sys.exit(1)
    d = Path(arg("-p"))
    meta = json.loads((d / "kernel-metadata.json").read_text())
    k = st["kernels"].setdefault(meta["id"], {"version": 0})
    k.update(version=k["version"] + 1, dir=str(d), polls=0, status="QUEUED")
    save()
    print(f"Kernel version {k['version']} successfully pushed.  Please check progress at https://www.kaggle.com/code/{meta['id']}")
elif a[:2] == ["kernels", "status"]:
    k = st["kernels"].get(a[2])
    if k is None:
        print("404 Client Error: Not Found")
        sys.exit(1)
    k["polls"] += 1
    if k["polls"] == 2:
        k["status"] = "RUNNING"
    elif k["polls"] >= 3 and k["status"] in ("QUEUED", "RUNNING"):
        work = R / "work" / a[2].replace("/", "__")
        if work.exists():
            shutil.rmtree(work)
        work.mkdir(parents=True)
        p = subprocess.run([sys.executable, str(Path(k["dir"]) / "run_job.py")], cwd=work, capture_output=True,
                           text=True, env={**os.environ, "ORCH_WORK": str(work), "ORCH_BUNDLE_ROOT": str(R / "input")})
        (work / "_log.txt").write_text(p.stdout + p.stderr)
        k["status"] = "COMPLETE" if p.returncode == 0 else "ERROR"
    save()
    print(f'{a[2]} has status "KernelWorkerStatus.{k["status"]}"')
elif a[:2] == ["kernels", "output"]:
    work = R / "work" / a[2].replace("/", "__")
    dest = Path(arg("-p"))
    for f in work.iterdir():
        if f.is_dir():
            shutil.copytree(f, dest / f.name, dirs_exist_ok=True, ignore=shutil.ignore_patterns("repo"))
        else:
            shutil.copy2(f, dest / f.name)
    print("Output file downloaded")
elif a[:2] == ["kernels", "logs"]:
    print((R / "work" / a[2].replace("/", "__") / "_log.txt").read_text())
else:
    print("unsupported fake command", a)
    sys.exit(2)
