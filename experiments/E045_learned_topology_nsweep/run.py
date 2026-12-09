"""E045 — X-4 (first half): non-oracle topology learned on the training data, n-sweep (exploratory, synthetic).

Pre-declared (ideas/PRIORITY_AND_DEPENDENCIES.md X-4; H-P12..H-P14; PREREGISTRATION A3): the interaction graph is
estimated ONLY from the training split: FAST pair ranking (interpret.utils.measure_interactions) on train, then the
number of edges k in {0,1,2,3,5,8} is chosen by the val AUROC of the Fourier twin built on the top-k pairs (+ the
triples formed by triangles of the chosen graph). The SAME learned graph is then given to every "learned" model.
Models (unit = family, n, seed; split/test as E040 setup()):
  pqc_learned, pqc_oracle      ReuploadPQC (E040 qmodel) on learned / true edges; configs L in {1,2,3}, lr 0.05 (3 cfgs,
                               equal budget), early stop on val, config chosen by val AUROC
  twin_learned, twin_oracle    Fourier twin (E043 fit(): K in {1,2} x 8 C values chosen on val; refit on train only)
  ebm_learned, ebm_oracle, ebm_auto, hgb (8-config grid on val, refit train), lr (LogisticRegressionCV on train)
Metrics: test AUROC (5000 fresh rows); graph recovery of the learner (AP of FAST ranking vs true pairs; chosen k;
precision/recall of the chosen edge set). n in {100, 400, 1600}, seeds 0-9 (exploratory).
Usage: python run.py <family> <n> <seed> [n_workers] -> runs/<family>_n<n>_s<seed>.jsonl (resumable per model)
"""
from __future__ import annotations

import importlib.util
import itertools
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E040, E043 = ROOT / "experiments" / "E040_tint_topology", ROOT / "experiments" / "E043_fourier_twin"
sys.path[:0] = [str(E040), str(ROOT)]
OUT = HERE / "runs"
KS = [0, 1, 2, 3, 5, 8]
PQC_CFGS = [dict(n_layers=L, lr=0.05) for L in (1, 2, 3)]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def triangles(edges):
    E = {tuple(sorted(e)) for e in edges}
    nodes = sorted({i for e in E for i in e})
    return [t for t in itertools.combinations(nodes, 3) if all(p in E for p in itertools.combinations(t, 2))]


def learn_graph(S, e043):
    from interpret.utils import measure_interactions
    from sklearn.metrics import average_precision_score
    X, y, tr = S["X"], S["y"], S["tr"]
    ranked = measure_interactions(X[tr], y[tr])
    pairs = [tuple(sorted(int(i) for i in p)) for p, _ in ranked]
    true = {tuple(sorted(e)) for e in S["true_edges"]}
    ap = float(average_precision_score([p in true for p in pairs], -np.arange(len(pairs)))) if true else None
    best = None
    for k in KS:
        E = pairs[:k]
        r = e043.fit(S, [tuple(t) for t in triangles(E)] + E)
        if best is None or r["val_auroc"] > best[0]["val_auroc"]:
            best = (r, k, E)
    r, k, E = best
    tp = len(set(E) & true)
    return dict(edges=E, k=k, ranking_ap=ap, precision=tp / k if k else None, recall=tp / len(true) if true else None,
                twin=r)


def fit_one(args):
    family, n, seed, name = args
    import torch
    torch.set_num_threads(1)
    from sklearn.metrics import roc_auc_score
    e040 = _load("e040run", E040 / "run.py")
    prev = sys.modules.get("run")
    sys.modules["run"] = e040  # E043 does `from run import setup` (E040's run.py)
    try:
        e043 = _load("e043run", E043 / "run.py")
    finally:
        if prev is not None:
            sys.modules["run"] = prev
        else:
            sys.modules.pop("run", None)
    S = e040.setup(family, n, seed)
    X, y, tr, va, d = S["X"], S["y"], S["tr"], S["va"], S["d"]
    Xte, yte = np.nan_to_num(S["test"].X), S["test"].y.astype(int)
    G = learn_graph(S, e043)  # deterministic given (family, n, seed); recomputed per model to keep workers independent
    hyper = [tuple(int(i) for i in h) for h in S["task"].gt.hyperedges]
    oracle_groups = hyper + [tuple(e) for e in S["true_edges"]]
    learned_groups = [tuple(t) for t in triangles(G["edges"])] + G["edges"]
    t0, extra = time.time(), {}
    if name.startswith("pqc"):
        from qmodel import fit_pqc, n_params
        edges = G["edges"] if name == "pqc_learned" else S["true_edges"]
        best = None
        for cfg in PQC_CFGS:
            model, info = fit_pqc(X[tr], y[tr], X[va], y[va], edges, epochs=400, seed=seed, **cfg)
            with torch.no_grad():
                f = lambda Z: np.concatenate([model(torch.from_numpy(np.asarray(Z[i:i + 4096], dtype=np.float32))).numpy()
                                              for i in range(0, len(Z), 4096)])
                v = float(roc_auc_score(y[va], f(X[va])))
                if best is None or v > best[0]:
                    best = (v, cfg, float(roc_auc_score(yte, f(Xte))), n_params(model))
        val, cfg, auc, npar = best
        extra = dict(cfg=cfg, val_auroc=val, n_params=npar, edges=[list(e) for e in edges])
    elif name.startswith("twin"):
        r = G["twin"] if name == "twin_learned" else e043.fit(S, oracle_groups)
        auc, extra = r["test_auroc"], {k: r[k] for k in ("K", "C", "val_auroc", "n_feat")}
    elif name.startswith("ebm"):
        from interpret.glassbox import ExplainableBoostingClassifier
        inter = {"ebm_learned": G["edges"] or 0, "ebm_oracle": S["true_edges"] or 0, "ebm_auto": 0.9}[name]
        m = ExplainableBoostingClassifier(interactions=inter, random_state=seed, n_jobs=1).fit(X[tr], y[tr])
        auc = float(roc_auc_score(yte, m.predict_proba(Xte)[:, 1]))
    elif name == "hgb":
        from sklearn.ensemble import HistGradientBoostingClassifier
        best = None
        for depth, lr in itertools.product([2, 3, 4, 6], [0.05, 0.1]):
            m = HistGradientBoostingClassifier(max_depth=depth, learning_rate=lr, max_iter=300, random_state=seed).fit(X[tr], y[tr])
            v = roc_auc_score(y[va], m.predict_proba(X[va])[:, 1])
            if best is None or v > best[0]:
                best = (v, m, (depth, lr))
        auc, extra = float(roc_auc_score(yte, best[1].predict_proba(Xte)[:, 1])), dict(cfg=best[2], val_auroc=best[0])
    elif name == "lr":
        from sklearn.linear_model import LogisticRegressionCV
        m = LogisticRegressionCV(Cs=10, cv=5, max_iter=2000).fit(X[tr], y[tr])
        auc = float(roc_auc_score(yte, m.predict_proba(Xte)[:, 1]))
    graph = {k: v for k, v in G.items() if k != "twin"}
    return {"family": family, "n": n, "seed": seed, "model": name, "test_auroc": auc, "fit_seconds": time.time() - t0,
            "d": d, "true_edges": [list(e) for e in S["true_edges"]], "hyperedges": [list(h) for h in hyper],
            "graph": graph, **extra}


MODELS = ["pqc_learned", "pqc_oracle", "twin_learned", "twin_oracle", "ebm_learned", "ebm_oracle", "ebm_auto", "hgb", "lr"]


def main(family, n, seed, workers):
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"{family}_n{n}_s{seed}.jsonl"
    done = {json.loads(l)["model"] for l in out.read_text().splitlines()} if out.exists() else set()
    todo = [(family, n, seed, m) for m in MODELS if m not in done]
    with ProcessPoolExecutor(max_workers=workers) as ex, open(out, "a") as f:
        for row in ex.map(fit_one, todo):
            f.write(json.dumps(row, default=float) + "\n"); f.flush()
            print(row["model"], round(row["test_auroc"], 3), row["graph"]["k"], round(row["fit_seconds"], 1), flush=True)


if __name__ == "__main__":
    fam, n, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    main(fam, n, seed, int(sys.argv[4]) if len(sys.argv) > 4 else 4)
