"""T-THEORY / Conj-2 (multi-layer): coarse Pauli-path (symplectic) reachability + parity criterion, compared with
the exact ANOVA supports of E030 (read-only import of experiments/E030_anova_lightcone/run.py).

Circuit (E030 convention): W_0 ; for l=1..L: [RX(x_q) all q] [Rot all q] [entangler on edges, listed order] ;
optional readout Rot ; observable Z_0.  Heisenberg picture backwards from Z_0.

Coarse path state (per qubit): symplectic bits (x, z) of the Pauli on that qubit (I=00, X=10, Z=01, Y=11),
plus, per qubit, parity p_q and activity a_q of n_q = #{layers l : the path carries Y or Z on qubit q at encoding l}.
Transition rules (superset of every Pauli path with nonzero weight):
  readout Rot (generic):   non-I -> any non-I ; I -> I
  CZ(a,b):                 z_a ^= x_b , z_b ^= x_a          (exact Clifford map; commuting)
  CNOT(c,t):               x_t ^= x_c , z_c ^= z_t          (exact; gates processed in reverse time order)
  Rot then RX(x_q) (backwards: Rot_l is applied first in Heisenberg order *after* E_l, then RX):
                           non-I -> X (n_q unchanged) | Y or Z (n_q += 1) ;  I -> I
Parity lemma (proved in CONJ2_MULTILAYER.md): a path with n_q odd contributes only odd frequencies in x_q.
=> necessary condition for ANOVA term S != 0:  exists reachable (p, a) with a_q = 1 for q in S and p_q = 0 for q not in S.
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "E030_anova_lightcone"))
import run as e030  # noqa: E402  (read-only use of graphs/run_one/algebraic_cone_features)

NONI = [(1, 0), (0, 1), (1, 1)]  # X, Z, Y


def path_signatures(m, L, edges, kind, final_rot=True):
    """Return the set of reachable (parity_mask, active_mask) at the end of the backward sweep."""
    start = [(0, 0)] * m
    start[0] = (0, 1)  # Z_0
    states = {(tuple(start), 0, 0)}
    if final_rot:
        states = {(tuple([P] + [(0, 0)] * (m - 1)), 0, 0) for P in NONI}
    for _layer in range(L):
        # entangler layer (backwards)
        new = set()
        for paulis, par, act in states:
            xs = [p[0] for p in paulis]; zs = [p[1] for p in paulis]
            if kind == "cz":
                x0 = xs[:]
                for a, b in edges:
                    zs[a] ^= x0[b]; zs[b] ^= x0[a]
            else:
                for c, t in reversed(edges):
                    xs[t] ^= xs[c]; zs[c] ^= zs[t]
            new.add((tuple(zip(xs, zs)), par, act))
        states = new
        # generic Rot + encoding RX on every qubit
        new = set()
        for paulis, par, act in states:
            options = []
            for q, P in enumerate(paulis):
                if P == (0, 0):
                    options.append([((0, 0), 0)])
                else:
                    options.append([((1, 0), 0), ((1, 1), 1), ((0, 1), 1)])
            for choice in itertools.product(*options):
                p2, a2 = par, act
                for q, (_, cnt) in enumerate(choice):
                    if cnt:
                        p2 ^= 1 << q; a2 |= 1 << q
                new.add((tuple(c[0] for c in choice), p2, a2))
        states = new
    return {(par, act) for _, par, act in states}


def predicted_terms(m, sigs):
    pred = set()
    for r in range(1, m + 1):
        for S in itertools.combinations(range(m), r):
            Smask = sum(1 << q for q in S)
            if any((act & Smask) == Smask and (par & ~Smask) == 0 for par, act in sigs):
                pred.add(S)
    return pred


def compare_e030():
    rows = json.loads((ROOT / "experiments" / "E030_anova_lightcone" / "results.json").read_text())
    cache, agree, disagree, alg_agree = {}, 0, [], 0
    for r in rows:
        kind = r["entangler"] if r["entangler"] != "-" else "cnot"
        edges = e030.graphs(r["m"])[r["graph"]]
        key = (r["m"], r["L"], r["graph"], kind, r["final_rot"])
        if key not in cache:
            sig = path_signatures(r["m"], r["L"], [tuple(e) for e in edges], kind, r["final_rot"])
            cache[key] = predicted_terms(r["m"], sig)
        pred = cache[key]
        emp = {tuple(int(q) for q in k.split(",")) for k, v in r["rel_var"].items() if v > e030.TOL}
        if emp == pred:
            agree += 1
        else:
            disagree.append((key, sorted(pred - emp), sorted(emp - pred)))
        cone = e030.algebraic_cone_features(r["m"], r["L"], edges, kind, r["final_rot"])
        alg_agree += emp == {S for S in map(tuple, (s for s in (tuple(int(q) for q in k.split(",")) for k in r["rel_var"]))) if set(S) <= cone}
    return len(rows), agree, alg_agree, disagree


def empirical_terms(m, L, edges, kind, final_rot, n_seeds=5, seed=7):
    rng = np.random.default_rng(seed)
    sets = []
    for _ in range(n_seeds):
        var, total = e030.run_one(m, L, edges, kind, rng, final_rot)
        sets.append({S for S, v in var.items() if v / total > e030.TOL})
    return sets


if __name__ == "__main__":
    n, agree, alg_agree, dis = compare_e030()
    print(f"E030 circuits: {n}; Pauli-path+parity prediction == exact nonzero term set: {agree}; "
          f"algebraic cone (all S within cone) == exact: {alg_agree}")
    for d in dis[:20]:
        print("  mismatch", d)
