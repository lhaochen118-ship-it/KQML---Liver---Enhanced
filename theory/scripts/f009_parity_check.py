"""T-THEORY / F-009: numerical checks of every intermediate identity used in theory/PROOF_F009_parity.md.

No data. Deterministic (seed 2026). Run: .venv/bin/python theory/scripts/f009_parity_check.py
Checks
 (0) exact PennyLane 0.42 gate order of QAOAEmbedding(1 wire, 13 layers, local_field='Y') + BasicEntanglerLayers(2x1)
 (1) RX(phi)^dag Z RX(phi) = cos(phi) Z + sin(phi) Y
 (2) complex conjugation: V(z)^* = V(-z) (V = encoding block), and Y^* = -Y, Z^* = Z
 (3) g = cos(phi) E + sin(phi) O with E = <V^dag Z V>, O = <V^dag Y V>; E even, O odd; frequencies <= 14
 (4) Bloch identity X(z)^2 + O(z)^2 + E(z)^2 = 1, X even
 (5) symmetry w -> -w leaves (E, O) unchanged
 (6) Jacobian ranks: in f009_rank_mp.py (60-digit arithmetic)
 (7) agreement of the closed-form numpy model with the real PennyLane QNode
"""
import numpy as np
import pennylane as qml

rng = np.random.default_rng(2026)
I2 = np.eye(2); X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1.]).astype(complex)
RX = lambda t: np.cos(t / 2) * I2 - 1j * np.sin(t / 2) * X
RY = lambda t: np.cos(t / 2) * I2 - 1j * np.sin(t / 2) * Y
ket0 = np.array([1, 0], complex)


def V(z, w):
    """Operator product in time order RX(z) RY(w1) RX(z) ... RY(w13) RX(z) (14 RX, 13 RY)."""
    U = RX(z)
    for wk in w:
        U = RX(z) @ RY(wk) @ U
    return U


def ev(U, P):
    psi = U @ ket0
    return float(np.real(np.conj(psi) @ P @ psi))


def link(z, w, phi):
    return ev(RX(phi) @ V(z, w), Z)


def fourier(fun, K=14, N=64):
    zs = 2 * np.pi * np.arange(N) / N
    vals = np.array([fun(z) for z in zs])
    c = np.fft.rfft(vals) / N
    a = np.r_[c[0].real, 2 * c[1:K + 1].real]       # cos coefficients a_0..a_14
    b = -2 * c[1:K + 1].imag                          # sin coefficients b_1..b_14
    return a, b, np.abs(c[K + 1:]).max()


def main():
    out = {}
    # (0) gate order
    feats, w13 = np.array([0.37]), rng.uniform(0, 2 * np.pi, (13, 1))
    ops = qml.QAOAEmbedding.compute_decomposition(feats, w13, wires=[0], local_field=qml.RY)
    ops += qml.BasicEntanglerLayers.compute_decomposition(np.array([[0.1], [0.2]]), wires=[0], rotation=qml.RX)
    names = [o.name for o in ops]
    assert names == ["RX", "RY"] * 13 + ["RX"] + ["RX", "RX"], names
    out["gate_order"] = " ".join(names[:4]) + " ... " + " ".join(names[-5:]) + f"  (total {len(names)} gates)"
    # (1)
    phis = rng.uniform(0, 2 * np.pi, 10)
    out["(1) max|RX^dag Z RX - (cos Z + sin Y)|"] = max(np.abs(RX(p).conj().T @ Z @ RX(p) - (np.cos(p) * Z + np.sin(p) * Y)).max() for p in phis)
    # (2)
    e2 = 0.0
    for _ in range(20):
        w, z = rng.uniform(0, 2 * np.pi, 13), rng.uniform(-np.pi, np.pi)
        e2 = max(e2, np.abs(V(z, w).conj() - V(-z, w)).max())
    out["(2) max|V(z)^* - V(-z)|"] = e2
    # (3)-(5)
    e3 = e4 = e5 = e_odd = e_even = hi = 0.0
    for _ in range(20):
        w, phi = rng.uniform(0, 2 * np.pi, 13), rng.uniform(0, 2 * np.pi)
        for z in rng.uniform(-np.pi, np.pi, 16):
            E, O, Xc = ev(V(z, w), Z), ev(V(z, w), Y), ev(V(z, w), X)
            e3 = max(e3, abs(link(z, w, phi) - (np.cos(phi) * E + np.sin(phi) * O)))
            e_odd = max(e_odd, abs(E - ev(V(-z, w), Z)), abs(Xc - ev(V(-z, w), X)))
            e_even = max(e_even, abs(O + ev(V(-z, w), Y)))
            e4 = max(e4, abs(Xc ** 2 + O ** 2 + E ** 2 - 1))
            e5 = max(e5, abs(E - ev(V(z, -w), Z)), abs(O - ev(V(z, -w), Y)))
        hi = max(hi, fourier(lambda zz: link(zz, w, phi))[2])
    out["(3) max|g - (cos E + sin O)|"] = e3
    out["(3) max|E(z)-E(-z)|, |X(z)-X(-z)|"] = e_odd
    out["(3) max|O(z)+O(-z)|"] = e_even
    out["(3) max|Fourier coef| at |k|>14"] = hi
    out["(4) max|X^2+O^2+E^2-1|"] = e4
    out["(5) max|(E,O)(w) - (E,O)(-w)|"] = e5
    # (3') E has only cosine terms, O only sine terms (Fourier check). Jacobian ranks (6): see f009_rank_mp.py
    #      (double-precision finite differences are too noisy: high-frequency coefficients are tiny)
    m3 = 0.0
    for _ in range(5):
        w = rng.uniform(0, 2 * np.pi, 13)
        _, bE, _ = fourier(lambda zz: ev(V(zz, w), Z))
        aO, _, _ = fourier(lambda zz: ev(V(zz, w), Y))
        m3 = max(m3, np.abs(bE).max(), np.abs(aO).max())
    out["(3') max |sin-coef of E|, |cos-coef of O|"] = m3
    # (7) real PennyLane QNode
    dev = qml.device("default.qubit", wires=1)

    @qml.qnode(dev)
    def circ(z, qw, rw):
        qml.QAOAEmbedding([z], qw, wires=[0], local_field="Y")
        qml.BasicEntanglerLayers(rw, wires=[0])
        return qml.expval(qml.PauliZ(0))
    e7 = 0.0
    for _ in range(5):
        qw, rw = rng.uniform(0, 2 * np.pi, (13, 1)), rng.uniform(0, 2 * np.pi, (2, 1))
        for z in rng.uniform(-np.pi, np.pi, 8):
            e7 = max(e7, abs(float(circ(z, qw, rw)) - link(z, qw[:, 0], rw.sum())))
    out["(7) max|PennyLane - closed form|"] = e7
    for k, v in out.items():
        print(f"{k}: {v if isinstance(v, str) else f'{v:.3e}'}")


if __name__ == "__main__":
    main()
