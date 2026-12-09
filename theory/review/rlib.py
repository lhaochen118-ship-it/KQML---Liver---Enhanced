"""Reviewer's independent library (does NOT import theory/scripts or E030): exact functional-ANOVA of
data re-uploading circuits on the (2L+1)^m grid + coarse Pauli-path (symplectic) criterion + cones.

Circuit (time order, E030 convention):  [W_0 = Rot on all q] (optional)
   for l = 1..L:  S_l = RX(x_q) on every q ; W_l = Rot(a,b,c) = RZ(c) RY(b) RZ(a) on every q ; E_l = list of
                  two-qubit gates ('cz', a, b) / ('cnot', control, target) in listed time order
   readout Rot on every q (optional) ;  observable = Pauli string {qubit: 'X'|'Y'|'Z'}.
f(x) = <0|U(x)^dag P U(x)|0>.  Under x ~ U[0,2pi)^m the ANOVA term of S has variance sum_{supp(w)=S} |c_w|^2.
"""
from __future__ import annotations

import itertools

import numpy as np

TOL = 1e-22

_P = {"I": np.eye(2, dtype=complex), "X": np.array([[0, 1], [1, 0]], complex),
      "Y": np.array([[0, -1j], [1j, 0]]), "Z": np.diag([1.0 + 0j, -1.0])}


def rz(t):
    return np.diag([np.exp(-0.5j * t), np.exp(0.5j * t)])


def ry(t):
    return np.array([[np.cos(t / 2), -np.sin(t / 2)], [np.sin(t / 2), np.cos(t / 2)]], complex)


def rot(a, b, c):
    return rz(c) @ ry(b) @ rz(a)


def _apply_fixed(psi, U, q):
    # psi shape (G, 2, ..., 2); axis of qubit q is q+1
    return np.moveaxis(np.tensordot(U, psi, axes=([1], [q + 1])), 0, q + 1)


def _apply_rx_batch(psi, c, s, q):
    a0 = np.take(psi, 0, axis=q + 1)
    a1 = np.take(psi, 1, axis=q + 1)
    sh = (-1,) + (1,) * (psi.ndim - 2)
    c = c.reshape(sh); s = s.reshape(sh)
    n0 = c * a0 - 1j * s * a1
    n1 = -1j * s * a0 + c * a1
    return np.stack([n0, n1], axis=q + 1)


def _apply_2q(psi, kind, a, b):
    psi = psi.copy()
    if kind == "cz":
        idx = [slice(None)] * psi.ndim
        idx[a + 1] = 1; idx[b + 1] = 1
        psi[tuple(idx)] *= -1
        return psi
    # cnot control a target b: on the a=1 slice swap b=0 <-> b=1
    i0 = [slice(None)] * psi.ndim; i1 = [slice(None)] * psi.ndim
    i0[a + 1] = 1; i0[b + 1] = 0
    i1[a + 1] = 1; i1[b + 1] = 1
    t = psi[tuple(i0)].copy()
    psi[tuple(i0)] = psi[tuple(i1)]
    psi[tuple(i1)] = t
    return psi


def random_params(m, L, rng, w0=True, readout=True):
    return {"w0": [rot(*rng.uniform(0, 2 * np.pi, 3)) for _ in range(m)] if w0 else None,
            "W": [[rot(*rng.uniform(0, 2 * np.pi, 3)) for _ in range(m)] for _ in range(L)],
            "R": [rot(*rng.uniform(0, 2 * np.pi, 3)) for _ in range(m)] if readout else None}


def _signed_perm(m, ops):
    """ops: list of ('cz'|'cnot', a, b) in time order, or ('pauli', {q: P}).  Returns (src, phase) with
    (U psi)[j] = phase[j] * psi[src[j]] over the 2^m basis (qubit 0 = most significant bit)."""
    dim = 1 << m
    idx = np.arange(dim)
    bit = lambda q, v: (v >> (m - 1 - q)) & 1
    src = idx.copy(); phase = np.ones(dim, complex)
    for op in ops:  # compose: new_psi[j] = ph(j) * psi_old[s(j)]
        if op[0] == "pauli":
            s_op = idx.copy(); ph = np.ones(dim, complex)
            for q, P in op[1].items():
                b = bit(q, s_op)
                if P in ("X", "Y"):
                    s_op = s_op ^ (1 << (m - 1 - q))
                # value of bit q of the *output* index j
                bj = bit(q, idx)
                if P == "Z":
                    ph = ph * np.where(bj == 1, -1, 1)
                elif P == "Y":  # Y|0> = i|1>, Y|1> = -i|0>  => output bit 1 gets +i, output bit 0 gets -i
                    ph = ph * np.where(bj == 1, 1j, -1j)
        else:
            kind, a, b = op
            if kind == "cz":
                s_op = idx.copy(); ph = np.where((bit(a, idx) & bit(b, idx)) == 1, -1.0, 1.0).astype(complex)
            else:
                s_op = idx ^ (bit(a, idx) << (m - 1 - b)); ph = np.ones(dim, complex)
        # total: new[j] = ph[j] * old_total[s_op[j]] = ph[j] * phase[s_op[j]] * psi0[src[s_op[j]]]
        phase = ph * phase[s_op]; src = src[s_op]
    return src, phase


def evaluate(m, layers, params, obs, X, _cache={}):
    """X: (G, m) inputs. layers: list (len L) of gate lists. Returns f on X (real) and max |imag|."""
    G = X.shape[0]
    key = (m, repr(layers), repr(sorted(obs.items())))
    if key not in _cache:
        _cache.clear()
        _cache[key] = ([_signed_perm(m, g) for g in layers], _signed_perm(m, [("pauli", obs)]))
    perms, operm = _cache[key]
    psi = np.zeros((G, 1 << m), complex)
    psi[:, 0] = 1
    def apply1(psi, U, q):  # U: (2,2) or (G,2,2)
        A, B = 1 << q, 1 << (m - 1 - q)
        v = psi.reshape(G, A, 2, B)
        a0, a1 = v[:, :, 0, :], v[:, :, 1, :]
        if U.ndim == 2:
            n0 = U[0, 0] * a0 + U[0, 1] * a1; n1 = U[1, 0] * a0 + U[1, 1] * a1
        else:
            u = U[:, :, :, None, None]
            n0 = u[:, 0, 0] * a0 + u[:, 0, 1] * a1; n1 = u[:, 1, 0] * a0 + u[:, 1, 1] * a1
        return np.stack([n0, n1], axis=2).reshape(G, -1)
    if params["w0"] is not None:
        for q in range(m):
            psi = apply1(psi, params["w0"][q], q)
    for l, gates in enumerate(layers):
        for q in range(m):
            c, s = np.cos(X[:, q] / 2), np.sin(X[:, q] / 2)
            RX = np.empty((G, 2, 2), complex)
            RX[:, 0, 0] = c; RX[:, 1, 1] = c; RX[:, 0, 1] = -1j * s; RX[:, 1, 0] = -1j * s
            psi = apply1(psi, params["W"][l][q] @ RX, q)  # Rot after RX
        if gates:
            src, ph = perms[l]
            psi = psi[:, src] * ph
    if params["R"] is not None:
        for q in range(m):
            psi = apply1(psi, params["R"][q], q)
    src, ph = operm
    phi = psi[:, src] * ph
    val = np.sum(np.conj(psi) * phi, axis=1)
    return val.real, np.abs(val.imag).max()


def fourier(m, layers, params, obs, chunk=1 << 18):
    L = len(layers)
    N = 2 * L + 1
    grid = 2 * np.pi * np.arange(N) / N
    idx = np.indices((N,) * m).reshape(m, -1).T
    G = idx.shape[0]
    per = max(1, chunk // (2 ** m))
    vals = np.empty(G)
    for s in range(0, G, per):
        v, im = evaluate(m, layers, params, obs, grid[idx[s:s + per]])
        assert im < 1e-10
        vals[s:s + per] = v
    return np.fft.fftn(vals.reshape((N,) * m)) / N ** m  # c_w with w_q in Z_N (|w_q| <= L)


def anova(m, C):
    """Returns dict S -> variance, total variance, per-feature max |w_q| among coefficients with rel power > TOL."""
    N = C.shape[0]
    L = (N - 1) // 2
    Pw = np.abs(C) ** 2
    tot = Pw.sum() - Pw[(0,) * m]
    nzmask = [None] * m
    freqs = np.fft.fftfreq(N, 1 / N).astype(int)
    var = {}
    supp_code = np.zeros((N,) * m, dtype=np.int64)
    for q in range(m):
        sh = [1] * m; sh[q] = N
        supp_code = supp_code + ((freqs != 0).astype(np.int64) << q).reshape(sh)
    flat_code = supp_code.ravel(); flat_P = Pw.ravel()
    sums = np.bincount(flat_code, weights=flat_P, minlength=1 << m)
    for r in range(1, m + 1):
        for S in itertools.combinations(range(m), r):
            var[S] = sums[sum(1 << q for q in S)]
    deg = []
    for q in range(m):
        sh = [1] * m; sh[q] = N
        absf = np.broadcast_to(np.abs(freqs).reshape(sh), Pw.shape)
        big = Pw / tot > TOL if tot > 0 else np.zeros_like(Pw, bool)
        deg.append(int(absf[big].max()) if big.any() else 0)
    return var, tot, deg


def exact_terms(m, layers, obs, rng, readout=True, w0=True, n_seeds=2):
    """Nonzero ANOVA term sets per seed + gap diagnostics."""
    sets, degs, gaps = [], [], []
    for _ in range(n_seeds):
        p = random_params(m, len(layers), rng, w0, readout)
        var, tot, deg = anova(m, fourier(m, layers, p, obs))
        if tot <= 1e-28:
            sets.append(frozenset()); degs.append([0] * m); gaps.append((0.0, 1.0)); continue
        rel = {S: v / tot for S, v in var.items()}
        nz = frozenset(S for S, v in rel.items() if v > TOL)
        sets.append(nz); degs.append(deg)
        gaps.append((max([v for S, v in rel.items() if S not in nz], default=0.0),
                     min([v for S, v in rel.items() if S in nz], default=1.0)))
    return sets, degs, gaps


# ------------------------------------------------------------------ combinatorial criteria
# Pauli codes: I=0, X=1, Z=2, Y=3 as (x bit) | (z bit << 1)
_CODE = {"I": 0, "X": 1, "Z": 2, "Y": 3}


def _clifford(state, kind, a, b):
    s = list(state)
    xa, za = s[a] & 1, s[a] >> 1
    xb, zb = s[b] & 1, s[b] >> 1
    if kind == "cz":
        za ^= xb; zb ^= xa
    else:  # cnot control a, target b (Heisenberg conjugation): x_b ^= x_a, z_a ^= z_b
        xb ^= xa; za ^= zb
    s[a] = xa | (za << 1); s[b] = xb | (zb << 1)
    return tuple(s)


def path_signatures(m, layers, obs, readout=True, w0=True):
    """Reachable (parity mask, active mask) of n_q = #encodings where the Pauli path carries Y or Z on q.
    Without W_0 the final Pauli string must lie in {I, Z}^m (necessary for <0|P|0> != 0)."""
    start = tuple(_CODE[obs.get(q, "I")] for q in range(m))
    if readout:
        opts = [[0] if c == 0 else [1, 2, 3] for c in start]
        states = {(s, 0, 0) for s in itertools.product(*opts)}
    else:
        states = {(start, 0, 0)}
    for gates in reversed(layers):
        new = set()
        for s, par, act in states:
            for kind, a, b in reversed(gates):
                s = _clifford(s, kind, a, b)
            new.add((s, par, act))
        states = new
        new = set()
        for s, par, act in states:
            opts = [[(0, 0)] if c == 0 else [(1, 0), (2, 1), (3, 1)] for c in s]
            for ch in itertools.product(*opts):
                p2, a2 = par, act
                for q, (_, cnt) in enumerate(ch):
                    if cnt:
                        p2 ^= 1 << q; a2 |= 1 << q
                new.add((tuple(c for c, _ in ch), p2, a2))
        states = new
    if not w0:
        states = {t for t in states if all(c in (0, 2) for c in t[0])}
    return {(par, act) for _, par, act in states}


def path_terms(m, sigs):
    out = set()
    for r in range(1, m + 1):
        for S in itertools.combinations(range(m), r):
            Sm = sum(1 << q for q in S)
            if any((a & Sm) == Sm and (p & ~Sm) == 0 for p, a in sigs):
                out.add(S)
    return frozenset(out)


def seq_cone(m, layers, obs):
    """Gate-by-gate backward support cone (no commutation) -> feature set."""
    cone = set(obs)
    feats = set()
    for gates in reversed(layers):
        for kind, a, b in reversed(gates):
            if a in cone or b in cone:
                cone |= {a, b}
        feats |= cone
    return feats


def bfs_dist(m, edges, src=0):
    adj = {v: set() for v in range(m)}
    for a, b in edges:
        adj[a].add(b); adj[b].add(a)
    dist = {src: 0}
    frontier = [src]
    while frontier:
        nxt = []
        for v in frontier:
            for u in adj[v]:
                if u not in dist:
                    dist[u] = dist[v] + 1; nxt.append(u)
        frontier = nxt
    return dist


def features(terms):
    return set(q for S in terms for q in S)
