"""E031 — Structure of the executed KQML 1-qubit link g(z) (P3.3 agent observation, re-verified on the real circuit).

Claim to test: with QAOAEmbedding(1 qubit, 13 layers, local_field Y) + BasicEntanglerLayers(2 RX), for any weights,
    g(z) = cos(phi) * E(z) + sin(phi) * O(z),   phi = w_rx1 + w_rx2,
where E is the link with phi = 0 (claimed even in z) and O the link with phi = pi/2 (claimed odd in z).
Consequence: the 2 trailing RX only rotate between an even and an odd trig polynomial; the link has fewer effective
degrees of freedom than a free degree-14 Fourier series (29 coefficients) -> relevant to C01 (FourierLink) fairness.
Uses the real PennyLane circuit from the original architecture (no data). Output: results.json
"""
import json
from pathlib import Path

import numpy as np
import pennylane as qml

OUT = Path(__file__).resolve().parent
dev = qml.device("default.qubit", wires=1)


@qml.qnode(dev)
def circuit(z, qaoa_w, rx_w):
    qml.QAOAEmbedding([z], qaoa_w, wires=[0], local_field="Y")
    qml.BasicEntanglerLayers(rx_w, wires=[0])
    return qml.expval(qml.PauliZ(0))


def main(n_trials=20, n_grid=64):
    rng = np.random.default_rng(2026)
    zs = np.linspace(-np.pi, np.pi, n_grid, endpoint=False)
    shape = qml.QAOAEmbedding.shape(13, 1)
    rows = []
    for t in range(n_trials):
        qw = rng.uniform(0, 2 * np.pi, shape)
        rw = rng.uniform(0, 2 * np.pi, (2, 1))
        f = lambda w, zz: np.array([float(circuit(z, qw, w)) for z in zz])
        g = f(rw, zs)
        E, Em = f(np.zeros((2, 1)), zs), f(np.zeros((2, 1)), -zs)
        O, Om = f(np.array([[np.pi / 2], [0.0]]), zs), f(np.array([[np.pi / 2], [0.0]]), -zs)
        phi = rw.sum()
        c = np.fft.rfft(g) / n_grid
        rows.append({
            "trial": t,
            "max_abs_odd_part_of_E": float(np.abs(E - Em).max() / 2),
            "max_abs_even_part_of_O": float(np.abs(O + Om).max() / 2),
            "max_abs_residual_decomposition": float(np.abs(g - (np.cos(phi) * E + np.sin(phi) * O)).max()),
            "max_abs_fourier_coef_above_14": float(np.abs(c[15:]).max()),
            "g_range": float(np.ptp(g)),
        })
    summary = {k: max(r[k] for r in rows) for k in rows[0] if k.startswith("max_")}
    (OUT / "results.json").write_text(json.dumps({"summary_max_over_trials": summary, "trials": rows}, indent=1))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
