"""E047 — X-7 "Fourier-wall regime + low-rank twin" (exploratory, synthetic; H-P15, H-P16, H-P17-descriptive, H-P10).

Families: tasks.py (product_k{k}, highrank_k{k}, additive_k{k}; k in {2..5}; d = 10; hyperedge S known = oracle).
Unit = (family, n, seed); split/test as E040 (first n rows, 20 % val by rng(seed); fresh 5000-row test, data_seed
100000 + seed). Every model is TRAINED ON TRAIN ONLY; configs are chosen by val AUROC (val also used for early stopping
of the gradient-trained models); the test set is used once, for the chosen config.
Models:
  pqc_star        ReuploadPQC (E040 qmodel) with CZ star on S (hub chosen by seed) => S ⊆ B_G(hub, 1) (I-17);
                  3 configs (L, lr) in {(2, .05), (3, .05), (2, .02)}, 400 epochs, early stop on val loss (patience 60).
                  Audit BEFORE training (B7): structural (S inside a ball, no reachable group outside S) + numeric
                  (superset importance of S at the random init > 0 for every config => no GF(2)/frame zero).
                  After training (cheap, descriptive, H-P16/H-P17): effective rank of the learned interaction tensor
                  on S (grid 8^k, mains removed, most balanced bipartition), same statistic for the ground truth.
  twin_full       E043 fit(): logistic on trig features (u = pi/2 x), mains of all 10 features + FULL tensor on the
                  reachable support (all subsets of S, = the PQC light cone), K in {1, 2} x 8 C (16 configs, as E043/E045)
  twin_full_eq3   same features, K = 2, C in {0.01, 0.1, 1} (3 configs = equal budget with the PQC)
  twin_add        E043 fit() with no groups (mains only; the additive bar)
  cp_r{1,2,4}     low-rank CP twin on the same per-feature K = 2 trig basis: logit = c + sum_j w_j.b(x_j)
                  + sum_r lam_r prod_{v in S} a_{r,v}.[1, b(x_v)]; Adam, 400 epochs, early stop on val loss,
                  3 configs (lr, weight_decay) in {(.05, 1e-4), (.05, 1e-2), (.02, 1e-3)} (equal budget with the PQC)
  hgb_matched     HistGradientBoosting on X[:, S] only (oracle features), E045 8-config grid
  hgb             HistGradientBoosting on all features, E045 8-config grid
  mlp             MLPClassifier (64, 64), alpha in {1e-3, 1e-2, 1e-1} (3 configs), early_stopping inside train
Usage: python run.py <family> <n> <seed> [cpu] -> runs/<family>_n<n>_s<seed>.jsonl (one row per model, resumable)
"""
from __future__ import annotations

import importlib.util
import itertools
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E040, E043 = ROOT / "experiments" / "E040_tint_topology", ROOT / "experiments" / "E043_fourier_twin"
sys.path[:0] = [str(HERE), str(E040), str(ROOT)]
OUT = Path(os.environ.get("KQML_RUNS_DIR", HERE / "runs"))
MODELS = ["pqc_star", "twin_full", "twin_full_eq3", "twin_add", "cp_r1", "cp_r2", "cp_r4", "hgb_matched", "hgb", "mlp"]
PQC_CFGS = [dict(n_layers=2, lr=0.05), dict(n_layers=3, lr=0.05), dict(n_layers=2, lr=0.02)]
CP_CFGS = [dict(lr=0.05, wd=1e-4), dict(lr=0.05, wd=1e-2), dict(lr=0.02, wd=1e-3)]
EQ3_CS = [0.01, 0.1, 1.0]
MLP_ALPHAS = [1e-3, 1e-2, 1e-1]
EPOCHS, PATIENCE = 400, 60
RANK_GRID = 8


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def load_e043():
    """E043 run.py does `from run import setup` (E040's run.py); this file is also run.py -> load by path."""
    e040 = _load("e040run", E040 / "run.py")
    prev = sys.modules.get("run")
    sys.modules["run"] = e040
    try:
        return _load("e043run", E043 / "run.py")
    finally:
        if prev is not None:
            sys.modules["run"] = prev
        else:
            sys.modules.pop("run", None)


def batched(fn, Z, chunk=4096):
    import torch
    Z = np.asarray(Z, dtype=np.float32)
    with torch.no_grad():
        return np.concatenate([fn(torch.from_numpy(Z[i:i + chunk])).numpy() for i in range(0, len(Z), chunk)]).astype(float)


# ------------------------------------------------------------------------------------------- audits / rank
def superset_importance(f, S, d, n_mc=256, seed=0):
    """Liu-Owen superset importance Upsilon^2_S / Var(f) by the 2^|S| inclusion-exclusion estimator (MC)."""
    rng = np.random.default_rng(seed)
    X, Z = rng.uniform(-1, 1, (n_mc, d)), rng.uniform(-1, 1, (n_mc, d))
    S = list(S)
    pts, signs = [], []
    for T in itertools.product([0, 1], repeat=len(S)):  # 1 = take x, 0 = take z on that member of S
        W = X.copy()
        for v, t in zip(S, T):
            if not t:
                W[:, v] = Z[:, v]
        pts.append(W); signs.append((-1) ** (len(S) - sum(T)))
    F = f(np.concatenate(pts)).reshape(len(pts), n_mc)
    Dlt = (np.asarray(signs)[:, None] * F).sum(0)
    var = f(X).var()
    return float(np.mean(Dlt ** 2) / 2 ** len(S) / var) if var > 0 else 0.0


def interaction_rank(f, S, d, m=RANK_GRID):
    """Effective rank of the interaction part of f on S: grid of m midpoints per feature in S (others = 0),
    remove mean + main effects (grid Hoeffding projection), matricise on the most balanced bipartition, SVD."""
    g = (np.arange(m) + 0.5) / m * 2 - 1
    S = list(S); k = len(S)
    grid = np.array(list(itertools.product(g, repeat=k)))
    Xg = np.zeros((len(grid), d)); Xg[:, S] = grid
    T = f(Xg).reshape((m,) * k)
    R = T - T.mean()
    for ax in range(k):
        main = T.mean(axis=tuple(a for a in range(k) if a != ax)) - T.mean()
        shape = [1] * k; shape[ax] = m
        R = R - main.reshape(shape)
    h = k // 2
    sv = np.linalg.svd(R.reshape(m ** h, m ** (k - h)), compute_uv=False)
    e = sv ** 2
    tot = e.sum()
    if tot <= 1e-12 * max(T.var(), 1e-300):
        return dict(rank99=0, rank_entropy=0.0, inter_energy_frac=0.0, bipartition=[S[:h], S[h:]])
    p = e / tot
    return dict(rank99=int(np.searchsorted(np.cumsum(p), 0.99) + 1),
                rank_entropy=float(np.exp(-(p[p > 0] * np.log(p[p > 0])).sum())),
                inter_energy_frac=float(tot / ((T - T.mean()) ** 2).sum()), bipartition=[S[:h], S[h:]])


# ------------------------------------------------------------------------------------------------ CP twin
def trig_basis(X, K=2):
    U = (np.pi / 2) * np.asarray(X, float)
    return np.stack([f(k * U) for k in range(1, K + 1) for f in (np.cos, np.sin)], -1)  # (n, d, 2K)


def fit_cp(Xtr, ytr, Xva, yva, S, R, lr, wd, seed, K=2):
    import torch
    from torch import nn
    torch.manual_seed(seed)
    d, k, nb = Xtr.shape[1], len(S), 2 * K

    class CP(nn.Module):
        def __init__(self):
            super().__init__()
            g = torch.Generator().manual_seed(seed)
            self.w = nn.Parameter(torch.zeros(d * nb)); self.c = nn.Parameter(torch.zeros(()))
            A = torch.randn(R, k, nb + 1, generator=g) * 0.5
            A[:, :, 0] = 1.0
            self.A = nn.Parameter(A)
            self.lam = nn.Parameter(torch.randn(R, generator=g) * 0.1)

        def forward(self, B):  # B (n, d, nb)
            main = B.reshape(B.shape[0], -1) @ self.w + self.c
            BS = torch.cat([torch.ones(B.shape[0], k, 1), B[:, S, :]], -1)  # (n, k, nb+1)
            G = torch.einsum("nkb,rkb->nrk", BS, self.A).prod(-1)  # (n, R)
            return main + G @ self.lam

    m = CP()
    opt = torch.optim.Adam(m.parameters(), lr=lr, weight_decay=wd)
    Bt, yt = torch.tensor(trig_basis(Xtr, K), dtype=torch.float32), torch.tensor(ytr, dtype=torch.float32)
    Bv, yv = torch.tensor(trig_basis(Xva, K), dtype=torch.float32), torch.tensor(yva, dtype=torch.float32)
    lossf = nn.BCEWithLogitsLoss()
    best, best_state, bad = np.inf, None, 0
    for ep in range(EPOCHS):
        m.train(); opt.zero_grad()
        loss = lossf(m(Bt), yt); loss.backward(); opt.step()
        with torch.no_grad():
            vl = lossf(m(Bv), yv).item()
        if vl < best - 1e-5:
            best, bad = vl, 0
            best_state = {kk: v.detach().clone() for kk, v in m.state_dict().items()}
        else:
            bad += 1
            if bad >= PATIENCE:
                break
    m.load_state_dict(best_state); m.eval()
    predict = lambda Z: batched(lambda t: m(t), trig_basis(Z, K))  # noqa: E731
    return predict, sum(p.numel() for p in m.parameters()), dict(best_val_loss=best, epochs_run=ep + 1)


# --------------------------------------------------------------------------------------------- one model
def fit_one(args):
    family, n, seed, name = args
    import torch
    torch.set_num_threads(1)
    from sklearn.metrics import roc_auc_score
    import tasks
    S = tasks.setup(family, n, seed)
    X, y, tr, va, d, Sv, k = S["X"], S["y"], S["tr"], S["va"], S["d"], S["S"], S["k"]
    Xte, yte = np.nan_to_num(S["test"].X), S["test"].y.astype(int)
    hub, edges = tasks.star_cover(Sv, seed)
    t0, extra = time.time(), {}
    if name == "pqc_star":
        from qmodel import ReuploadPQC, fit_pqc, n_params
        audit = []
        for cfg in PQC_CFGS:  # audit before any training (B7 / I-17)
            a = tasks.structural_audit(Sv, edges, d, cfg["n_layers"])
            m0 = ReuploadPQC(d, edges, cfg["n_layers"], seed)
            a["superset_importance_S_init"] = superset_importance(lambda Z: batched(m0, Z), Sv, d, seed=seed)
            a["clean"] = bool(a["S_in_some_ball"] and a["n_groups_outside_S"] == 0 and a["superset_importance_S_init"] > 1e-8)
            audit.append(a)
        if not all(a["clean"] for a in audit):
            raise RuntimeError(f"reachable-support audit failed: {audit}")
        best = None
        for cfg in PQC_CFGS:
            model, info = fit_pqc(X[tr], y[tr], X[va], y[va], edges, epochs=EPOCHS, seed=seed, patience=PATIENCE, **cfg)
            v = float(roc_auc_score(y[va], batched(model, X[va])))
            if best is None or v > best[0]:
                best = (v, cfg, model, info)
        val, cfg, model, info = best
        auc = float(roc_auc_score(yte, batched(model, Xte)))
        fit_s = time.time() - t0
        rank = interaction_rank(lambda Z: batched(model, Z), Sv, d)
        rank_gt = interaction_rank(S["task"].gt.f, Sv, d)
        extra = dict(cfg=cfg, val_auroc=val, n_params=n_params(model), epochs_run=info["epochs_run"], audit=audit,
                     eff_rank=rank, eff_rank_gt=rank_gt,
                     enc_a_mean=float(model.enc_a.detach().abs().mean()))
    elif name in ("twin_full", "twin_add"):
        e043 = load_e043()
        groups = tasks.cone_groups(edges, d, 2, max_order=k) if name == "twin_full" else []
        r = e043.fit(S, groups)
        auc, fit_s = r["test_auroc"], time.time() - t0
        extra = dict(cfg=dict(K=r["K"], C=r["C"]), val_auroc=r["val_auroc"], n_params=r["n_feat"] + 1, n_groups=len(groups))
    elif name == "twin_full_eq3":
        from sklearn.linear_model import LogisticRegression
        e043 = load_e043()
        groups = tasks.cone_groups(edges, d, 2, max_order=k)
        Ftr, Fva = e043.feats(X[tr], groups, 2), e043.feats(X[va], groups, 2)
        mu, sd = Ftr.mean(0), Ftr.std(0) + 1e-9
        best = None
        for C in EQ3_CS:
            mdl = LogisticRegression(C=C, max_iter=5000).fit((Ftr - mu) / sd, y[tr])
            v = float(roc_auc_score(y[va], mdl.predict_proba((Fva - mu) / sd)[:, 1]))
            if best is None or v > best[0]:
                best = (v, C, mdl)
        val, C, mdl = best
        auc = float(roc_auc_score(yte, mdl.predict_proba((e043.feats(Xte, groups, 2) - mu) / sd)[:, 1]))
        fit_s = time.time() - t0
        extra = dict(cfg=dict(K=2, C=C), val_auroc=val, n_params=int(len(mu)) + 1)
    elif name.startswith("cp_r"):
        R = int(name[4:])
        best = None
        for cfg in CP_CFGS:
            pred, npar, info = fit_cp(X[tr], y[tr], X[va], y[va], list(Sv), R, seed=seed, **cfg)
            v = float(roc_auc_score(y[va], pred(X[va])))
            if best is None or v > best[0]:
                best = (v, cfg, pred, npar, info)
        val, cfg, pred, npar, info = best
        auc, fit_s = float(roc_auc_score(yte, pred(Xte))), time.time() - t0
        extra = dict(cfg=cfg, val_auroc=val, n_params=npar, epochs_run=info["epochs_run"])
    elif name.startswith("hgb"):
        from sklearn.ensemble import HistGradientBoostingClassifier
        cols = list(Sv) if name == "hgb_matched" else list(range(d))
        best = None
        for depth, lr in itertools.product([2, 3, 4, 6], [0.05, 0.1]):
            mdl = HistGradientBoostingClassifier(max_depth=depth, learning_rate=lr, max_iter=300,
                                                 random_state=seed).fit(X[tr][:, cols], y[tr])
            v = float(roc_auc_score(y[va], mdl.predict_proba(X[va][:, cols])[:, 1]))
            if best is None or v > best[0]:
                best = (v, (depth, lr), mdl)
        val, cfg, mdl = best
        auc, fit_s = float(roc_auc_score(yte, mdl.predict_proba(Xte[:, cols])[:, 1])), time.time() - t0
        extra = dict(cfg=dict(max_depth=cfg[0], lr=cfg[1]), val_auroc=val, features=cols)
    elif name == "mlp":
        from sklearn.neural_network import MLPClassifier
        best = None
        for alpha in MLP_ALPHAS:
            mdl = MLPClassifier(hidden_layer_sizes=(64, 64), alpha=alpha, max_iter=2000, early_stopping=True,
                                random_state=seed).fit(X[tr], y[tr])
            v = float(roc_auc_score(y[va], mdl.predict_proba(X[va])[:, 1]))
            if best is None or v > best[0]:
                best = (v, alpha, mdl)
        val, alpha, mdl = best
        auc, fit_s = float(roc_auc_score(yte, mdl.predict_proba(Xte)[:, 1])), time.time() - t0
        extra = dict(cfg=dict(alpha=alpha), val_auroc=val,
                     n_params=int(sum(c.size for c in mdl.coefs_) + sum(b.size for b in mdl.intercepts_)))
    else:
        raise KeyError(name)
    return {"family": family, "n": n, "seed": seed, "model": name, "test_auroc": auc, "fit_seconds": fit_s,
            "d": d, "kind": S["kind"], "k": k, "S": list(Sv), "hub": hub, "edges": [list(e) for e in edges],
            "gt": S["gt"], **extra}


def main(family, n, seed, workers):
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"{family}_n{n}_s{seed}.jsonl"
    done = {json.loads(l)["model"] for l in out.read_text().splitlines()} if out.exists() else set()
    todo = [(family, n, seed, m) for m in MODELS if m not in done]  # pqc first (longest)
    with ProcessPoolExecutor(max_workers=max(1, workers)) as ex, open(out, "a") as f:
        for row in ex.map(fit_one, todo):
            f.write(json.dumps(row, default=float) + "\n"); f.flush()
            print(row["model"], round(row["test_auroc"], 3), row.get("cfg"), round(row["fit_seconds"], 1), flush=True)


if __name__ == "__main__":
    fam, n, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    main(fam, n, seed, int(sys.argv[4]) if len(sys.argv) > 4 else 4)
