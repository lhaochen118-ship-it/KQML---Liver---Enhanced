# KQML-Liver-Enhanced orchestrator job (auto-generated; do not edit by hand).
# run_id: __RUN_ID__   git commit: __COMMIT__
# Self-contained: the code+data bundle is embedded below (base64 tar.gz, sha256 __BUNDLE_SHA__),
# so no Kaggle Dataset upload is needed. Outputs: /kaggle/working/out (job_meta.json, logs/, files/).
import base64
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
import time
from pathlib import Path

BUNDLE_B64 = "__BUNDLE_B64__"
BUNDLE_SHA = "__BUNDLE_SHA__"
SPEC = json.loads(r'''__SPEC_JSON__''')
PIP = json.loads(r'''__PIP_JSON__''')
PIP_UNINSTALL = json.loads(r'''__PIP_UNINSTALL_JSON__''')
EMULATE = os.environ.get("KQML_EMULATE") == "1"  # local smoke test of this exact file (skips pip)
WORK = Path("/kaggle/working") if Path("/kaggle/working").exists() and not EMULATE else \
    Path(os.environ.get("KQML_WORK", "kqml_work"))


def main():
    t0 = time.time()
    out = WORK / "out"
    (out / "logs").mkdir(parents=True, exist_ok=True)
    boot = {"run_id": SPEC["run_id"], "python": sys.version.split()[0], "emulate": EMULATE, "stage": "start"}
    try:
        raw = base64.b64decode(BUNDLE_B64)
        if hashlib.sha256(raw).hexdigest() != BUNDLE_SHA:
            raise RuntimeError("bundle sha256 mismatch")
        repo = WORK / "repo"
        if repo.exists():
            shutil.rmtree(repo)
        repo.mkdir(parents=True)
        with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as tf:
            tf.extractall(repo)
        boot["stage"] = "extracted"
        if PIP_UNINSTALL and not EMULATE:  # e.g. preinstalled jax that breaks the pinned pennylane
            with open(out / "logs" / "pip.log", "a") as lf:
                subprocess.run([sys.executable, "-m", "pip", "uninstall", "-y", *PIP_UNINSTALL], stdout=lf,
                               stderr=subprocess.STDOUT)
        if PIP and not EMULATE:
            for attempt in range(3):
                with open(out / "logs" / "pip.log", "a") as lf:
                    rc = subprocess.run([sys.executable, "-m", "pip", "install", "-q", *PIP], stdout=lf,
                                        stderr=subprocess.STDOUT).returncode
                if rc == 0:
                    break
                time.sleep(20 * (attempt + 1))
            if rc != 0:
                raise RuntimeError("pip install failed (see logs/pip.log)")
        boot["stage"] = "deps"
        spec_path = repo / "job_spec.json"
        spec_path.write_text(json.dumps(SPEC))
        rc = subprocess.run([sys.executable, "scripts/orchestration/job_entry.py", str(spec_path), str(out.resolve())],
                            cwd=repo).returncode
        boot.update(stage="done", job_rc=rc)
        shutil.rmtree(repo, ignore_errors=True)  # keep the saved output small: only out/
    except Exception as e:  # recorded, not raised: the orchestrator reads status from the files
        boot.update(stage="error", error=repr(e))
        if not (out / "job_meta.json").exists():
            (out / "job_meta.json").write_text(json.dumps({"run_id": SPEC["run_id"], "status": "failed",
                                                            "bootstrap_error": repr(e), "units": []}))
    boot["seconds"] = round(time.time() - t0, 1)
    (out / "bootstrap.json").write_text(json.dumps(boot, indent=2))
    print(json.dumps(boot), flush=True)


main()
