"""T-THEORY / Conj-2: three checks supporting CONJ2_MULTILAYER.md
 (A) Theorem C (CZ, feature level): Clifford witness. For a graph G, observable Z_0, L layers, readout Rot or not,
     and any q with dist_G(0,q) <= r (r = L with readout, L-1 without), the explicit parameter point of the proof
     (Rot in {I, RY(pi/2)}, x_k = 0 for k != q) gives f = +-cos(x_q) exactly  (q != 0).
 (B) Proposition P2 (L = 2, CZ, readout): the GF(2) obstruction for main effects of boundary qubits (dist = 2)
     equals the Pauli-path criterion, and the corollary (N(0) independent: main effect of q vanishes iff
     N(0) subset of N(q) and |N(0)| even) - on random graphs; exact ANOVA on named graphs.
 (C) CNOT: the cheap "symplectic may-cone" (flags x/z per qubit) vs exact path features vs E030 sequential cone.
Seeds: 2027 (graphs), 5 (parameters). Run: .venv/bin/python theory/scripts/conj2_witness_and_parity.py
"""
import itertools
import sys
from collections import deque
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from conj2_pauli_path import e030, empirical_terms, path_signatures, predicted_terms  # noqa: E402

I3 = (0.0, 0.0, 0.0)
H3 = (0.0, np.pi / 2, 0.0)  # Rot(0, pi/2, 0) = RY(pi/2): conjugation maps Z <-> X up to sign


def simulate(m, L, edges, x, rot0, rots, readout):
    """Exact statevector; time order W_0, [S_l, W_l, E_l]_{l=1..L}, readout; returns <Z_0> (CZ entanglers)."""
    psi = np.zeros((1,) + (2,) * m, complex); psi[(0,) + (0,) * m] = 1
    for q in range(m):
        psi = e030.apply_1q(psi, e030.rot(*rot0[q]), q, m)
    for l in range(L):
        for q in range(m):
            t = x[q]; c, s = np.cos(t / 2), np.sin(t / 2)
            psi = e030.apply_1q(psi, np.array([[c, -1j * s], [-1j * s, c]]), q, m)
        for q in range(m):
            psi = e030.apply_1q(psi, e030.rot(*rots[l][q]), q, m)
        for a, b in edges:
            psi = e030.apply_2q(psi, "cz", a, b)
    if readout is not None:
        for q in range(m):
            psi = e030.apply_1q(psi, e030.rot(*readout[q]), q, m)
    p = np.abs(psi[0]) ** 2
    return float(p[0].sum() - p[1].sum())


def bfs_path(m, edges, src, dst):
    adj = {v: set() for v in range(m)}
    for a, b in edges:
        adj[a].add(b); adj[b].add(a)
    prev, dq = {src: None}, deque([src])
    while dq:
        v = dq.popleft()
        for u in sorted(adj[v]):
            if u not in prev:
                prev[u] = v; dq.append(u)
    if dst not in prev:
        return None
    path = [dst]
    while path[-1] != src:
        path.append(prev[path[-1]])
    return path[::-1]


def witness(m, L, edges, q, final_rot):
    """Parameter point of the proof of Theorem C. Layers indexed 1..L in time; rots[l-1] = W_l."""
    path = bfs_path(m, edges, 0, q); d = len(path) - 1
    r = L if final_rot else L - 1
    assert 1 <= d <= r
    rot0 = [I3] * m
    rots = [[I3] * m for _ in range(L)]
    readout = [I3] * m if final_rot else None
    if d == L:                      # create X on qubit 0 at the readout
        readout[0] = H3
    else:                           # park Z_0 until W_{d+1}, then create X
        rots[d][0] = H3             # rots[d] is W_{d+1}
    for j in range(d, 0, -1):       # after E_j (backwards) X sits on path[d-j]
        rots[j - 1][path[d - j]] = H3
        if j >= 2:
            rots[j - 1][path[d - j + 1]] = H3
    return rot0, rots, readout


def check_A(n_graphs=60, rng=None):
    worst, count = 0.0, 0
    for _ in range(n_graphs):
        m = int(rng.integers(3, 8)); L = int(rng.integers(1, 5)); final_rot = bool(rng.random() < 0.6)
        p = rng.uniform(0.25, 0.6)
        edges = [(i, j) for i in range(m) for j in range(i + 1, m) if rng.random() < p]
        rng.shuffle(edges)
        r = L if final_rot else L - 1
        for q in range(1, m):
            path = bfs_path(m, edges, 0, q)
            if path is None or len(path) - 1 > r:
                continue
            rot0, rots, readout = witness(m, L, edges, q, final_rot)
            for xq in np.linspace(0, 2 * np.pi, 7):
                x = np.zeros(m); x[q] = xq
                val = simulate(m, L, edges, x, rot0, rots, readout)
                worst = max(worst, abs(abs(val) - abs(np.cos(xq))))
            x = np.zeros(m); s0 = simulate(m, L, edges, x, rot0, rots, readout)
            x[q] = np.pi; s1 = simulate(m, L, edges, x, rot0, rots, readout)
            assert abs(s0 + s1) < 1e-9 and abs(abs(s0) - 1) < 1e-9, (m, L, edges, q, s0, s1)
            count += 1
    print(f"(A) Clifford witness: {count} (graph, q) pairs; max | |f| - |cos x_q| | = {worst:.2e}; f(0) = -f(pi) = +-1 in all")


def gf2_main_effect_feasible(m, edges, q):
    """L = 2, CZ, readout: exists T subset N[0] with |T & M| odd and every v in N[0]\\T has even #nbrs in T?"""
    adj = {v: set() for v in range(m)}
    for a, b in edges:
        adj[a].add(b); adj[b].add(a)
    N0 = sorted({0} | adj[0]); M = adj[q] & adj[0]
    for bits in itertools.product([0, 1], repeat=len(N0)):
        T = {v for v, b in zip(N0, bits) if b}
        if len(T & M) % 2 == 1 and all(len(adj[v] & T) % 2 == 0 for v in N0 if v not in T):
            return True
    return False


def check_B(n_graphs=400, rng=None):
    agree = cor_applicable = cor_agree = zeros = 0; total = 0
    for _ in range(n_graphs):
        m = int(rng.integers(3, 8)); p = rng.uniform(0.25, 0.7)
        edges = [(i, j) for i in range(m) for j in range(i + 1, m) if rng.random() < p]
        adj = {v: set() for v in range(m)}
        for a, b in edges:
            adj[a].add(b); adj[b].add(a)
        sig = path_signatures(m, 2, edges, "cz", True)
        for q in range(1, m):
            path = bfs_path(m, edges, 0, q)
            if path is None or len(path) - 1 != 2:
                continue
            total += 1
            bfs_ok = any(par == (1 << q) for par, act in sig)  # main effect {q}: parity exactly e_q (a_q=1 implied)
            gf2_ok = gf2_main_effect_feasible(m, edges, q)
            agree += bfs_ok == gf2_ok; zeros += not bfs_ok
            if all(b not in adj[a] for a, b in itertools.combinations(adj[0], 2)):
                cor_applicable += 1
                cor_zero = adj[0] <= adj[q] and len(adj[0]) % 2 == 0
                cor_agree += cor_zero == (not bfs_ok)
    print(f"(B) L=2 boundary main effects: {total} (graph,q); GF(2) system == Pauli-path criterion: {agree}; "
          f"structural zeros: {zeros}; corollary applicable: {cor_applicable}, agrees: {cor_agree}")
    named = {
        "K24 (0,1 | 2..5)": (6, [(a, b) for a in (0, 1) for b in (2, 3, 4, 5)]),
        "K23 (0,1 | 2,3,4)": (5, [(a, b) for a in (0, 1) for b in (2, 3, 4)]),
        "K23 (0 on 2-side? no: 0 on 3-side) (0,1,2 | 3,4)": (5, [(a, b) for a in (0, 1, 2) for b in (3, 4)]),
        "diamond = ring4 + chord 1-3": (4, [(0, 1), (1, 2), (2, 3), (3, 0), (1, 3)]),
        "ring4 + pendant 2-4": (5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4)]),
        "ring4 + chord 0-2 (no boundary)": (4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),
    }
    for name, (m, edges) in named.items():
        pred = predicted_terms(m, path_signatures(m, 2, edges, "cz", True))
        alg = e030.algebraic_cone_features(m, 2, edges, "cz", True)
        cone_terms = {c for r in range(1, len(alg) + 1) for c in itertools.combinations(sorted(alg), r)}
        emp = empirical_terms(m, 2, edges, "cz", True, n_seeds=3, seed=5)
        print(f"   {name:48s} predicted zero terms in cone: {sorted(cone_terms - pred)}; exact == predicted (3 seeds): "
              f"{all(e == pred for e in emp)}")


def may_cone(m, L, edges, kind, final_rot):
    """Cheap symplectic may-analysis: flags (can_x, can_z) per qubit; feature q active if can_z at an encoding."""
    cx = [False] * m; cz = [False] * m; cz[0] = True
    if final_rot:
        cx[0] = True
    feats = set()
    for _ in range(L):
        if kind == "cz":
            ox = cx[:]
            for a, b in edges:
                cz[a] |= ox[b]; cz[b] |= ox[a]
        else:
            for c, t in reversed(edges):
                cx[t] |= cx[c]; cz[c] |= cz[t]
        for q in range(m):
            if cx[q] or cz[q]:
                cx[q] = cz[q] = True; feats.add(q)
    return feats


def check_C(n=400, rng=None):
    eq_may = eq_seq = 0
    for _ in range(n):
        m = int(rng.integers(3, 8)); L = int(rng.integers(1, 4)); p = rng.uniform(0.25, 0.7)
        edges = [(i, j) if rng.random() < 0.5 else (j, i) for i in range(m) for j in range(i + 1, m) if rng.random() < p]
        rng.shuffle(edges)
        sig = path_signatures(m, L, edges, "cnot", True)
        path_feats = {q for _, act in sig for q in range(m) if act >> q & 1}
        eq_may += may_cone(m, L, edges, "cnot", True) == path_feats
        eq_seq += e030.algebraic_cone_features(m, L, edges, "cnot", True) == path_feats
    print(f"(C) CNOT random circuits: {n}; symplectic may-cone == path features: {eq_may}; E030 sequential cone == path features: {eq_seq}")


if __name__ == "__main__":
    check_A(rng=np.random.default_rng(2027))
    check_B(rng=np.random.default_rng(2027))
    check_C(rng=np.random.default_rng(2027))
