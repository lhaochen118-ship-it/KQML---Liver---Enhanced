"""Build the Kaggle dataset bundle (code + data) for sharded CV runs.

Usage: python kaggle/build_bundle.py <kaggle_username>
Creates kaggle/dist/kqml-liver-bundle/ (gitignored) with:
  src/, experiments/E011_E012_cv_sensitivity_ablation/run.py, data/raw/ILPD csv,
  env/requirements-pinned-py311.txt, BUNDLE_MANIFEST.json (git commit + sha256), dataset-metadata.json.
Upload (by the account owner): kaggle datasets create -p kaggle/dist/kqml-liver-bundle   (first time)
                               kaggle datasets version -p kaggle/dist/kqml-liver-bundle -m "<commit>" (updates)
"""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "kaggle/dist/kqml-liver-bundle"
FILES = ["src", "experiments/E011_E012_cv_sensitivity_ablation/run.py",
         "data/raw/IndianLiverPatientDataset(ILPD).csv", "env/requirements-pinned-py311.txt"]


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    user = sys.argv[1] if len(sys.argv) > 1 else "<KAGGLE_USERNAME>"
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    for f in FILES:
        src, dst = ROOT / f, DIST / f
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.is_dir():
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        else:
            shutil.copy2(src, dst)
    commit = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    dirty = bool(subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "src"], capture_output=True,
                                text=True).stdout.strip())
    manifest = {"git_commit": commit, "src_dirty": dirty,
                "files": {str(p.relative_to(DIST)): sha256(p) for p in sorted(DIST.rglob("*")) if p.is_file()}}
    (DIST / "BUNDLE_MANIFEST.json").write_text(json.dumps(manifest, indent=2))
    (DIST / "dataset-metadata.json").write_text(json.dumps({
        "title": "KQML-Liver re-evaluation bundle", "id": f"{user}/kqml-liver-bundle",
        "licenses": [{"name": "CC-BY-4.0"}],
        "description": "Code (Apache-2.0 derived) + ILPD (UCI, CC BY 4.0) for the KQML-Liver re-evaluation CV runs."},
        indent=2))
    print("bundle:", DIST, "| commit", commit, "| src dirty:", dirty, "| files:", len(manifest["files"]))


if __name__ == "__main__":
    main()
