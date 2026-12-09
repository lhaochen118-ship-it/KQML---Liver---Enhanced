"""E040 — T-INT I2 pilot (exploratory, synthetic only; RQ*-mq, D-020/D-021/D-022).

Question: with feature-separable encoding (x_q only on qubit q), does placing CZ entanglers on the TRUE interaction
graph (oracle) help vs an equal-size mismatched graph, no entanglers (additive), or all-to-all — and is any gain
specific to the circuit, i.e. absent from a classical GA2M (EBM) restricted to the same pair set?

Unit = (family, n, seed). Models (all trained on the same 80/20 train/val split of the first n rows):
  pqc_none, pqc_matched, pqc_mismatched, pqc_all2all  (qmodel.ReuploadPQC, L=2, Adam, early stop on val loss)
  lr, ebm_add (interactions=0), ebm_auto (default FAST pairs), ebm_matched (true pairs), ebm_mismatched (same random pairs)
Metrics: test AUROC (5000 fresh samples, data_seed 100000+seed); interaction recovery on the logit scale with
fanova_mc (n_mc=500) -> edge_recovery vs gt.edges_superset (recall@|E|, AUROC, AP); n_params; fit seconds.
Usage: python run.py <family> <n> <seed> [n_workers]     -> runs/<family>_n<n>_s<seed>.jsonl (resumable per model)
"""
from __future__ import annotations

import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT)]
OUT = Path(os.environ.get("KQML_RUNS_DIR", HERE / "runs"))
PQC_MODELS = ["pqc_none", "pqc_matched", "pqc_mismatched", "pqc_all2all"]
CLS_MODELS = ["lr", "ebm_add", "ebm_auto", "ebm_matched", "ebm_mismatched"]


def mismatched_edges(true_edges, d, seed):
    rng = np.random.default_rng(10_000 + seed)
    true = {tuple(sorted(e)) for e in true_edges}
    cand = [(i, j) for i in range(d) for j in range(i + 1, d) if (i, j) not in true]
    k = min(len(true), len(cand))
    return [cand[i] for i in sorted(rng.choice(len(cand), size=k, replace=False))]


def setup(family, n, seed):
    from benchmarks.synthetic.families import make_task
    task = make_task(family, seed=seed, n=n)
    test = task.sample(5000, data_seed=100_000 + seed)
    X, y = np.nan_to_num(task.X), task.y.astype(int)
    rng = np.random.default_rng(seed)
    idx = rng.permutation(len(y))
    n_va = max(int(0.2 * len(y)), 10)
    va, tr = idx[:n_va], idx[n_va:]
    d = X.shape[1]
    true_edges = [tuple(sorted(e)) for e in task.gt.edges_superset]
    return dict(task=task, test=test, X=X, y=y, tr=tr, va=va, d=d, true_edges=true_edges,
                mis_edges=mismatched_edges(true_edges, d, seed))


def fit_one(args):
    family, n, seed, name = args
    import torch
    torch.set_num_threads(1)
    from sklearn.metrics import roc_auc_score
    from benchmarks.synthetic import metrics as M
    S = setup(family, n, seed)
    X, y, tr, va, d = S["X"], S["y"], S["tr"], S["va"], S["d"]
    Xte, yte = np.nan_to_num(S["test"].X), S["test"].y.astype(int)
    t0 = time.time()
    extra = {}
    if name.startswith("pqc"):
        from qmodel import fit_pqc, n_params
        edges = {"pqc_none": [], "pqc_matched": S["true_edges"], "pqc_mismatched": S["mis_edges"],
                 "pqc_all2all": [(i, j) for i in range(d) for j in range(i + 1, d)]}[name]
        model, extra = fit_pqc(X[tr], y[tr], X[va], y[va], edges, n_layers=2, epochs=300, lr=0.05, seed=seed)
        def logit(Z, chunk=4096):  # no autograd + chunks: a (chunk, 2^d) complex64 state is ~33 MB at d=10
            Z = np.nan_to_num(np.asarray(Z, dtype=np.float32))
            with torch.no_grad():
                return np.concatenate([model(torch.from_numpy(Z[i:i + chunk])).numpy() for i in range(0, len(Z), chunk)]).astype(float)
        extra.update(n_params=n_params(model), edges=edges)
    else:
        tr_all = np.concatenate([tr, va])  # classical models do their own internal validation
        if name == "lr":
            from sklearn.linear_model import LogisticRegressionCV
            model = LogisticRegressionCV(Cs=10, cv=5, max_iter=2000).fit(X[tr_all], y[tr_all])
            extra["n_params"] = d + 1
        else:
            from interpret.glassbox import ExplainableBoostingClassifier
            inter = {"ebm_add": 0, "ebm_auto": 0.9, "ebm_matched": S["true_edges"], "ebm_mismatched": S["mis_edges"]}[name]
            if isinstance(inter, list) and not inter:
                inter = 0
            model = ExplainableBoostingClassifier(interactions=inter, random_state=seed, n_jobs=1).fit(X[tr_all], y[tr_all])
            extra["interactions"] = [list(map(int, t)) for t in getattr(model, "term_features_", []) if len(t) == 2]
        logit = M.as_logit(lambda Z: model.predict_proba(np.nan_to_num(Z)))
    fit_s = time.time() - t0
    auroc = float(roc_auc_score(yte, logit(Xte)))
    rec = {}
    if S["true_edges"]:
        fa = M.fanova_mc(logit, S["task"].X_full, n_mc=500, seed=seed)
        r = M.edge_recovery(fa.tii_pair, S["true_edges"], d, S["task"].gt.pair_strength("superset"))
        rec = {k: (float(v) if isinstance(v, (int, float, np.floating)) else None) for k, v in r.items()
               if k in ("recall", "f1", "auroc", "ap", "spearman_all")}
    return {"family": family, "n": n, "seed": seed, "model": name, "test_auroc": auroc, "recovery": rec,
            "fit_seconds": fit_s, "d": d, "true_edges": S["true_edges"], "mis_edges": S["mis_edges"],
            **{k: v for k, v in extra.items() if k != "edges"}}


def main(family, n, seed, workers):
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"{family}_n{n}_s{seed}.jsonl"
    done = {json.loads(l)["model"] for l in out.read_text().splitlines()} if out.exists() else set()
    todo = [m for m in PQC_MODELS + CLS_MODELS if m not in done]
    with ProcessPoolExecutor(max_workers=workers) as ex, open(out, "a") as f:
        for row in ex.map(fit_one, [(family, n, seed, m) for m in todo]):
            f.write(json.dumps(row, default=float) + "\n"); f.flush()
            print(row["model"], round(row["test_auroc"], 3), row["recovery"].get("ap"), round(row["fit_seconds"], 1), flush=True)


if __name__ == "__main__":
    fam, n, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    main(fam, n, seed, int(sys.argv[4]) if len(sys.argv) > 4 else 4)
