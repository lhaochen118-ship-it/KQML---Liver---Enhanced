"""E044 — cost probe (no selection, no results): process-CPU seconds of one inner fit per config + one refit, on
outer fold 0 / sub 0 / inner split 0, per (dataset, n, arm). Estimated CPU per (fold, sub) = 5 * sum_c inner_c + refit.
Usage: python cost_probe.py DS-01,DS-08 > smoke/cost_<tag>.jsonl   (outputs only timings, never test metrics)
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run as R  # noqa: E402

for ds in sys.argv[1].split(","):
    X, y, meta = R.get_data(ds)
    _, _, tr, te = R.outer_folds(y)[0]
    for n in R.N_VALUES:
        idx = R.training_set(ds, y, tr, 0, n, 0)
        a, b = R.inner_splits(y, idx, 0)[0]
        for arm in ("pqc", "fourier_full", "fourier_map", "kan_only"):
            inner, eps = [], []
            for ci, cfg in enumerate(R.arm_configs(arm)):
                r = R.fit_task(dict(key=(0, 0, ci, 0), ds=ds, arm=arm, cfg=cfg, seed=0, tr=a, va=b, te=None, epochs=None))
                inner.append(r["cpu_seconds"])
                eps.append(r["best_epoch"])
            ep = max(1, int(np.median(eps)))
            r = R.fit_task(dict(key=(0, 0, "refit"), ds=ds, arm=arm, cfg=R.arm_configs(arm)[0], seed=0, tr=idx, va=None,
                                te=None, epochs=ep))
            per_foldsub = 5 * sum(inner) + r["cpu_seconds"]
            print(json.dumps({"dataset": ds, "n": n, "arm": arm, "n_train": len(idx), "K": len(inner),
                              "inner_cpu_s": inner, "refit_cpu_s": r["cpu_seconds"], "refit_epochs": ep,
                              "cpu_s_per_foldsub": per_foldsub}), flush=True)
