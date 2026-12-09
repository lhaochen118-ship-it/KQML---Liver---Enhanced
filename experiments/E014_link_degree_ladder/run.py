"""E014 — P2.3 follow-up: link-function degree ladder (exploratory, ILPD drop18).

Why: in E011/E012 the KAN-only model (identity link, C02) beat the original KAN->PQC model (C00) at the fixed
223-epoch checkpoint (dAUROC +0.06) while the exact classical dequantization (Fourier link, degree 14, C01) behaved
like C00. Candidate mechanism: the frequency capacity r of the 1-D periodic link (PQC with L QAOA layers has
r = L + 1 RX(z) encodings -> trigonometric polynomial of degree r) drives late-epoch overfitting.
Prediction if true: AUROC at the 'last' checkpoint decreases with r, identically for PQC and Fourier links of
the same degree; at 'best_val' the dependence on r is weak.
Same outer folds / protocol as E011/E012 (src/kqml/cv_runner.py). Usage: python run.py <config> [n_jobs]
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from src.kqml.cv_runner import run_config  # noqa: E402

CONFIGS = {
    "C11_fourier_r1": {"head": "fourier", "fourier_degree": 1},
    "C12_fourier_r2": {"head": "fourier", "fourier_degree": 2},
    "C13_fourier_r4": {"head": "fourier", "fourier_degree": 4},
    "C14_fourier_r8": {"head": "fourier", "fourier_degree": 8},
    "C15_pqc_L1_r2": {"n_qaoa_layers": 1},
    "C16_pqc_L3_r4": {"n_qaoa_layers": 3},
    "C17_pqc_L7_r8": {"n_qaoa_layers": 7},
}

if __name__ == "__main__":
    name = sys.argv[1]
    n_jobs = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    out = Path(__file__).parent / "runs"
    out.mkdir(exist_ok=True)
    run_config(name, CONFIGS[name], ("drop18",), n_repeats=5, out_dir=out, n_jobs=n_jobs)
