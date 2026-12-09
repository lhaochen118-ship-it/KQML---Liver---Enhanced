"""E043 — classical Fourier twin with the matched interaction structure (baseline B5-lite; exploratory, synthetic).

Question: is pqc_matched's performance (E040, incl. the parity3 small-n advantage over HGB/MLP in E041) reproduced by a
classical logistic model on trigonometric features restricted to the SAME structure?
Model fourier_matched: features = for every feature j: {cos k u_j, sin k u_j}_{k<=K}; for every true (hyper)edge e
(gt.hyperedges, else gt.edges_superset): tensor products of {1, cos k u, sin k u}_{k<=K} over e minus lower-order parts
already included; u = (pi/2) x (the PQC's initial encoding scale). L2-logistic; K in {1,2} and C in a log grid chosen
on E040's val split; refit on TRAIN ONLY (same data budget as the PQC, which uses val only for early stopping).
fourier_mismatched: same with E040's mismatched edges. fourier_additive: mains only.
Origin: P5 scratch check (ideas/scratch/parity3_fourier_twin.py) on parity3; formalised here for all families.
Usage: python run.py   (all families, n in {200,1000}, seeds 0-9)  -> results.jsonl
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT / "experiments" / "E040_tint_topology"), str(ROOT)]
from run import setup  # noqa: E402 (E040)
from sklearn.linear_model import LogisticRegression  # noqa: E402
from sklearn.metrics import roc_auc_score  # noqa: E402

FAMILIES = ["chain", "star", "pairwise_sparse_low", "pairwise_sparse_high", "xor_pairwise", "parity3", "additive_smooth"]
CS = [0.01, 0.03, 0.1, 0.3, 1, 3, 10, 30]


def basis(u, K):  # non-constant 1-D trig basis
    return [f(k * u) for k in range(1, K + 1) for f in (np.cos, np.sin)]


def feats(X, groups, K):
    d = X.shape[1]
    U = (np.pi / 2) * X
    B = [basis(U[:, j], K) for j in range(d)]
    cols = [b for j in range(d) for b in B[j]]
    for g in groups:  # pure interaction parts: products of non-constant bases over all members of g
        for combo in itertools.product(*[B[j] for j in g]):
            cols.append(np.prod(np.stack(combo, 0), 0))
    return np.stack(cols, 1)


def fit(S, groups):
    X, y, tr, va = S["X"], S["y"], S["tr"], S["va"]
    Xte, yte = np.nan_to_num(S["test"].X), S["test"].y.astype(int)
    best = None
    for K in (1, 2):
        Ftr, Fva = feats(X[tr], groups, K), feats(X[va], groups, K)
        mu, sd = Ftr.mean(0), Ftr.std(0) + 1e-9
        for C in CS:
            m = LogisticRegression(C=C, max_iter=5000).fit((Ftr - mu) / sd, y[tr])
            s = roc_auc_score(y[va], m.predict_proba((Fva - mu) / sd)[:, 1])
            if best is None or s > best[0]:
                best = (s, K, C, m, mu, sd)
    s, K, C, m, mu, sd = best
    te = roc_auc_score(yte, m.predict_proba((feats(Xte, groups, K) - mu) / sd)[:, 1])
    return dict(K=K, C=C, val_auroc=float(s), test_auroc=float(te), n_feat=int(len(mu)))


def main():
    out = HERE / "results.jsonl"
    done = {(r["family"], r["n"], r["seed"], r["model"]) for r in map(json.loads, out.read_text().splitlines())} \
        if out.exists() else set()
    with open(out, "a") as f:
        for fam, n, seed in itertools.product(FAMILIES, (200, 1000), range(10)):
            S = None
            for name in ("fourier_matched", "fourier_mismatched", "fourier_additive"):
                if (fam, n, seed, name) in done:
                    continue
                S = S or setup(fam, n, seed)
                hyper = [tuple(int(i) for i in h) for h in S["task"].gt.hyperedges]
                matched = hyper + [tuple(e) for e in S["true_edges"]]  # triple + its sub-pairs (full tensor)
                groups = {"fourier_matched": matched, "fourier_mismatched": S["mis_edges"], "fourier_additive": []}[name]
                row = dict(family=fam, n=n, seed=seed, model=name, groups=[list(map(int, g)) for g in groups],
                           **fit(S, groups))
                f.write(json.dumps(row) + "\n"); f.flush()
                print(fam, n, seed, name, round(row["test_auroc"], 3), flush=True)


if __name__ == "__main__":
    main()
