"""E044 — Monte-Carlo spectrum prior of the KQML 1-qubit link (H-P03 step (i)); no data used.

Sigma_j = E_{theta ~ init}[c_j(theta)^2] for the 29 Fourier coefficients of g(z) (c0, a_1..14, b_1..14).
The fc_out weight w ~ xavier_uniform(1x1) = U(-sqrt3, sqrt3) is independent with E[w^2] = 1, so the second moment of
the logit-scale coefficients w*c_j equals Sigma_j; the mean is 0 (phi = phi1 + phi2 is uniform mod 2pi).
Check: the numpy simulator + 32-point DFT reproduces src.kqml.models.PQCSim on random draws at off-grid z
(degree <= 14 on 32 points is exact), i.e. both the simulator and the coefficient extraction are right.
Usage: .venv/bin/python experiments/E044_rq1q_closure/spectrum_prior.py   (writes spectrum_prior.json, < 1 min)
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
from heads import DEGREE, N_GRID, dft_coeffs, pqc_link_coeffs_mc  # noqa: E402


def check_against_pqcsim(n_check: int = 20, seed: int = 99) -> float:
    from src.kqml.models import PQCSim
    C, th = pqc_link_coeffs_mc(n_check, seed=seed)
    zt = torch.linspace(-7, 7, 101, dtype=torch.float64).unsqueeze(1)
    k = np.arange(1, DEGREE + 1)
    err = 0.0
    for i in range(n_check):
        sim = PQCSim(1, 13, 2)
        with torch.no_grad():
            sim.qaoa_weights.copy_(torch.tensor(th["w"][i]).reshape(13, 1))
            sim.weights.copy_(torch.tensor([[th["phi"][i]], [0.0]]))
        with torch.no_grad():
            g_sim = sim(zt).double().numpy().ravel()
        z = zt.numpy().ravel()
        g_fourier = C[i, 0] + np.cos(np.outer(z, k)) @ C[i, 1:DEGREE + 1] + np.sin(np.outer(z, k)) @ C[i, DEGREE + 1:]
        err = max(err, float(np.abs(g_sim - g_fourier).max()))
    return err  # float32 output of PQCSim -> ~1e-7


def main(n_draws: int = 10_000, seed: int = 2026):
    t0 = time.time()
    C, th = pqc_link_coeffs_mc(n_draws, seed=seed)
    second = (C ** 2).mean(0)
    mean = C.mean(0)
    err_sim = check_against_pqcsim()
    per_k = [float(second[k] + second[DEGREE + k]) for k in range(1, DEGREE + 1)]
    out = {
        "description": "E_theta[c_j^2] of the KQML 1-qubit link g(z) = c0 + sum a_k cos kz + b_k sin kz at init "
                       "(qaoa 13 RY ~ U[0,2pi], 2 RX ~ U[0,2pi]); order [c0, a_1..a_14, b_1..b_14]",
        "n_draws": n_draws, "seed": seed, "degree": DEGREE, "n_grid": N_GRID,
        "second_moment": [float(v) for v in second],
        "mean": [float(v) for v in mean],
        "se_second_moment": [float(v) for v in (C ** 2).std(0, ddof=1) / np.sqrt(n_draws)],
        "per_frequency_total": per_k,
        "floor": 1e-12, "shuffle_seed": 7,
        "check_max_abs_err_vs_PQCSim": err_sim,
        "seconds": round(time.time() - t0, 2),
    }
    (HERE / "spectrum_prior.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: v for k, v in out.items() if k in ("check_max_abs_err_vs_PQCSim", "seconds")}))
    print("per-frequency E[a_k^2 + b_k^2]:", " ".join(f"{v:.2e}" for v in per_k))
    print("c0 second moment:", f"{second[0]:.3e}", " max |mean|:", f"{np.abs(mean).max():.2e}")
    return out


if __name__ == "__main__":
    main()
