"""E011 (P2.2 sensitivity) + E012 (P2.3 component ablation, incl. dequantization and multi-qubit configs).

Same outer folds as E013 (5x5 repeated stratified CV, seed 2026). See src/kqml/cv_runner.py for protocol.
Usage: python run.py <config_name|all|comma,list> [n_jobs] [shard_i/N]
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from src.kqml.cv_runner import run_config  # noqa: E402

CONFIGS = {
    # --- E011: original configuration, both data branches ---
    "C00_original": ({}, ("drop18", "keep18")),
    # --- E012: ablations (drop18 main; keep18 for the key contrasts) ---
    "C01_kan_fourier14": ({"head": "fourier", "fourier_degree": 14}, ("drop18", "keep18")),  # exact dequantization
    "C02_kan_only": ({"head": "identity"}, ("drop18", "keep18")),
    "C03_no_class_weights": ({"weighting": "none"}, ("drop18",)),
    "C04_per_sample_weights": ({"weighting": "per_sample"}, ("drop18",)),
    "C05_raw_features": ({"feat_mode": "raw"}, ("drop18",)),
    "C06_no_xcosx": ({"feat_transform": "none"}, ("drop18",)),
    "C07_mlp_backbone_pqc": ({"backbone": "mlp"}, ("drop18",)),
    "C08_pqc2q_zz_cnot": ({"latent_dim": 2}, ("drop18",)),  # paper-described multi-qubit circuit
    "C09_pqc3q_zz_cnot": ({"latent_dim": 3}, ("drop18",)),
    "C10_val_frac_0.2": ({"val_frac": 0.2}, ("drop18",)),  # more training data than the original 50/50
}

if __name__ == "__main__":
    name = sys.argv[1]
    n_jobs = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    shard = tuple(int(v) for v in sys.argv[3].split("/")) if len(sys.argv) > 3 else (0, 1)
    out_dir = Path(os.environ.get("KQML_RUNS_DIR", Path(__file__).parent / "runs"))  # override: E901 checks
    out_dir.mkdir(parents=True, exist_ok=True)
    for n in (CONFIGS if name == "all" else name.split(",")):
        cfg, branches = CONFIGS[n]
        if os.environ.get("KQML_BRANCHES"):  # override, e.g. KQML_BRANCHES=keep18 (D-019: keep-all branch for C03-C10)
            branches = tuple(os.environ["KQML_BRANCHES"].split(","))
        print("running", n, flush=True)
        run_config(n, cfg, branches, n_repeats=5, out_dir=out_dir, n_jobs=n_jobs, shard=shard)
