"""E050 — P8 round 1 candidate methods (beta scenario, D-034) and strong classical baselines.

Spec: methods/P8_METHOD_PORTFOLIO.md. Every model exposes  fit(A_tr, y_tr, cfg, A_va=None, y_va=None, epochs=None)
-> fitted object with .predict_proba(A) (P(y=1)) and .info (dict, JSON-safe). A = design matrix from Design (numeric,
imputed, one-hot, missing indicators); each model applies its own (train-fitted) transform on top.

Candidates
  lcam  (M-beta1)  "light-cone additive model": L2-logistic on trigonometric features of u = (pi/2) q(x), q = train-fitted
                   quantile map to [-1, 1]; main effects {cos k u_i, sin k u_i}_{k<=K} + pure interaction products over
                   the groups of a graph learned on the training data only (FAST pair ranking, top-k pairs, + every
                   triangle of the chosen graph = the radius-1 light-cone hyperedges of Thm T/C). Twin of E043/E046 on
                   real data.
  aflr  (M-beta2)  "additive + low-rank Fourier ANOVA": f = b + sum_i a_i.phi(u_i) + sum_{i<j} sum_{r<=R}
                   (p_ijr.phi(u_i)) (q_ijr.phi(u_j)) over ALL pairs (no graph learning); group-lasso on each pair block
                   selects interactions; CP low-rank keeps parameter count linear in K (E047: CP closed the Fourier wall).
Baselines
  lr (L2 logistic on standardised design), ebm (GA2M, interpret), hgb (sklearn HistGradientBoosting); kan_only is taken
  from E044 (identical outer folds) — see run.py.
"""
from __future__ import annotations

import itertools

import numpy as np

N_CFG = 20  # PREREGISTRATION §3.1: 20 random-search configurations per model (equal budget)


# --------------------------------------------------------------------------- configuration spaces (fixed, seed 0)
def _sample(grid: dict, n: int = N_CFG, seed: int = 0) -> list[dict]:
    keys = list(grid)
    allc = [dict(zip(keys, v)) for v in itertools.product(*[grid[k] for k in keys])]
    if len(allc) <= n:
        return allc
    rng = np.random.default_rng(seed)
    return [allc[i] for i in sorted(rng.choice(len(allc), n, replace=False))]


CONFIGS = {
    "lcam": _sample({"k": [0, 2, 4, 8, 12], "K": [1, 2], "C": [0.003, 0.01, 0.03, 0.1, 0.3, 1.0]}),
    "aflr": _sample({"K": [1, 2], "R": [1, 2], "lam_g": [1e-3, 3e-3, 1e-2, 3e-2], "lam_2": [1e-3, 1e-2]}),
    "lr": [{"C": float(c)} for c in np.logspace(-3, 2, N_CFG)],
    "hgb": _sample({"learning_rate": [0.02, 0.05, 0.1], "max_leaf_nodes": [4, 8, 16, 31],
                    "min_samples_leaf": [5, 10, 20, 40], "l2_regularization": [0.0, 1.0], "max_iter": [100, 300]}),
    "ebm": _sample({"interactions": [0, 5, 10, 20], "learning_rate": [0.005, 0.01, 0.03], "max_leaves": [2, 3],
                    "min_samples_leaf": [2, 4, 10]}),
}
ITERATIVE = {"aflr"}  # early stopping on inner-val; refit with median best epoch


# --------------------------------------------------------------------------- design matrix (PREREG §3.1)
class Design:
    """Impute median (numeric) / mode (binary, nominal), missing indicator if > 5% missing in train, one-hot nominal."""

    def fit(self, X, meta, ind_rate: float = 0.05):
        self.nom = [c for c in X.columns if c in meta["nominal"]]
        self.oth = [c for c in X.columns if c not in self.nom]
        self.fill, self.levels, self.ind = {}, {}, []
        for c in X.columns:
            s = X[c].dropna()
            if c in self.nom or c in meta["binary"]:
                self.fill[c] = float(s.mode().sort_values().iloc[0]) if len(s) else 0.0
            else:
                self.fill[c] = float(s.median()) if len(s) else 0.0
            if X[c].isna().mean() > ind_rate:
                self.ind.append(c)
        for c in self.nom:
            self.levels[c] = sorted(X[c].fillna(self.fill[c]).unique())
        # column groups: one-hot columns of one nominal variable share a group (no within-group interactions)
        self.groups = [c for c in self.oth] + [c for c in self.nom for _ in self.levels[c]] + [f"{c}__na" for c in self.ind]
        self.names = list(self.oth) + [f"{c}={lv}" for c in self.nom for lv in self.levels[c]] + [f"{c}__na" for c in self.ind]
        return self

    def transform(self, X):
        Xf = X.fillna(self.fill)
        cols = [Xf[c].values for c in self.oth]
        cols += [(Xf[c].values == lv).astype(float) for c in self.nom for lv in self.levels[c]]
        cols += [X[c].isna().values.astype(float) for c in self.ind]
        return np.column_stack(cols).astype(float)


class QMap:
    """Train-fitted map of each column to [-1, 1]: quantile (uniform) for columns with > 2 values, {min,max}->{-1,1}
    for binary columns; constant columns -> 0."""

    def fit(self, A):
        from sklearn.preprocessing import QuantileTransformer
        self.kind = []
        self.qt = QuantileTransformer(n_quantiles=min(1000, len(A)), output_distribution="uniform", subsample=10**9,
                                      random_state=0).fit(A)
        self.lo, self.hi = A.min(0), A.max(0)
        for j in range(A.shape[1]):
            nu = len(np.unique(A[:, j]))
            self.kind.append("const" if nu < 2 else "bin" if nu == 2 else "cont")
        return self

    def transform(self, A):
        Q = 2 * self.qt.transform(A) - 1
        out = np.zeros_like(A, dtype=float)
        for j, k in enumerate(self.kind):
            if k == "cont":
                out[:, j] = Q[:, j]
            elif k == "bin":
                out[:, j] = np.where(A[:, j] >= self.hi[j], 1.0, -1.0)
        return np.clip(out, -1, 1)


def trig(U, K):  # U: (n, d) angles -> (n, d, 2K) non-constant basis
    return np.concatenate([np.stack([np.cos(k * U), np.sin(k * U)], -1) for k in range(1, K + 1)], -1)


# --------------------------------------------------------------------------- M-beta1: LCAM
def fast_pairs(A, y, groups):
    """FAST pair ranking (Lou et al. 2013 via interpret) on training data; drops pairs within one nominal variable."""
    from interpret.utils import measure_interactions
    ranked = measure_interactions(A, y)
    out = []
    for p, _ in ranked:
        i, j = sorted(int(t) for t in p)
        if groups[i] != groups[j]:
            out.append((i, j))
    return out


def triangles(edges):
    E = {tuple(sorted(e)) for e in edges}
    nodes = sorted({i for e in E for i in e})
    return [t for t in itertools.combinations(nodes, 3) if all(p in E for p in itertools.combinations(t, 2))]


class LCAM:
    def __init__(self, groups, pair_rank=None):
        self.groups, self.pair_rank = groups, pair_rank  # pair_rank may be precomputed on exactly these training rows

    def _feats(self, A):
        X = self.q.transform(A)
        B = trig((np.pi / 2) * X, self.K)  # (n, d, 2K)
        cols = [B[:, j, :] for j in self.mains]
        for g in self.hyper:
            P = B[:, g[0], :]
            for j in g[1:]:
                P = (P[:, :, None] * B[:, j, None, :]).reshape(len(A), -1)
            cols.append(P)
        F = np.concatenate(cols, 1)
        return F[:, self.keep]

    def fit(self, A, y, cfg, **_):
        from sklearn.linear_model import LogisticRegression
        self.K = int(cfg["K"])
        self.q = QMap().fit(A)
        self.mains = [j for j, k in enumerate(self.q.kind) if k != "const"]
        ranked = self.pair_rank if self.pair_rank is not None else fast_pairs(A, y, self.groups)
        edges = [e for e in ranked if self.q.kind[e[0]] != "const" and self.q.kind[e[1]] != "const"][: int(cfg["k"])]
        self.hyper = [tuple(t) for t in triangles(edges)] + [tuple(e) for e in edges]
        self.keep = slice(None)
        F = self._feats(A)
        sd = F.std(0)
        self.keep = np.where(sd > 1e-9)[0]
        F = F[:, self.keep]
        self.mu, self.sd = F.mean(0), F.std(0)
        self.m = LogisticRegression(C=float(cfg["C"]), max_iter=5000).fit((F - self.mu) / self.sd, y)
        self.info = {"edges": [list(map(int, e)) for e in edges], "n_triangles": len(self.hyper) - len(edges),
                     "n_features": int(F.shape[1])}
        return self

    def predict_proba(self, A):
        return self.m.predict_proba((self._feats(A) - self.mu) / self.sd)[:, 1]


# --------------------------------------------------------------------------- M-beta2: AFLR (torch)
class AFLR:
    MAX_EPOCHS, PATIENCE, LR = 400, 30, 0.03

    def __init__(self, groups, seed=0):
        self.groups, self.seed = groups, seed

    def _phi(self, A):
        import torch
        return torch.tensor(trig((np.pi / 2) * self.q.transform(A)[:, self.cols], self.K), dtype=torch.float32)

    def _f(self, Phi):
        import torch
        main = torch.einsum("ndk,dk->n", Phi, self.a)
        if len(self.I):
            g1 = torch.einsum("npk,prk->npr", Phi[:, self.I, :], self.P)
            g2 = torch.einsum("npk,prk->npr", Phi[:, self.J, :], self.Q)
            main = main + (g1 * g2).sum((1, 2))
        return main + self.b

    def fit(self, A, y, cfg, A_va=None, y_va=None, epochs=None):
        import torch
        torch.manual_seed(self.seed)
        self.K, R = int(cfg["K"]), int(cfg["R"])
        self.q = QMap().fit(A)
        self.cols = [j for j, k in enumerate(self.q.kind) if k != "const"]
        grp = [self.groups[j] for j in self.cols]
        pairs = [(a, b) for a in range(len(self.cols)) for b in range(a + 1, len(self.cols)) if grp[a] != grp[b]]
        self.I = torch.tensor([p[0] for p in pairs], dtype=torch.long)
        self.J = torch.tensor([p[1] for p in pairs], dtype=torch.long)
        d, k2 = len(self.cols), 2 * self.K
        g = torch.Generator().manual_seed(self.seed)
        self.a = torch.zeros(d, k2, requires_grad=True)
        self.P = (0.1 * torch.randn(len(pairs), R, k2, generator=g)).requires_grad_()
        self.Q = (0.1 * torch.randn(len(pairs), R, k2, generator=g)).requires_grad_()
        p0 = float(np.clip(y.mean(), 1e-3, 1 - 1e-3))
        self.b = torch.tensor(np.log(p0 / (1 - p0)), dtype=torch.float32, requires_grad=True)
        opt = torch.optim.Adam([self.a, self.P, self.Q, self.b], lr=self.LR)
        Phi, yt = self._phi(A), torch.tensor(y, dtype=torch.float32)
        Pva = self._phi(A_va) if A_va is not None else None
        yva = torch.tensor(y_va, dtype=torch.float32) if A_va is not None else None
        bce = torch.nn.functional.binary_cross_entropy_with_logits
        best, best_ep, best_state, bad = np.inf, 0, None, 0
        n_ep = epochs if epochs is not None else self.MAX_EPOCHS
        for ep in range(1, n_ep + 1):
            opt.zero_grad()
            pen = cfg["lam_2"] * (self.a ** 2).sum()
            if len(pairs):
                pen = pen + cfg["lam_g"] * torch.sqrt((self.P ** 2).sum((1, 2)) + (self.Q ** 2).sum((1, 2)) + 1e-8).sum()
            loss = bce(self._f(Phi), yt) + pen
            loss.backward()
            opt.step()
            if Pva is not None and epochs is None:
                with torch.no_grad():
                    vl = float(bce(self._f(Pva), yva))
                if vl < best - 1e-5:
                    best, best_ep, bad = vl, ep, 0
                    best_state = [t.detach().clone() for t in (self.a, self.P, self.Q, self.b)]
                else:
                    bad += 1
                    if bad >= self.PATIENCE:
                        break
        if best_state is not None:
            with torch.no_grad():
                for t, s in zip((self.a, self.P, self.Q, self.b), best_state):
                    t.copy_(s)
        with torch.no_grad():
            norms = (torch.sqrt((self.P ** 2).sum((1, 2)) + (self.Q ** 2).sum((1, 2))) if len(pairs)
                     else torch.zeros(0)).numpy()
        self.pair_scores = [(int(self.cols[i]), int(self.cols[j]), float(n)) for (i, j), n in zip(pairs, norms)]
        order = np.argsort(-norms)[:10]
        self.info = {"best_epoch": int(best_ep or n_ep), "n_pairs": len(pairs),
                     "n_params": int(d * k2 + 2 * len(pairs) * R * k2 + 1),
                     "active_pairs_1e-2": int((norms > 1e-2).sum()),
                     "top_pairs": [[int(self.cols[pairs[i][0]]), int(self.cols[pairs[i][1]]), float(norms[i])]
                                   for i in order]}
        return self

    def predict_proba(self, A):
        import torch
        with torch.no_grad():
            return torch.sigmoid(self._f(self._phi(A))).numpy()


# --------------------------------------------------------------------------- baselines
class SK:
    def __init__(self, name, seed=0):
        self.name, self.seed = name, seed

    def fit(self, A, y, cfg, **_):
        if self.name == "lr":
            from sklearn.linear_model import LogisticRegression
            from sklearn.pipeline import make_pipeline
            from sklearn.preprocessing import StandardScaler
            self.m = make_pipeline(StandardScaler(), LogisticRegression(C=cfg["C"], max_iter=5000)).fit(A, y)
        elif self.name == "hgb":
            from sklearn.ensemble import HistGradientBoostingClassifier
            self.m = HistGradientBoostingClassifier(early_stopping=False, random_state=self.seed, **cfg).fit(A, y)
        elif self.name == "ebm":
            from interpret.glassbox import ExplainableBoostingClassifier
            self.m = ExplainableBoostingClassifier(outer_bags=8, n_jobs=1, random_state=self.seed, **cfg).fit(A, y)
        self.info = {}
        return self

    def predict_proba(self, A):
        return self.m.predict_proba(A)[:, 1]


def make(name, groups, seed=0, pair_rank=None):
    if name == "lcam":
        return LCAM(groups, pair_rank)
    if name == "aflr":
        return AFLR(groups, seed)
    return SK(name, seed)
