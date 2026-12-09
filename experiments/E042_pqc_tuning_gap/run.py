"""E042 — robustness of F-011: is the ebm_matched > pqc_matched gap closable by tuning the PQC? (exploratory, synthetic)

Same task construction, split and test set as E040 (setup() imported from E040), on FRESH exploratory seeds 5-9.
pqc_matched_tuned: grid n_layers in {1,2,3,4} x lr in {0.01, 0.05}; each fit with early stopping on the val split;
the config with the best val AUROC is reported (selection on val only; test 5000 rows used once per config for the
descriptive all-config table, never for selection). Controls: pqc_matched_L2 (= E040 default config, from the grid),
ebm_matched (E040 settings), ebm_auto.
Usage: python run.py <family> <n> <seed> [n_workers]  -> runs/<family>_n<n>_s<seed>.jsonl (one row per fit)
"""
from __future__ import annotations

import itertools
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E040 = ROOT / "experiments" / "E040_tint_topology"
sys.path[:0] = [str(E040), str(ROOT)]
OUT = HERE / "runs"
GRID = [dict(n_layers=L, lr=lr) for L, lr in itertools.product([1, 2, 3, 4], [0.01, 0.05])]


def fit_one(args):
    family, n, seed, name, cfg = args
    import importlib.util
    import torch
    torch.set_num_threads(1)
    from sklearn.metrics import roc_auc_score
    spec = importlib.util.spec_from_file_location("e040run", E040 / "run.py")
    e040 = importlib.util.module_from_spec(spec); spec.loader.exec_module(e040)
    S = e040.setup(family, n, seed)
    X, y, tr, va = S["X"], S["y"], S["tr"], S["va"]
    Xte, yte = np.nan_to_num(S["test"].X), S["test"].y.astype(int)
    t0 = time.time()
    if name == "pqc":
        from qmodel import fit_pqc, n_params
        model, extra = fit_pqc(X[tr], y[tr], X[va], y[va], S["true_edges"], epochs=400, seed=seed, **cfg)
        with torch.no_grad():
            f = lambda Z: np.concatenate([model(torch.from_numpy(np.asarray(Z[i:i + 4096], dtype=np.float32))).numpy()
                                          for i in range(0, len(Z), 4096)])
            val_auc = float(roc_auc_score(y[va], f(X[va])))
            test_auc = float(roc_auc_score(yte, f(Xte)))
        extra.update(n_params=n_params(model))
    else:
        from interpret.glassbox import ExplainableBoostingClassifier
        inter = S["true_edges"] if name == "ebm_matched" else 0.9
        model = ExplainableBoostingClassifier(interactions=inter, random_state=seed, n_jobs=1)
        model.fit(X[np.concatenate([tr, va])], y[np.concatenate([tr, va])])
        val_auc, test_auc, extra = None, float(roc_auc_score(yte, model.predict_proba(Xte)[:, 1])), {}
    return {"family": family, "n": n, "seed": seed, "model": name, "cfg": cfg, "val_auroc": val_auc,
            "test_auroc": test_auc, "fit_seconds": time.time() - t0, **extra}


def main(family, n, seed, workers):
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"{family}_n{n}_s{seed}.jsonl"
    key = lambda m, c: m + json.dumps(c, sort_keys=True)
    done = {key(r["model"], r["cfg"]) for r in map(json.loads, out.read_text().splitlines())} if out.exists() else set()
    todo = [("pqc", c) for c in GRID] + [("ebm_matched", {}), ("ebm_auto", {})]
    todo = [(family, n, seed, m, c) for m, c in todo if key(m, c) not in done]
    with ProcessPoolExecutor(max_workers=workers) as ex, open(out, "a") as f:
        for row in ex.map(fit_one, todo):
            f.write(json.dumps(row, default=float) + "\n"); f.flush()
            print(row["model"], row["cfg"], row["val_auroc"], round(row["test_auroc"], 3), flush=True)


if __name__ == "__main__":
    fam, n, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    main(fam, n, seed, int(sys.argv[4]) if len(sys.argv) > 4 else 4)
