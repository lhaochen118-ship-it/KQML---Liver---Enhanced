"""E041 — classical higher-order controls for E040 (exploratory, synthetic only).

Why: in E040, pqc_matched beat ebm_matched by ~+0.4 AUROC on parity3, but EBM (GA2M) cannot represent a 3-way term
by construction, so that contrast confounds "circuit" with "interaction order". E041 adds classical models with
order >= 3 capacity on the SAME tasks/splits/test sets as E040 (setup() imported from E040):
  hgb          HistGradientBoosting, max_depth in {2,3,4,6} and lr in {0.05,0.1} chosen on E040's val split
  hgb_matched  same, restricted to the features touched by the true (hyper)edges (oracle analogue of pqc_matched)
  mlp          MLPClassifier (64,64), alpha in {1e-4,1e-2} chosen on val, early stopping
Selection uses only the E040 train/val split; test set (5000 fresh rows) is used once for reporting.
Usage: python run.py <family> <n> <seed>   -> runs/<family>_n<n>_s<seed>.jsonl
"""
from __future__ import annotations

import itertools
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT / "experiments" / "E040_tint_topology"), str(ROOT)]
from run import setup  # noqa: E402  (E040)

OUT = HERE / "runs"


def select(make, grid, Xtr, ytr, Xva, yva):
    from sklearn.metrics import roc_auc_score
    best = None
    for p in grid:
        m = make(**p).fit(Xtr, ytr)
        s = roc_auc_score(yva, m.predict_proba(Xva)[:, 1])
        if best is None or s > best[0]:
            best = (s, p)
    return best


def main(family, n, seed):
    from sklearn.ensemble import HistGradientBoostingClassifier
    from sklearn.neural_network import MLPClassifier
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.metrics import roc_auc_score
    from benchmarks.synthetic import metrics as M
    S = setup(family, n, seed)
    X, y, tr, va, d = S["X"], S["y"], S["tr"], S["va"], S["d"]
    Xte, yte = np.nan_to_num(S["test"].X), S["test"].y.astype(int)
    feats = sorted({int(i) for e in S["true_edges"] for i in e}) or list(range(d))
    hgb = lambda **p: HistGradientBoostingClassifier(max_iter=300, early_stopping=True, validation_fraction=0.2,
                                                     random_state=seed, **p)
    mlp = lambda **p: make_pipeline(StandardScaler(), MLPClassifier((64, 64), max_iter=1000, early_stopping=True,
                                                                    random_state=seed, **p))
    hgb_grid = [dict(max_depth=a, learning_rate=b) for a, b in itertools.product([2, 3, 4, 6], [0.05, 0.1])]
    specs = {"hgb": (hgb, hgb_grid, list(range(d))), "hgb_matched": (hgb, hgb_grid, feats),
             "mlp": (mlp, [dict(alpha=a) for a in (1e-4, 1e-2)], list(range(d)))}
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"{family}_n{n}_s{seed}.jsonl"
    done = {json.loads(l)["model"] for l in out.read_text().splitlines()} if out.exists() else set()
    with open(out, "a") as f:
        for name, (make, grid, cols) in specs.items():
            if name in done:
                continue
            t0 = time.time()
            val_auc, p = select(make, grid, X[tr][:, cols], y[tr], X[va][:, cols], y[va])
            model = make(**p).fit(X[tr][:, cols], y[tr])  # refit on train only: same data budget as PQC
            def proba(Z, model=model, cols=cols):
                return model.predict_proba(np.nan_to_num(Z)[:, cols])
            logit = M.as_logit(proba)
            auroc = float(roc_auc_score(yte, logit(Xte)))
            rec = {}
            if S["true_edges"]:
                fa = M.fanova_mc(logit, S["task"].X_full, n_mc=500, seed=seed)
                r = M.edge_recovery(fa.tii_pair, S["true_edges"], d, S["task"].gt.pair_strength("superset"))
                rec = {k: (float(v) if isinstance(v, (int, float, np.floating)) else None) for k, v in r.items()
                       if k in ("recall", "f1", "auroc", "ap", "spearman_all")}
            row = {"family": family, "n": n, "seed": seed, "model": name, "test_auroc": auroc, "val_auroc": val_auc,
                   "params": p, "features": cols, "recovery": rec, "fit_seconds": time.time() - t0}
            f.write(json.dumps(row, default=float) + "\n"); f.flush()
            print(family, n, seed, name, round(auroc, 3), flush=True)


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
