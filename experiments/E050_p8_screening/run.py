"""E050 — P8 round 1 screening (beta, D-034). Spec + pre-declared screening rule: methods/P8_METHOD_PORTFOLIO.md.

Real data (exploratory DS-01 ILPD drop18; development DS-08, DS-17, DS-18, DS-19), n = full training pool:
  outer = E044's RepeatedStratifiedKFold(5, 5, 2026) (identical folds, so E044 kan_only/pqc rows pair with these);
  DS-18 pool = E044/A2 stratified 2000 subsample; inner = StratifiedKFold(5, 2026 + outer_fold_id) on outer-train only.
  Preprocessing (models.Design) fit on inner-train when tuning and on outer-train when refitting. 20 configurations per
  model (models.CONFIGS); selection by mean inner-val AUROC; threshold = Youden on pooled inner OOF of the chosen
  config; refit on outer-train (AFLR: median best epoch); evaluate once on outer-test.
  Usage: python run.py real <DS> <model> <rep> [cpu]   -> runs/real_<DS>_<model>_r<rep>.jsonl (one row per fold)
Synthetic (exploratory, seeds 0-9; E040 setup(): train/val split of n, test 5000 fresh rows):
  configs chosen on val AUROC (AFLR early-stops on val), model trained on train only; + interaction recovery AP of the
  model's pair ranking vs gt.edges_superset (LCAM: FAST ranking; AFLR: pair-block norms).
  Usage: python run.py syn <family> <n> <seed> <model> -> runs/syn_<family>_n<n>_s<seed>_<model>.jsonl
"""
from __future__ import annotations

import importlib.util
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT)]
OUT = HERE / "runs"
VERSION = "E050-v1"
REAL = {"DS-01": "exploratory", "DS-08": "development", "DS-17": "development", "DS-18": "development",
        "DS-19": "development"}


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


E044 = _load("e044_run", ROOT / "experiments" / "E044_rq1q_closure" / "run.py")
import models as M  # noqa: E402


def _auroc(y, p):
    from sklearn.metrics import roc_auc_score
    return float(roc_auc_score(y, p))


def _fit_eval(args):
    """One inner (config, fold) fit -> (cfg_idx, fold_idx, val_pred, best_epoch)."""
    name, ci, fi, cfg, Atr, ytr, Ava, yva, groups, seed, rank = args
    import torch
    torch.set_num_threads(1)
    m = M.make(name, groups, seed, rank).fit(Atr, ytr, cfg, A_va=Ava, y_va=yva)
    return ci, fi, m.predict_proba(Ava), m.info.get("best_epoch")


# --------------------------------------------------------------------------- real data
def run_real(ds: str, name: str, rep: int, cpu: int = 1):
    assert ds in REAL, f"{ds} not allowed in P8 screening (confirmatory/reserve locked)"
    X, y, meta = E044.get_data(ds)
    OUT.mkdir(exist_ok=True)
    out = OUT / f"real_{ds}_{name}_r{rep}.jsonl"
    done = {json.loads(l)["fold"] for l in out.read_text().splitlines()} if out.exists() else set()
    cfgs = M.CONFIGS[name]
    folds = [f for f in E044.outer_folds(y) if f[0] == rep and f[1] not in done]
    pool = ProcessPoolExecutor(cpu) if cpu > 1 else None
    for r, fold, tr_all, te in folds:
        t0, c0 = time.time(), time.process_time()
        ofid = 5 * r + fold
        seed = 1000 * rep + 10 * fold
        tr = E044.training_set(ds, y, tr_all, ofid, "full", 0)
        inner = E044.inner_splits(y, tr, ofid)
        jobs, ival = [], []
        for fi, (itr, iva) in enumerate(inner):
            D = M.Design().fit(X.iloc[itr], meta)
            Atr, Ava = D.transform(X.iloc[itr]), D.transform(X.iloc[iva])
            gr = [D.groups[j] for j in range(Atr.shape[1])]
            rank = M.fast_pairs(Atr, y[itr], gr) if name == "lcam" else None
            ival.append(iva)
            jobs += [(name, ci, fi, c, Atr, y[itr], Ava, y[iva], gr, seed, rank) for ci, c in enumerate(cfgs)]
        res = list(pool.map(_fit_eval, jobs)) if pool else [_fit_eval(j) for j in jobs]
        P = {(ci, fi): (p, be) for ci, fi, p, be in res}
        scores = [float(np.mean([_auroc(y[ival[fi]], P[(ci, fi)][0]) for fi in range(len(inner))]))
                  for ci in range(len(cfgs))]
        best = int(np.argmax(scores))
        oof_y = np.concatenate([y[ival[fi]] for fi in range(len(inner))])
        oof_p = np.concatenate([P[(best, fi)][0] for fi in range(len(inner))])
        thr = E044.youden_thr(oof_y, oof_p)
        epochs = None
        if name in M.ITERATIVE:
            epochs = int(np.median([P[(best, fi)][1] for fi in range(len(inner))]))
        D = M.Design().fit(X.iloc[tr], meta)
        Atr, Ate = D.transform(X.iloc[tr]), D.transform(X.iloc[te])
        gr = [D.groups[j] for j in range(Atr.shape[1])]
        m = M.make(name, gr, seed).fit(Atr, y[tr], cfgs[best], epochs=epochs)
        row = dict(dataset=ds, zone=REAL[ds], model=name, rep=rep, fold=fold, outer_fold_id=ofid, seed=seed,
                   n_train=int(len(tr)), n_test=int(len(te)), n_features=int(Atr.shape[1]),
                   chosen=best, chosen_cfg=cfgs[best], inner_auroc=scores, refit_epochs=epochs,
                   **E044._metrics(y[te], m.predict_proba(Ate), thr), info=m.info,
                   names=D.names, wall_seconds=time.time() - t0, cpu_seconds_main=time.process_time() - c0,
                   version=VERSION)
        with open(out, "a") as f:
            f.write(json.dumps(row) + "\n")
        print(ds, name, rep, fold, f"auroc={row['auroc']:.3f}", f"cfg={best}", f"{row['wall_seconds']:.0f}s", flush=True)
    if pool:
        pool.shutdown()


# --------------------------------------------------------------------------- synthetic
def run_syn(family: str, n: int, seed: int, name: str):
    from sklearn.metrics import average_precision_score
    e040 = _load("e040_run", ROOT / "experiments" / "E040_tint_topology" / "run.py")
    OUT.mkdir(exist_ok=True)
    out = OUT / f"syn_{family}_n{n}_s{seed}_{name}.jsonl"
    if out.exists() and out.read_text().strip():
        return
    t0 = time.time()
    S = e040.setup(family, n, seed)
    X, y, tr, va, d = S["X"], S["y"], S["tr"], S["va"], S["d"]
    Xte, yte = np.nan_to_num(S["test"].X), S["test"].y.astype(int)
    groups = list(range(d))
    rank = M.fast_pairs(X[tr], y[tr], groups) if name == "lcam" else None
    best = None
    for ci, c in enumerate(M.CONFIGS[name]):
        m = M.make(name, groups, seed, rank).fit(X[tr], y[tr], c, A_va=X[va], y_va=y[va])
        s = _auroc(y[va], m.predict_proba(X[va]))
        if best is None or s > best[0]:
            best = (s, ci, m)
    s, ci, m = best
    pte = m.predict_proba(Xte)
    true = {tuple(sorted(e)) for e in S["true_edges"]}
    ap = None
    if true:
        if name == "lcam":
            ranked = rank
        elif name == "aflr":
            ranked = [(i, j) for i, j, _ in sorted(m.pair_scores, key=lambda t: -t[2])]
        else:
            ranked = None
        if ranked:
            ap = float(average_precision_score([tuple(sorted(p)) in true for p in ranked], -np.arange(len(ranked))))
    row = dict(family=family, n=n, seed=seed, model=name, chosen=ci, chosen_cfg=M.CONFIGS[name][ci],
               val_auroc=float(s), test_auroc=_auroc(yte, pte), recovery_ap=ap, info=m.info,
               wall_seconds=time.time() - t0, version=VERSION)
    out.write_text(json.dumps(row) + "\n")
    print(family, n, seed, name, round(row["test_auroc"], 3), ap, flush=True)


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "real":
        run_real(sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]) if len(sys.argv) > 5 else 1)
    elif mode == "syn":
        run_syn(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    else:
        raise SystemExit(__doc__)
