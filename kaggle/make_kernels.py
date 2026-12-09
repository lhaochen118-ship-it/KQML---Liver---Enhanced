"""Generate one Kaggle kernel folder per shard: kaggle/dist/kernels/<slug>-s<i>of<N>/{run_shard.py,kernel-metadata.json}.

Usage: python kaggle/make_kernels.py <kaggle_username> <N_shards> [configs=all] [bundle_owner=<kaggle_username>]
Each folder is pushed by the owner of <kaggle_username>:  kaggle kernels push -p <folder>
Outputs: kaggle kernels output <kaggle_username>/<slug> -p <dir>  -> copy runs/*.jsonl into
         experiments/E011_E012_cv_sensitivity_ablation/runs/ then run reports/p2/aggregate_p2.py.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    user, n = sys.argv[1], int(sys.argv[2])
    configs = sys.argv[3] if len(sys.argv) > 3 else "all"
    owner = sys.argv[4] if len(sys.argv) > 4 else user
    template = (ROOT / "kaggle/kernel/run_shard.py").read_text()
    for i in range(n):
        slug = f"kqml-cv-{configs.replace(',', '-').replace('_', '-').lower()[:30]}-s{i}of{n}"
        d = ROOT / "kaggle/dist/kernels" / slug
        d.mkdir(parents=True, exist_ok=True)
        code = template.replace('os.environ.get("KQML_CONFIGS", "all")', f'os.environ.get("KQML_CONFIGS", "{configs}")')
        code = code.replace('os.environ.get("KQML_SHARD", "0/1")', f'os.environ.get("KQML_SHARD", "{i}/{n}")')
        (d / "run_shard.py").write_text(code)
        (d / "kernel-metadata.json").write_text(json.dumps({
            "id": f"{user}/{slug}", "title": slug, "code_file": "run_shard.py", "language": "python",
            "kernel_type": "script", "is_private": True, "enable_gpu": False, "enable_tpu": False,
            "enable_internet": True, "dataset_sources": [f"{owner}/kqml-liver-bundle"],
            "competition_sources": [], "kernel_sources": []}, indent=2))
        print(d)


if __name__ == "__main__":
    main()
