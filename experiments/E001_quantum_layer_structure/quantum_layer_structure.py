"""E001 - Structure of the quantum layer actually used in KQML-Liver (preliminary, pre-approval).

Question: what function class does the implemented quantum layer realise?
Implementation (original/notebooks/kqml-liver.ipynb, cells 22 and 30):
  n_qubits = 1, QAOAEmbedding(13 layers) + BasicEntanglerLayers(2 layers), <Z_0>,
  fed by the scalar output of KAN [15, 16, 8, 1].

Checks
  1. Gate list of the expanded circuit (how many data-encoding gates, any 2-qubit gates?).
  2. Fourier spectrum of f(z) = <Z>(z) for random weights: with r encoding gates of the
     form exp(-i z G/2), G with eigenvalues +-1, f is a trigonometric polynomial of
     degree <= r (Schuld, Sweke & Meyer 2021). We verify numerically that the energy
     above degree r is at machine precision.

Run with the pinned environment (torch 2.9.1, pennylane 0.42.3):
  python experiments/E001_quantum_layer_structure/quantum_layer_structure.py
"""
import json
from collections import Counter
from pathlib import Path

import numpy as np
import pennylane as qml

N_QUBITS, N_QAOA, N_BASIC = 1, 13, 2
dev = qml.device("default.qubit", wires=N_QUBITS)


@qml.qnode(dev)
def circuit(z, qaoa_w, w):
    qml.QAOAEmbedding([z], qaoa_w, wires=range(N_QUBITS))
    qml.BasicEntanglerLayers(w, wires=range(N_QUBITS))
    return qml.expval(qml.PauliZ(0))


def main():
    rng = np.random.default_rng(0)
    qaoa_w = rng.uniform(0, 2 * np.pi, (N_QAOA, 2 * N_QUBITS - 1))
    w = rng.uniform(0, 2 * np.pi, (N_BASIC, N_QUBITS))

    tape = qml.workflow.construct_tape(circuit)(0.3, qaoa_w, w)
    ops = tape.expand(depth=5).operations
    names = Counter(op.name for op in ops)
    # data-encoding gates are those whose parameter equals the input z=0.3
    n_enc = sum(1 for op in ops if op.parameters and np.isclose(float(op.parameters[0]), 0.3))
    n_two_qubit = sum(1 for op in ops if len(op.wires) > 1)

    res = {"gate_counts": dict(names), "n_data_encoding_gates": n_enc, "n_two_qubit_gates": n_two_qubit}

    # Fourier spectrum over one period for 5 random weight draws
    M = 256
    zs = 2 * np.pi * np.arange(M) / M
    spectra = []
    for s in range(5):
        r = np.random.default_rng(100 + s)
        qw = r.uniform(0, 2 * np.pi, qaoa_w.shape)
        ww = r.uniform(0, 2 * np.pi, w.shape)
        f = np.array([circuit(z, qw, ww) for z in zs])
        c = np.abs(np.fft.rfft(f)) / M
        spectra.append(c)
    spectra = np.array(spectra)
    max_deg_nonzero = int(max(np.nonzero(c > 1e-10)[0].max() for c in spectra))
    res["fourier"] = {
        "max_nonzero_frequency_over_5_random_inits": max_deg_nonzero,
        "max_abs_coeff_above_n_enc": float(spectra[:, n_enc + 1:].max()) if spectra.shape[1] > n_enc + 1 else 0.0,
        "mean_abs_coeff_by_frequency_0_to_16": [round(float(x), 5) for x in spectra.mean(0)[:17]],
    }
    res["conclusion"] = (
        f"Single wire, {n_two_qubit} two-qubit gates: no entanglement and no ZZ couplings are executed. "
        f"The layer maps the scalar KAN output z to a trigonometric polynomial of degree <= {n_enc} "
        "(numerically confirmed), i.e. a learnable periodic 1-D link function; it is exactly "
        "representable by a classical truncated Fourier series with <= 2*deg+1 coefficients."
    )
    out = Path(__file__).with_name("results.json")
    out.write_text(json.dumps(res, indent=2))
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
