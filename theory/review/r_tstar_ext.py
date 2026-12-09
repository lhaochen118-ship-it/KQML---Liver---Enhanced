"""Reviewer extension tests of Conj T* beyond CZ/CNOT, motivated by the reviewer's proof sketch in
REVIEW_2026-12-09.md s.3 (T* follows from linear independence of products of SO(3) matrix coefficients when every
Rot is an independent full-SU(2) rotation and W_0 is present; without W_0 the end condition must be {I,Z}^m).
  X1  generic Clifford two-qubit gates {CZ, CNOT, CY, SWAP, iSWAP} mixed, random graphs, W_0 on/off, readout on/off,
      observables Z_0 / X_0 / Z_0Z_1:  exact term set vs refined path criterion and vs the document's naive criterion
      (which ignores the end condition, i.e. assumes W_0).
  X2  scope boundary: Rot restricted to RY only (KQML-style local field) - coarse path criterion is no longer
      expected to be exact; report mismatches.
Seed: default_rng(515).  Run: .venv/bin/python theory/review/r_tstar_ext.py
"""
import itertools
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rlib  # noqa: E402

I2 = np.eye(2); X = rlib._P["X"]; Y = rlib._P["Y"]; Z = rlib._P["Z"]
P1 = {0: I2, 1: X, 2: Z, 3: Y}  # rlib codes: I=0, X=1, Z=2, Y=3
GATES = {
    "cz": np.diag([1, 1, 1, -1]).astype(complex),
    "cnot": np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], complex),
    "cy": np.block([[np.eye(2), np.zeros((2, 2))], [np.zeros((2, 2)), Y]]).astype(complex),
    "swap": np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], complex),
    "iswap": np.array([[1, 0, 0, 0], [0, 0, 1j, 0], [0, 1j, 0, 0], [0, 0, 0, 1]], complex),
}
TABLE = {}
for name, U in GATES.items():
    t = {}
    for ca, cb in itertools.product(range(4), repeat=2):
        Pm = np.kron(P1[ca], P1[cb])
        Q = U.conj().T @ Pm @ U
        for da, db in itertools.product(range(4), repeat=2):
            ov = np.trace(np.kron(P1[da], P1[db]).conj().T @ Q) / 4
            if abs(ov) > 1e-9:
                assert abs(abs(ov) - 1) < 1e-9
                t[(ca, cb)] = (da, db)
    assert len(t) == 16
    TABLE[name] = t


def heis(state, kind, a, b):
    s = list(state)
    s[a], s[b] = TABLE[kind][(s[a], s[b])]
    return tuple(s)


rlib._clifford = heis  # path_signatures uses rlib._clifford


def signed_perm(m, gates):
    dim = 1 << m
    U = np.eye(dim, dtype=complex)
    for kind, a, b in gates:
        # full matrix of the gate on qubits (a, b), qubit 0 = most significant
        G = np.zeros((dim, dim), complex)
        for i in range(dim):
            bits = [(i >> (m - 1 - k)) & 1 for k in range(m)]
            col = GATES[kind][:, bits[a] * 2 + bits[b]]
            for out in range(4):
                if col[out] != 0:
                    nb = list(bits); nb[a], nb[b] = out >> 1, out & 1
                    j = sum(v << (m - 1 - k) for k, v in enumerate(nb))
                    G[j, i] += col[out]
        U = G @ U
    src = np.array([int(np.flatnonzero(np.abs(U[j]) > 0.5)[0]) for j in range(dim)])
    ph = U[np.arange(dim), src]
    assert np.allclose(np.abs(ph), 1)
    return src, ph


_orig_sp = rlib._signed_perm


def _sp(m, ops):
    if ops and ops[0][0] == "pauli":
        return _orig_sp(m, ops)
    return signed_perm(m, ops)


rlib._signed_perm = _sp


def run(task):
    m, layers, obs, readout, w0, seed, family = (task[k] for k in ("m", "layers", "obs", "readout", "w0", "seed", "family"))
    rng = np.random.default_rng(515 + seed)
    sets = []
    for _ in range(2):
        p = rlib.random_params(m, len(layers), rng, w0, readout)
        if family == "ry":
            mk = lambda: rlib.ry(rng.uniform(0, 2 * np.pi))
            p = {"w0": [mk() for _ in range(m)] if w0 else None, "W": [[mk() for _ in range(m)] for _ in layers],
                 "R": [mk() for _ in range(m)] if readout else None}
        var, tot, _ = rlib.anova(m, rlib.fourier(m, layers, p, obs))
        sets.append(frozenset(S for S, v in var.items() if tot > 1e-28 and v / tot > rlib.TOL))
    ref = rlib.path_terms(m, rlib.path_signatures(m, layers, obs, readout, w0))
    naive = rlib.path_terms(m, rlib.path_signatures(m, layers, obs, readout, True))
    return dict(task, seed_dep=sets[0] != sets[1], ok=sets[0] == ref and sets[0] == sets[1],
                ok_naive=sets[0] == naive, thmT=all(s <= ref for s in sets),
                exact=sorted(sets[0]), ref=sorted(ref), naive=sorted(naive))


if __name__ == "__main__":
    rng = np.random.default_rng(515)
    tasks = []
    for family in ("full", "ry"):
        n = 0
        while n < (220 if family == "full" else 80):
            m = int(rng.integers(2, 6)); L = int(rng.integers(1, 4))
            if (2 * L + 1) ** m > 60_000:
                continue
            edges = [(a, b) for a in range(m) for b in range(a + 1, m) if rng.random() < 0.5]
            layers = []
            for _ in range(L):
                e = list(edges); rng.shuffle(e)
                layers.append([(str(rng.choice(list(GATES))), *((a, b) if rng.random() < .5 else (b, a))) for a, b in e])
            obs = [{0: "Z"}, {0: "X"}, {0: "Z", 1: "Z"}][n % 3] if m > 1 else {0: "Z"}
            tasks.append(dict(family=family, m=m, L=L, layers=layers, obs=obs, readout=bool(rng.random() < .5),
                              w0=bool(rng.random() < .5), seed=len(tasks)))
            n += 1
    with Pool(4) as pool:
        res = pool.map(run, tasks)
    for family in ("full", "ry"):
        rs = [r for r in res if r["family"] == family]
        now0 = [r for r in rs if not r["w0"]]
        print(f"[{family}] {len(rs)} circuits | Thm T (exact subset of refined path terms) {sum(r['thmT'] for r in rs)} | "
              f"T* refined (exact == path, end in {{I,Z}}^m if no W_0) {sum(r['ok'] for r in rs)} | seed-dependent "
              f"{sum(r['seed_dep'] for r in rs)} | without W_0: {len(now0)} circuits, document's naive criterion exact "
              f"{sum(r['ok_naive'] for r in now0)}")
        for r in [r for r in rs if not r["ok"]][:4]:
            print("   [mismatch]", {k: r[k] for k in ("m", "L", "layers", "obs", "readout", "w0", "exact", "ref")})
        bad_naive = [r for r in now0 if not r["ok_naive"]]
        if family == "full" and bad_naive:
            r = min(bad_naive, key=lambda r: (r["m"], r["L"], len(str(r["layers"]))))
            print("   [naive-criterion counterexample without W_0]",
                  {k: r[k] for k in ("m", "L", "layers", "obs", "readout", "exact", "naive")})
