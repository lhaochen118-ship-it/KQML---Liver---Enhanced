"""Kaggle kernel: run one shard of the E011/E012 CV sweep on CPU (4 cores) and save JSONL to /kaggle/working.

Edit the three variables below per kernel (or use kaggle/make_kernels.py to generate one folder per shard).
Requires: dataset <user>/kqml-liver-bundle attached; Internet ON (pip install pinned research deps).
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

CONFIGS = os.environ.get("KQML_CONFIGS", "all")   # e.g. "C00_original,C01_kan_fourier14" or "all"
SHARD = os.environ.get("KQML_SHARD", "0/1")       # "i/N"
N_JOBS = os.environ.get("KQML_JOBS", "4")
DRY_RUN = os.environ.get("KQML_DRY_RUN") == "1"

INPUT = next(Path("/kaggle/input").glob("*/BUNDLE_MANIFEST.json"), None) if Path("/kaggle/input").exists() else None
BUNDLE = INPUT.parent if INPUT else Path(os.environ.get("KQML_BUNDLE", "kaggle/dist/kqml-liver-bundle"))
WORK = Path("/kaggle/working") if Path("/kaggle/working").exists() else Path(os.environ.get("KQML_WORK", "kaggle_work"))
PINS = ["pykan==0.2.8", "pennylane==0.42.3", "scikit-learn==1.7.1", "pandas", "scipy", "pyyaml", "tqdm"]


def main():
    repo = WORK / "repo"
    if repo.exists():
        shutil.rmtree(repo)
    shutil.copytree(BUNDLE, repo)
    cmd_pip = [sys.executable, "-m", "pip", "install", "-q", *PINS]
    cmd_run = [sys.executable, "experiments/E011_E012_cv_sensitivity_ablation/run.py", CONFIGS, N_JOBS, SHARD]
    print("bundle:", BUNDLE, "\npip:", " ".join(cmd_pip), "\nrun:", " ".join(cmd_run), flush=True)
    if DRY_RUN:
        return
    subprocess.run(cmd_pip, check=True)
    env_info = subprocess.run([sys.executable, "-c", "import sys,torch,kan,pennylane,sklearn,numpy;"
                               "print(sys.version.split()[0],torch.__version__,pennylane.__version__,"
                               "sklearn.__version__,numpy.__version__)"], capture_output=True, text=True).stdout
    subprocess.run(cmd_run, check=True, cwd=repo)
    out = WORK / "runs"
    out.mkdir(exist_ok=True)
    for f in (repo / "experiments/E011_E012_cv_sensitivity_ablation/runs").glob("*.jsonl"):
        shutil.copy2(f, out / f.name)
    (out / f"ENV_shard{SHARD.replace('/', 'of')}.json").write_text(json.dumps(
        {"configs": CONFIGS, "shard": SHARD, "env": env_info.strip(),
         "manifest": json.loads((BUNDLE / "BUNDLE_MANIFEST.json").read_text())}, indent=2))
    print("done ->", out)


if __name__ == "__main__":
    main()
