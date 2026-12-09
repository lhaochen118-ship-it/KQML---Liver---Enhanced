"""Second-reader engine (X-2, 2026-12-09).  Exact (mod-p) and float evaluation of data re-uploading circuits.

Why a new engine: rlib.py (first reviewer) is float64 only and its 2-qubit layer must be a signed permutation.  For
borderline decisions we need EXACT arithmetic.  This file adds that; everything combinatorial (coarse Pauli-path
criterion, path_terms, FFT-ANOVA in float, BFS distances) is REUSED from theory/review/rlib.py, and the float side of
this engine is cross-validated against rlib.evaluate in sr_validate.py.

Exact method (certificate of non-vanishing).
  * Single-qubit "Rot" slots are given by integer (Gaussian) matrices M = a I - i(b X + c Y + d Z) (full SU(2) up to
    the scalar sqrt(n), n = a^2+b^2+c^2+d^2), or restricted families (RY only: b=d=0, ...).  Scaling cancels in
    f = <0|U^{-1} P U|0>, so f at the rational point equals f at the normalised SU(2) point.
  * RX(x) = 1/2 [[u+1/u, -(u-1/u)], [-(u-1/u), u+1/u]] with u = e^{ix/2}: a Laurent polynomial in u with rational
    coefficients, inverse RX(1/u).  Hence F(u) := <0|U(u)^{-1} P U(u)|0> is a Laurent polynomial in u^2 whose
    coefficients are exactly the Fourier coefficients c_w (in Q(i)) of f at the rational parameter point.
  * Reduce mod a prime p = 1 (mod 1260) (so sqrt(-1) and roots of unity of order 2N, N = 2L+1 <= 9, exist in F_p),
    evaluate F on the grid u = eta^k (eta of order 2N), DFT over F_p -> c_w mod p.  Reduction Z[i][1/D] -> F_p is a ring
    homomorphism (p does not divide the denominators D: 2, quaternion norms, gate determinants - checked), so
    c_w mod p != 0  ==>  c_w != 0  (rigorous).  c_w mod p == 0 is "zero mod p" (not a certificate; a false zero has
    probability <= deg/p ~ 1e-7 per coefficient and is caught by the second independent (p, theta) pair).
  * Structural zeros are certified by Thm T (proved) - the numerics only check consistency.
"""
from __future__ import annotations

import itertools
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import rlib  # noqa: E402  (first reviewer's library: path criterion, FFT-ANOVA, bfs)

PRIMES = [1073740501, 1073737981, 1073735461, 1073734201, 1073725381]

# ----------------------------------------------------------------------------- Clifford two-qubit gates
_I2 = np.eye(2, dtype=complex)
_X = np.array([[0, 1], [1, 0]], complex)
_Y = np.array([[0, -1j], [1j, 0]])
_Z = np.diag([1, -1]).astype(complex)
_H2 = np.array([[1, 1], [1, -1]], complex)          # sqrt(2) * H   (integer)
_S = np.diag([1, 1j])
_CZ = np.diag([1, 1, 1, -1]).astype(complex)
_CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], complex)
_CNOT_R = np.array([[1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0], [0, 1, 0, 0]], complex)  # control b, target a
_SWAP = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], complex)
_ISWAP = np.array([[1, 0, 0, 0], [0, 0, 1j, 0], [0, 1j, 0, 0], [0, 0, 0, 1]], complex)
_CY = np.block([[np.eye(2), np.zeros((2, 2))], [np.zeros((2, 2)), _Y]]).astype(complex)

# name -> (integer Gaussian matrix M, scale s) with the actual unitary U = M / s.  Qubit order (a, b), a = MSB.
GATES = {
    "cz": (_CZ, 1.0),
    "cnot": (_CNOT, 1.0),
    "cy": (_CY, 1.0),
    "swap": (_SWAP, 1.0),
    "iswap": (_ISWAP, 1.0),
    "iswapdg": (_ISWAP.conj().T, 1.0),
    "zz90": (np.diag([1, 1j, 1j, 1]).astype(complex), 1.0),        # ∝ exp(-i pi/4 Z⊗Z): IsingZZ(pi/2) (QAOA-type)
    "dcnot": (_CNOT_R @ _CNOT, 1.0),                                 # CNOT(a,b) then CNOT(b,a)
    "czswap": (_SWAP @ _CZ, 1.0),
    "scz": (np.kron(_S, _I2) @ _CZ, 1.0),
    # non-monomial Cliffords (Hadamard-dressed): U = M / s
    "hcz": (np.kron(_H2, _I2) @ _CZ, np.sqrt(2)),                     # CZ then H on a
    "czh": (_CZ @ np.kron(_I2, _H2), np.sqrt(2)),                     # H on b then CZ
    "hhcnot": (np.kron(_H2, _H2) @ _CNOT, 2.0),                       # CNOT then H⊗H
    "cnoth": (np.kron(_I2, _H2) @ _CNOT, np.sqrt(2)),                 # CNOT then H on target
}
MONOMIAL = {k for k, (M, s) in GATES.items() if all((np.abs(M) > 1e-12).sum(axis=1) == 1)}

_PAULI = {0: _I2, 1: _X, 2: _Z, 3: _Y}   # rlib codes I=0, X=1, Z=2, Y=3
TABLE = {}
for _name, (_M, _s) in GATES.items():
    _U = _M / _s
    assert np.allclose(_U.conj().T @ _U, np.eye(4)), _name
    _t = {}
    for ca, cb in itertools.product(range(4), repeat=2):
        Q = _U.conj().T @ np.kron(_PAULI[ca], _PAULI[cb]) @ _U       # Heisenberg conjugation U^dag P U
        hits = [(da, db) for da, db in itertools.product(range(4), repeat=2)
                if abs(np.trace(np.kron(_PAULI[da], _PAULI[db]).conj().T @ Q) / 4) > 1e-9]
        assert len(hits) == 1, (_name, ca, cb)                         # Clifford: Pauli -> ±Pauli
        _t[(ca, cb)] = hits[0]
    TABLE[_name] = _t


def _heis(state, kind, a, b):
    s = list(state)
    s[a], s[b] = TABLE[kind][(s[a], s[b])]
    return tuple(s)


RLIB_CLIFFORD_ORIG = rlib._clifford
rlib._clifford = _heis   # rlib.path_signatures now handles every gate in GATES (cz/cnot tables agree: checked in sr_validate)


def path_terms_and_mean(m, layers, obs, readout, w0):
    """Coarse-path prediction (rlib): set of nonzero ANOVA terms S != {} and whether the mean c_0 is allowed."""
    sigs = rlib.path_signatures(m, layers, obs, readout, w0)
    return rlib.path_terms(m, sigs), any(p == 0 for p, a in sigs), sigs


def path_max_count(m, layers, obs, readout, w0, q):
    """max over coarse paths of n_q (Thm T degree bound, consequence (iii) of review s.3); -1 if no path survives."""
    start = tuple(rlib._CODE[obs.get(k, "I")] for k in range(m))
    if readout:
        opts = [[0] if c == 0 else [1, 2, 3] for c in start]
        states = {(s, 0) for s in itertools.product(*opts)}
    else:
        states = {(start, 0)}
    for gates in reversed(layers):
        new = set()
        for s, n in states:
            for kind, a, b in reversed(gates):
                s = _heis(s, kind, a, b)
            new.add((s, n))
        states = set()
        for s, n in new:
            opts = [[(0, 0)] if c == 0 else [(1, 0), (2, 1), (3, 1)] for c in s]
            for ch in itertools.product(*opts):
                states.add((tuple(c for c, _ in ch), n + ch[q][1]))
    if not w0:
        states = {t for t in states if all(c in (0, 2) for c in t[0])}
    return max((n for _, n in states), default=-1)


# ----------------------------------------------------------------------------- parameters
def rand_quat(rng, family, R=1 << 14):
    """Integer quaternion (a,b,c,d) for the requested rotation family; returns list of factors (applied right-to-left
    as matrices) so that composite families (e.g. RZ·RY) are products of one-axis factors."""
    r = lambda: int(rng.integers(-R, R + 1))
    def nz():
        while True:
            v = r()
            if v != 0:
                return v
    if family == "full":
        return [(nz(), r(), r(), r())]
    if family == "ry":
        return [(nz(), 0, nz(), 0)]
    if family == "rx":
        return [(nz(), nz(), 0, 0)]
    if family == "rz":
        return [(nz(), 0, 0, nz())]
    if family == "rzry":            # RZ(c) RY(b): RY first in time
        return [(nz(), 0, nz(), 0), (nz(), 0, 0, nz())]
    if family == "ryrz":
        return [(nz(), 0, 0, nz()), (nz(), 0, nz(), 0)]
    if family == "rxry":
        return [(nz(), 0, nz(), 0), (nz(), nz(), 0, 0)]
    if family == "id":
        return [(1, 0, 0, 0)]
    if family == "h":               # fixed Hadamard (up to scalar): H ∝ (X+Z)  -> quaternion (0, 1, 0, 1) * (-i) phase
        return "H"
    raise ValueError(family)


def quat_matrix(f):
    """complex 2x2 (unnormalised) and its norm."""
    if f == "H":
        return _H2.copy(), 2.0
    M = np.eye(2, dtype=complex)
    n = 1.0
    for a, b, c, d in f:
        F = a * _I2 - 1j * (b * _X + c * _Y + d * _Z)
        M = F @ M
        n *= (a * a + b * b + c * c + d * d)
    return M, n


# ----------------------------------------------------------------------------- circuit
def build_ops(m, layers, readout, w0, keyfun):
    """Time-ordered op list (E030 convention): W_0; per layer: RX(x_q), Rot (W_l), two-qubit gates; readout Rot.
    keyfun(slot) -> parameter key, slot = ('w0', q) | ('w', l, q) | ('r', q).  Key None = identity (no gate)."""
    ops = []
    if w0:
        ops += [("u", q, keyfun(("w0", q))) for q in range(m)]
    for l, gates in enumerate(layers):
        for q in range(m):
            ops.append(("x", q))
            ops.append(("u", q, keyfun(("w", l, q))))
        ops += [("g", k, a, b) for k, a, b in gates]
    if readout:
        ops += [("u", q, keyfun(("r", q))) for q in range(m)]
    return [o for o in ops if not (o[0] == "u" and o[2] is None)]


class Field:
    """Arithmetic context.  p=None -> complex128 float;  p prime -> int64 mod p (Gaussian ints via sqrt(-1) mod p)."""

    def __init__(self, p=None, N=None):
        self.p = p
        if p is not None:
            import sympy
            g = int(sympy.primitive_root(p))
            self.i = pow(g, (p - 1) // 4, p)
            assert self.i * self.i % p == p - 1
            self.N = N
            self.eta = pow(g, (p - 1) // (2 * N), p) if N else None
            self.dtype = np.int64
        else:
            self.dtype = complex

    def conv(self, A):
        """complex Gaussian-integer array -> field array."""
        A = np.asarray(A)
        if self.p is None:
            return A.astype(complex)
        re = np.rint(A.real).astype(np.int64); im = np.rint(A.imag).astype(np.int64)
        assert np.allclose(re + 1j * im, A), "matrix must be Gaussian-integer for mod-p arithmetic"
        return (re % self.p + (im % self.p) * self.i) % self.p

    def inv(self, a):
        return pow(int(a) % self.p, self.p - 2, self.p)

    def mat_inv(self, M):
        """inverse of a small square matrix over the field."""
        if self.p is None:
            return np.linalg.inv(M)
        p = self.p
        n = M.shape[0]
        A = np.concatenate([M.astype(object) % p, np.eye(n, dtype=object)], axis=1)
        for c in range(n):
            r = next(r for r in range(c, n) if A[r, c] % p)
            A[[c, r]] = A[[r, c]]
            A[c] = (A[c] * self.inv(A[c, c])) % p
            for r in range(n):
                if r != c and A[r, c]:
                    A[r] = (A[r] - A[r, c] * A[c]) % p
        return A[:, n:].astype(np.int64)


def _apply1(F, psi, U, q, m):
    """psi (G, 2^m); U (2,2) or (G,2,2) field arrays."""
    G = psi.shape[0]
    A, B = 1 << q, 1 << (m - 1 - q)
    v = psi.reshape(G, A, 2, B)
    a0, a1 = v[:, :, 0, :], v[:, :, 1, :]
    if U.ndim == 2:
        u00, u01, u10, u11 = U[0, 0], U[0, 1], U[1, 0], U[1, 1]
    else:
        u = U[:, :, :, None, None]
        u00, u01, u10, u11 = u[:, 0, 0], u[:, 0, 1], u[:, 1, 0], u[:, 1, 1]
    if F.p is None:
        n0 = u00 * a0 + u01 * a1; n1 = u10 * a0 + u11 * a1
    else:
        p = F.p
        n0 = (u00 * a0 + u01 * a1 % p) % p; n1 = (u10 * a0 + u11 * a1 % p) % p   # < 2^60 + 2^30: no overflow
    return np.stack([n0, n1], axis=2).reshape(G, -1)


def _apply2(F, psi, M, a, b, m):
    """general 4x4 (field) on qubits (a, b) with a the most significant of the pair in M's index."""
    G = psi.shape[0]
    if a > b:   # reorder so that the smaller index is the MSB of the 4x4 matrix
        P = np.array([0, 2, 1, 3])
        M = M[np.ix_(P, P)]; a, b = b, a
    A, B, C = 1 << a, 1 << (b - a - 1), 1 << (m - 1 - b)
    v = psi.reshape(G, A, 2, B, 2, C)
    ins = [v[:, :, i, :, j, :] for i in (0, 1) for j in (0, 1)]
    outs = []
    nzr = [[c for c in range(4) if (abs(M[r, c]) > 1e-15 if F.p is None else M[r, c] != 0)] for r in range(4)]
    if all(len(z) == 1 for z in nzr):   # monomial fast path (signed/phased permutation)
        for r in range(4):
            c = nzr[r][0]; mc = M[r, c]
            if (F.p is None and mc == 1) or (F.p is not None and mc == 1):
                outs.append(ins[c])
            else:
                outs.append(ins[c] * mc if F.p is None else ins[c] * mc % F.p)
        out = np.empty_like(v)
        for r in range(4):
            out[:, :, r >> 1, :, r & 1, :] = outs[r]
        return out.reshape(G, -1)
    for r in range(4):
        acc = None
        for c in range(4):
            mc = M[r, c]
            if (F.p is None and abs(mc) < 1e-15) or (F.p is not None and mc == 0):
                continue
            t = ins[c] * mc if F.p is None else (ins[c] * mc) % F.p
            acc = t if acc is None else (acc + t if F.p is None else (acc + t) % F.p)
        outs.append(acc if acc is not None else np.zeros_like(ins[0]))
    out = np.empty_like(v)
    for r in range(4):
        out[:, :, r >> 1, :, r & 1, :] = outs[r]
    return out.reshape(G, -1)


def _rx_field(F, u):
    """u: (G,) field values (or complex). returns RX(u) (G,2,2) and (RX(u)^{-1})^T = RX(1/u)."""
    if F.p is None:
        ui = 1 / u
        c = (u + ui) / 2; s = -(u - ui) / 2
        ci, si = (ui + u) / 2, -(ui - u) / 2
    else:
        p = F.p
        ui = np.array([pow(int(x), p - 2, p) for x in u], dtype=np.int64) if len(u) < 64 else _vinv(u, p)
        h = F.inv(2)
        c = (u + ui) % p * h % p; s = (p - (u - ui) % p) % p * h % p
        ci, si = c, (p - s) % p
    R = np.empty((len(u), 2, 2), dtype=F.dtype); Ri = np.empty_like(R)
    R[:, 0, 0] = c; R[:, 1, 1] = c; R[:, 0, 1] = s; R[:, 1, 0] = s
    Ri[:, 0, 0] = ci; Ri[:, 1, 1] = ci; Ri[:, 0, 1] = si; Ri[:, 1, 0] = si
    return R, Ri


def _vinv(u, p):
    """vectorised modular inverse via exponentiation by squaring (int64-safe since p < 2^30)."""
    res = np.ones_like(u); base = u % p; e = p - 2
    while e:
        if e & 1:
            res = res * base % p
        base = base * base % p
        e >>= 1
    return res


def _mul(F, A, B):
    if F.p is None:
        return A @ B
    p = F.p
    if A.ndim == 2 and B.ndim == 2:
        return (A.astype(object) @ B.astype(object) % p).astype(np.int64)
    # batched 2x2
    out = np.empty(np.broadcast_shapes(A.shape, B.shape), dtype=np.int64)
    for i in range(2):
        for j in range(2):
            out[..., i, j] = (A[..., i, 0] * B[..., 0, j] % p + A[..., i, 1] * B[..., 1, j] % p) % p
    return out


class Circuit:
    def __init__(self, m, layers, obs, readout, w0, keyfun, params, F):
        """params: key -> factor spec (from rand_quat).  F: Field."""
        self.m, self.F = m, F
        self.ops = build_ops(m, layers, readout, w0, keyfun)
        self.U1, self.U1it = {}, {}
        for key, f in params.items():
            M, n = quat_matrix(f)
            if F.p is None:
                Mn = M / np.sqrt(n) if f != "H" else M / np.sqrt(2)
                self.U1[key] = Mn; self.U1it[key] = np.linalg.inv(Mn).T
            else:
                if int(round(n)) % F.p == 0:
                    raise ValueError("bad prime for quaternion norm")
                Mf = F.conv(M)
                self.U1[key] = Mf; self.U1it[key] = F.mat_inv(Mf).T.copy()
        self.U2, self.U2it = {}, {}
        for _, k, a, b in [o for o in self.ops if o[0] == "g"]:
            if k not in self.U2:
                M, s = GATES[k]
                if F.p is None:
                    U = M / s; self.U2[k] = U; self.U2it[k] = np.linalg.inv(U).T
                else:
                    Mf = F.conv(M); self.U2[k] = Mf; self.U2it[k] = F.mat_inv(Mf).T.copy()
        self.P = [F.conv(_PAULI[rlib._CODE[obs.get(q, "I")]]) for q in range(m)]

    def evaluate(self, Ugrid):
        """Ugrid: (G, m) field values of u_q = e^{i x_q / 2}.  Returns F(u) = <0|U^{-1} P U|0> (G,)."""
        F, m = self.F, self.m
        G = Ugrid.shape[0]
        psi = np.zeros((G, 1 << m), dtype=F.dtype); psi[:, 0] = 1
        bra = psi.copy()
        RX = [_rx_field(F, Ugrid[:, q]) for q in range(m)]
        # merge consecutive single-qubit ops on the same qubit (RX then Rot) for speed
        ops = self.ops
        i = 0
        while i < len(ops):
            o = ops[i]
            if o[0] == "g":
                _, k, a, b = o
                psi = _apply2(F, psi, self.U2[k], a, b, m)
                bra = _apply2(F, bra, self.U2it[k], a, b, m)
                i += 1
                continue
            q = o[1]
            if o[0] == "x":
                A, Ai = RX[q]
                if i + 1 < len(ops) and ops[i + 1][0] == "u" and ops[i + 1][1] == q:
                    k = ops[i + 1][2]
                    A = _mul(F, self.U1[k][None], A); Ai = _mul(F, self.U1it[k][None], Ai)
                    i += 1
            else:
                A, Ai = self.U1[o[2]], self.U1it[o[2]]
            psi = _apply1(F, psi, A, q, m)
            bra = _apply1(F, bra, Ai, q, m)
            i += 1
        for q in range(m):
            psi = _apply1(F, psi, self.P[q], q, m)
        if F.p is None:
            return np.sum(bra * psi, axis=1)
        p = F.p
        return (bra * psi % p).sum(axis=1) % p      # each term < 2^30, <= 2^10 terms: no overflow


def grid_values(circ, N, chunk=1 << 17):
    """F on the full grid u_q = eta^{k_q} (k_q in Z_N) / float u = e^{i pi k/N}; returns array (N,)*m."""
    F, m = circ.F, circ.m
    idx = np.indices((N,) * m).reshape(m, -1).T
    if F.p is None:
        base = np.exp(1j * np.pi * np.arange(N) / N)
    else:
        base = np.array([pow(F.eta, k, F.p) for k in range(N)], dtype=np.int64)
    out = np.empty(idx.shape[0], dtype=F.dtype)
    per = max(1, chunk // (1 << m))
    for s in range(0, idx.shape[0], per):
        out[s:s + per] = circ.evaluate(base[idx[s:s + per]])
    return out.reshape((N,) * m)


def dft_modp(vals, F):
    """unnormalised DFT over F_p along every axis with zeta = eta^2 (order N): C[w] = sum_k f(k) zeta^{-w k}."""
    p, N = F.p, vals.shape[0]
    zeta = F.eta * F.eta % p
    Zm = np.array([[pow(zeta, (-w * k) % N, p) for k in range(N)] for w in range(N)], dtype=np.int64)
    A = vals
    for ax in range(A.ndim):
        A = np.moveaxis(A, ax, 0)
        out = np.zeros_like(A)
        for w in range(N):
            acc = np.zeros(A.shape[1:], dtype=np.int64)
            for k in range(N):
                acc = (acc + A[k] * Zm[w, k] % p) % p
            out[w] = acc
        A = np.moveaxis(out, 0, ax)
    return A


def support_from_mask(nzmask):
    """nzmask: bool array (N,)*m of nonzero coefficients.  Returns (set of supports S != {} as tuples, mean_nonzero,
    per-qubit max |w_q|)."""
    m = nzmask.ndim; N = nzmask.shape[0]
    freqs = np.fft.fftfreq(N, 1 / N).astype(int)
    code = np.zeros((N,) * m, dtype=np.int64)
    for q in range(m):
        sh = [1] * m; sh[q] = N
        code = code + ((freqs != 0).astype(np.int64) << q).reshape(sh)
    cnt = np.bincount(code.ravel(), weights=nzmask.ravel().astype(float), minlength=1 << m)
    terms = set()
    for c in range(1, 1 << m):
        if cnt[c] > 0:
            terms.add(tuple(q for q in range(m) if c >> q & 1))
    deg = []
    for q in range(m):
        sh = [1] * m; sh[q] = N
        absf = np.broadcast_to(np.abs(freqs).reshape(sh), nzmask.shape)
        deg.append(int(absf[nzmask].max()) if nzmask.any() else -1)
    return terms, bool(nzmask[(0,) * m]), deg


def exact_terms_modp(m, layers, obs, readout, w0, keyfun, params, p):
    L = len(layers); N = 2 * L + 1
    F = Field(p, N)
    circ = Circuit(m, layers, obs, readout, w0, keyfun, params, F)
    C = dft_modp(grid_values(circ, N), F)
    return support_from_mask(C != 0)


def float_anova(m, layers, obs, readout, w0, keyfun, params):
    """float64 FFT-ANOVA at the SAME (normalised) parameter point; returns rel var per S (dict), rel mean^2, tot."""
    L = len(layers); N = 2 * L + 1
    F = Field(None)
    circ = Circuit(m, layers, obs, readout, w0, keyfun, params, F)
    vals = grid_values(circ, N)
    assert np.abs(vals.imag).max() < 1e-9
    C = np.fft.fftn(vals.real) / N ** m
    var, tot, _ = rlib.anova(m, C)
    mean2 = float(abs(C[(0,) * m]) ** 2)
    return var, tot, mean2


# ----------------------------------------------------------------------------- key functions (parameter tying)
def keyfun_for(tying):
    if tying == "indep":
        return lambda s: s
    if tying == "tie_qubits":        # same Rot on every qubit within a layer slot
        return lambda s: s[:-1]
    if tying == "tie_layers":        # same Rot for a qubit in every trainable layer (W_0/readout separate)
        return lambda s: ("w", s[2]) if s[0] == "w" else s
    if tying == "tie_all":           # one global Rot everywhere
        return lambda s: "g"
    raise ValueError(tying)


def all_keys(m, L, readout, w0, keyfun):
    slots = ([("w0", q) for q in range(m)] if w0 else []) + [("w", l, q) for l in range(L) for q in range(m)] + \
            ([("r", q) for q in range(m)] if readout else [])
    out = []
    for s in slots:
        k = keyfun(s)
        if k is not None and k not in out:
            out.append(k)
    return out
