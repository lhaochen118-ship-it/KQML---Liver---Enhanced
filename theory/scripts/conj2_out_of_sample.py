"""T-THEORY / Conj-2: out-of-sample test of the Pauli-path+parity criterion (conj2_pauli_path.py) and of the
algebraic cone of E030 on circuits NOT in the E030 grid: random graphs, random gate order, random CNOT orientation,
plus hand-picked cases (mixed-orientation CNOT star; even cycles; ladders).  Exact Fourier/ANOVA via E030.run_one.
Seeds: config rng 11, parameter rng 7 (3 parameter draws per circuit). Output: conj2_out_of_sample.json
Run: .venv/bin/python theory/scripts/conj2_out_of_sample.py
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from conj2_pauli_path import e030, empirical_terms, path_signatures, predicted_terms  # noqa: E402

OUT = Path(__file__).resolve().parent


def feats(terms):
    return set().union(*map(set, terms)) if terms else set()


def check(name, m, L, edges, kind, final_rot, n_seeds=3, rng_seed=7):
    pred = predicted_terms(m, path_signatures(m, L, edges, kind, final_rot))
    emp = empirical_terms(m, L, edges, kind, final_rot, n_seeds=n_seeds, seed=rng_seed)
    alg = e030.algebraic_cone_features(m, L, edges, kind, final_rot)
    return {"name": name, "m": m, "L": L, "edges": edges, "kind": kind, "final_rot": final_rot,
            "pred_eq_emp_all_seeds": all(e == pred for e in emp),
            "seed_dependent": any(e != emp[0] for e in emp),
            "pred_minus_emp": sorted(map(list, pred - emp[0])), "emp_minus_pred": sorted(map(list, emp[0] - pred)),
            "alg_cone": sorted(alg), "emp_features": sorted(feats(emp[0])), "pred_features": sorted(feats(pred)),
            "alg_cone_eq_emp_features": alg == feats(emp[0]),
            "n_pred_terms": len(pred), "n_terms_in_alg_cone": 2 ** len(alg) - 1,
            "missing_vs_alg_cone": sorted(map(list, {S for S in pred} ^ {S for S in pred if set(S) <= alg}) ) or
            sorted(map(list, {tuple(c) for c in _subsets(alg)} - pred))}


def _subsets(A):
    import itertools
    A = sorted(A)
    return [c for r in range(1, len(A) + 1) for c in itertools.combinations(A, r)]


def hand_picked():
    ring = lambda m: [(i, (i + 1) % m) for i in range(m)]
    ladder6 = [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)]   # 2x3 grid
    k23 = [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]               # complete bipartite K_{2,3}
    cases = [
        ("cnot_mixed_orient_L1", 3, 1, [(2, 1), (0, 1)], "cnot", True),
        ("cnot_mixed_orient_L2", 3, 2, [(2, 1), (0, 1)], "cnot", True),
        ("cnot_chain_alternating_L1", 4, 1, [(1, 0), (1, 2), (3, 2)], "cnot", True),
        ("cnot_chain_alternating_L2", 4, 2, [(1, 0), (1, 2), (3, 2)], "cnot", True),
        ("ring4_cz_L2", 4, 2, ring(4), "cz", True),
        ("ring4_cz_L3_noreadout", 4, 3, ring(4), "cz", False),
        ("ring6_cz_L2", 6, 2, ring(6), "cz", True),
        ("ring6_cz_L3_noreadout", 6, 3, ring(6), "cz", False),
        ("ladder6_cz_L1", 6, 1, ladder6, "cz", True),
        ("ladder6_cz_L2", 6, 2, ladder6, "cz", True),
        ("k23_cz_L2", 5, 2, k23, "cz", True),
        ("k23_cz_L3_noreadout", 5, 3, k23, "cz", False),
        ("ring5_cz_L2", 5, 2, ring(5), "cz", True),
        ("ring4_cnot_L2", 4, 2, ring(4), "cnot", True),
        ("ring6_cnot_L2", 6, 2, ring(6), "cnot", True),
    ]
    return cases


def random_cases(n, rng):
    cases = []
    while len(cases) < n:
        m = int(rng.integers(3, 7)); L = int(rng.integers(1, 4))
        if (2 * L + 1) ** m > 20000:
            continue
        p = rng.uniform(0.3, 0.7)
        edges = [(i, j) for i in range(m) for j in range(i + 1, m) if rng.random() < p]
        if not edges:
            continue
        rng.shuffle(edges)
        kind = "cz" if rng.random() < 0.5 else "cnot"
        if kind == "cnot":
            edges = [(b, a) if rng.random() < 0.5 else (a, b) for a, b in edges]
        final_rot = bool(rng.random() < 0.7) if kind == "cz" else True
        cases.append((f"rand{len(cases)}", m, L, [tuple(map(int, e)) for e in edges], kind, final_rot))
    return cases


if __name__ == "__main__":
    t0 = time.time()
    res = [check(*c) for c in hand_picked()]
    for r in res:
        print(f"{r['name']:28s} pred==exact:{r['pred_eq_emp_all_seeds']}  algcone==features:{r['alg_cone_eq_emp_features']}  "
              f"algcone={r['alg_cone']} features={r['emp_features']} n_terms={r['n_pred_terms']}/{r['n_terms_in_alg_cone']} "
              f"zero-in-cone={r['missing_vs_alg_cone'][:6]}")
    rnd = [check(*c) for c in random_cases(int(sys.argv[1]) if len(sys.argv) > 1 else 150, np.random.default_rng(11))]
    print(f"random circuits: {len(rnd)}; path+parity prediction exact (all 3 seeds): {sum(r['pred_eq_emp_all_seeds'] for r in rnd)}; "
          f"seed-dependent supports: {sum(r['seed_dependent'] for r in rnd)}; algebraic-cone feature set exact: "
          f"{sum(r['alg_cone_eq_emp_features'] for r in rnd)}; circuits with structural zero terms inside cone: "
          f"{sum(r['n_pred_terms'] < r['n_terms_in_alg_cone'] for r in rnd)}")
    for r in rnd:
        if not r["pred_eq_emp_all_seeds"] or not r["alg_cone_eq_emp_features"]:
            print("  ", {k: r[k] for k in ("name", "m", "L", "edges", "kind", "final_rot", "pred_minus_emp", "emp_minus_pred", "alg_cone", "emp_features")})
    (OUT / "conj2_out_of_sample.json").write_text(json.dumps({"hand_picked": res, "random": rnd}, indent=1))
    print(f"{time.time() - t0:.0f}s")
