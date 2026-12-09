"""Independent review checks for theory/PROOF_F009_parity.md (reviewer code; does not import the authors' scripts).

(a) Gate list of the *installed* PennyLane QAOAEmbedding(1 wire, 13 layers, local_field='Y') + BasicEntanglerLayers(2x1).
(b) PennyLane QNode (the real template, not a re-implementation): degree <= 14, g = cos(phi) E + sin(phi) O,
    E even / O odd (pure cosine / sine series), dependence on phi1+phi2 only, Bloch identity, w -> -w symmetry.
(c) EXACT rational Jacobian rank of (w, phi) -> 29 Fourier coordinates at Pythagorean-angle points (cos, sin of
    the half angles rational), via Laurent polynomials in u = e^{iz/2} with Fraction coefficients and exact
    Gaussian elimination.  Rank 14 at one point of T^13 x T is a rigorous (computer-assisted, exact arithmetic)
    proof that the image has dimension exactly 14; rank 13 for (E, O).
Seed: numpy default_rng(909).  Run: .venv/bin/python theory/review/r_f009.py
"""
from __future__ import annotations

import itertools
from fractions import Fraction as Fr

import numpy as np
import pennylane as qml

rng = np.random.default_rng(909)
NL, NB, DEG = 13, 2, 14

# ---------------------------------------------------------------- (a) gate list from the installed package
ops = qml.QAOAEmbedding.compute_decomposition([0.3], np.arange(1, NL + 1).reshape(NL, 1) * 0.1, wires=[0],
                                              local_field=qml.RY)
ops += qml.BasicEntanglerLayers.compute_decomposition(np.array([[0.7], [0.9]]), wires=[0], rotation=qml.RX)
names = [f"{o.name}({float(o.parameters[0]):.1f})" for o in ops]
print("(a) n_gates =", len(names), "|", " ".join(names))
assert len(ops) == 29 and [o.name for o in ops].count("RX") == 16 and [o.name for o in ops].count("RY") == 13
# also check the string 'Y' is mapped to RY by the constructor
op = qml.QAOAEmbedding([0.3], np.zeros((NL, 1)), wires=[0], local_field="Y")
assert all(o.name in ("RX", "RY") for o in op.decomposition())
print("    default local_field:", qml.QAOAEmbedding.__init__.__defaults__)

# ---------------------------------------------------------------- (b) PennyLane QNode checks
dev = qml.device("default.qubit", wires=1)


@qml.qnode(dev)
def circ(z, qw, bw, obs):
    qml.QAOAEmbedding([z], qw, wires=[0], local_field="Y")
    qml.BasicEntanglerLayers(bw, wires=[0])
    return qml.expval({"Z": qml.PauliZ, "X": qml.PauliX, "Y": qml.PauliY}[obs](0))


N = 64
zs = 2 * np.pi * np.arange(N) / N


def series(qw, bw, obs="Z"):
    return np.array([circ(z, qw, bw, obs) for z in zs])


worst = dict(highfreq=0, decomp=0, parity=0, phisum=0, bloch=0, wsym=0)
for trial in range(4):
    qw = rng.uniform(-np.pi, np.pi, (NL, 1)) * (3 if trial == 3 else 1)  # trial 3: angles outside [-pi, pi]
    p1, p2 = rng.uniform(0, 2 * np.pi, 2)
    g = series(qw, np.array([[p1], [p2]]))
    c = np.fft.fft(g) / N
    worst["highfreq"] = max(worst["highfreq"], np.abs(c[DEG + 1:N - DEG]).max())
    E = series(qw, np.zeros((2, 1)))
    O = series(qw, np.array([[np.pi / 2], [0.0]]))
    phi = p1 + p2
    worst["decomp"] = max(worst["decomp"], np.abs(g - np.cos(phi) * E - np.sin(phi) * O).max())
    cE, cO = np.fft.fft(E) / N, np.fft.fft(O) / N
    worst["parity"] = max(worst["parity"], np.abs(cE.imag).max(), np.abs(cO.real).max())
    g2 = series(qw, np.array([[phi - 1.234], [1.234]]))
    worst["phisum"] = max(worst["phisum"], np.abs(g - g2).max())
    Xb = series(qw, np.zeros((2, 1)), "X")
    worst["bloch"] = max(worst["bloch"], np.abs(Xb ** 2 + O ** 2 + E ** 2 - 1).max())
    Em, Om = series(-qw, np.zeros((2, 1))), series(-qw, np.array([[np.pi / 2], [0.0]]))
    worst["wsym"] = max(worst["wsym"], np.abs(Em - E).max(), np.abs(Om - O).max())
print("(b) PennyLane QNode, 4 random parameter draws, N=64 grid:", {k: f"{v:.1e}" for k, v in worst.items()})

# ---------------------------------------------------------------- (c) exact rational Jacobian rank
# Laurent polynomial in u: dict exponent -> Fraction (real coefficients suffice: RX, RY real in u-representation)
def padd(a, b, s=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + s * v
    return {k: v for k, v in out.items() if v != 0}


def pmul(a, b):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            out[k1 + k2] = out.get(k1 + k2, 0) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def pscale(a, s):
    return {k: v * s for k, v in a.items() if v * s != 0}


def pinv(a):  # p(1/u)  (= complex conjugate on |u| = 1 for real coefficients)
    return {-k: v for k, v in a.items()}


H = Fr(1, 2)
RXu = [[{1: H, -1: H}, {1: -H, -1: H}], [{1: -H, -1: H}, {1: H, -1: H}]]  # cos(z/2), -i sin(z/2) in u = e^{iz/2}


def matvec(M, v):  # M: 2x2 of polys, v: 2 polys
    return [padd(pmul(M[i][0], v[0]), pmul(M[i][1], v[1])) for i in range(2)]


def const(M):
    return [[{0: M[i][j]} if M[i][j] != 0 else {} for j in range(2)] for i in range(2)]


def state(ry_mats):
    """psi = RX(z) RY_13 RX(z) ... RY_1 RX(z) |0>, RY_l given as exact 2x2 Fraction matrices."""
    v = [{0: Fr(1)}, {}]
    v = matvec(RXu, v)
    for M in ry_mats:
        v = matvec(const(M), v)
        v = matvec(RXu, v)
    return v


def coords(psi, dpsi=None):
    """Return (c_0..c_14, d_1..d_14): E = sum_k c_k e^{ikz} (c_-k=c_k), O = -2 sum d_k sin kz.
    If dpsi is given, returns the directional derivative (product rule, coefficients real)."""
    if dpsi is None:
        Ep = padd(pmul(psi[0], pinv(psi[0])), pmul(psi[1], pinv(psi[1])), -1)
        Dp = padd(pmul(pinv(psi[1]), psi[0]), pmul(pinv(psi[0]), psi[1]), -1)
    else:
        Ep = padd(padd(pmul(dpsi[0], pinv(psi[0])), pmul(psi[0], pinv(dpsi[0]))),
                  padd(pmul(dpsi[1], pinv(psi[1])), pmul(psi[1], pinv(dpsi[1]))), -1)
        Dp = padd(padd(pmul(pinv(dpsi[1]), psi[0]), pmul(pinv(psi[1]), dpsi[0])),
                  padd(pmul(pinv(dpsi[0]), psi[1]), pmul(pinv(psi[0]), dpsi[1])), -1)
    assert all(k % 2 == 0 for k in Ep) and all(abs(k) <= 2 * DEG for k in Ep)
    for k in Ep:  # E real even <=> symmetric coefficients; D antisymmetric
        assert Ep[k] == Ep.get(-k, 0)
    for k in Dp:
        assert Dp[k] == -Dp.get(-k, 0)
    return [Ep.get(2 * k, Fr(0)) for k in range(DEG + 1)] + [Dp.get(2 * k, Fr(0)) for k in range(1, DEG + 1)]


def rank_exact(cols):
    A = [list(r) for r in zip(*cols)]  # rows x cols
    rnk, ncol = 0, len(cols)
    for j in range(ncol):
        piv = next((i for i in range(rnk, len(A)) if A[i][j] != 0), None)
        if piv is None:
            continue
        A[rnk], A[piv] = A[piv], A[rnk]
        for i in range(len(A)):
            if i != rnk and A[i][j] != 0:
                f = A[i][j] / A[rnk][j]
                A[i] = [x - f * y for x, y in zip(A[i], A[rnk])]
        rnk += 1
    return rnk


def pyth(a, b):
    n = a * a + b * b
    return Fr(a * a - b * b, n), Fr(2 * a * b, n)


def jac_rank_at(pairs, phipair):
    RY = [[[C, -S], [S, C]] for C, S in pairs]
    dRY = [[[-S * H, -C * H], [C * H, -S * H]] for C, S in pairs]
    psi = state(RY)
    base = coords(psi)
    cp, sp = phipair
    colsEO, colsG = [], []
    for l in range(NL):
        mats = list(RY); mats[l] = dRY[l]
        # derivative of psi w.r.t. w_l: replace RY_l by dRY_l (linear in that factor)
        dpsi = state(mats)
        d = coords(psi, dpsi)
        colsEO.append(d)
        colsG.append([cp * x for x in d[:DEG + 1]] + [sp * x for x in d[DEG + 1:]])
    colsG.append([-sp * x for x in base[:DEG + 1]] + [cp * x for x in base[DEG + 1:]])
    return rank_exact(colsG), rank_exact(colsEO), base, RY


def check_against_pennylane(pairs, phipair, base):
    """Convert the exact point to angles and compare the exact Fourier coordinates with the PennyLane QNode."""
    w = np.array([2 * np.arctan2(float(S), float(C)) for C, S in pairs]).reshape(NL, 1)
    phi = np.arctan2(float(phipair[1]), float(phipair[0]))
    E = series(w, np.zeros((2, 1)))
    O = series(w, np.array([[np.pi / 2], [0.0]]))
    zz = zs
    Eex = sum(float(base[0]) * np.ones_like(zz) for _ in [0]) + sum(2 * float(base[k]) * np.cos(k * zz) for k in range(1, DEG + 1))
    Oex = sum(-2 * float(base[DEG + k]) * np.sin(k * zz) for k in range(1, DEG + 1))
    g = series(w, np.array([[phi], [0.0]]))
    return max(np.abs(E - Eex).max(), np.abs(O - Oex).max(),
               np.abs(g - np.cos(phi) * Eex - np.sin(phi) * Oex).max())


prng = np.random.default_rng(31)
results = []
for draw in range(6):
    pairs = []
    for _ in range(NL):
        a, b = prng.integers(1, 9, 2)
        while a == b:
            a, b = prng.integers(1, 9, 2)
        C, S = pyth(int(a), int(b))
        sgnC, sgnS = prng.choice([-1, 1], 2)
        pairs.append((sgnC * C, sgnS * S))
    a, b = prng.integers(1, 9, 2)
    phipair = pyth(int(a), int(b + (a == b)))
    rg, reo, base, _ = jac_rank_at(pairs, phipair)
    err = check_against_pennylane(pairs, phipair, base)
    results.append((rg, reo, err))
    print(f"(c) draw {draw}: exact rank J_g = {rg} (of 14), exact rank J_EO = {reo} (of 13); "
          f"exact coords vs PennyLane max err = {err:.1e}")
assert all(r[0] == 14 and r[1] == 13 for r in results)
print("(c) => dim image = 14 (and 13 for (E,O)) certified in exact rational arithmetic.")
