"""Model-agnostic interaction estimators + interaction-recovery metrics (P4.5).

Estimators take a black-box `f: (n, d) array -> (n,) array` that must be on the LINK scale for
classifiers (logit of the predicted probability; see `as_logit`). On the probability scale the logistic
link itself creates interactions (sigmoid(a+b) is not additive), so probability-scale estimates would
report spurious edges even for additive logits.

All estimators are INTERVENTIONAL: they evaluate f at points where some coordinates of a data row are
replaced by those of another row (product-of-marginals reference). Under independent inputs this targets
the Hoeffding/functional-ANOVA quantities of the ground truth exactly; under correlated inputs it
queries f off the data manifold (see BENCHMARK_SPECIFICATION.md, "Giới hạn").

Estimators
  fanova_mc        pick-freeze Monte Carlo: first-order V_i (Saltelli 2010), total VT_i (Jansen),
                   pure pairwise V_ij = V^closed_ij - V_i - V_j, superset / total-interaction index
                   TII_u = 2^-|u| E[(sum_{v subset u} (-1)^{|u|-|v|} f(x_{v <- z}))^2] (Liu & Owen 2006;
                   Fruth et al. 2014) for pairs and triples, and the signed (synergy) index.
  h_statistic      Friedman & Popescu (2008) H^2 (normalised) and the unnormalised numerator
                   (= variance of the pure pairwise PD component).
  mixed_partial_fd E[(d^2 f / dx_i dx_j)^2] by central finite differences (smooth models only).
  ebm_pair_importance  pair-term importances of a fitted interpret EBM.
Recovery metrics
  edge_recovery / triple_recovery: precision / recall / F1 at k = |true set|, AUROC and AP of the
  ranking, Spearman/Pearson with the true variance shares; optional alias map (redundant -> source).
"""
from __future__ import annotations

import itertools
from dataclasses import dataclass, field

import numpy as np
from scipy.special import logit as _logit

Pair = tuple


# ------------------------------------------------------------------------------------------ helpers
def as_logit(predict_proba, eps: float = 1e-6):
    """Wrap a predict_proba(X) (returning (n,2) or (n,)) into a link-scale black box."""
    def f(X):
        p = np.asarray(predict_proba(X))
        p = p[:, 1] if p.ndim == 2 else p
        return _logit(np.clip(p, eps, 1 - eps))
    return f


def with_eval_noise(f, sd: float, seed: int = 0):
    """Black box observed through i.i.d. N(0, sd^2) evaluation noise (e.g. finite-shot estimates)."""
    rng = np.random.default_rng(seed)

    def g(X):
        v = f(X)
        return v + sd * rng.standard_normal(len(v))
    return g


def _canon(p) -> tuple:
    return tuple(sorted(int(i) for i in p))


def _as_dict(scores, order: int = 2) -> dict:
    if isinstance(scores, dict):
        return {_canon(k): float(v) for k, v in scores.items()}
    S = np.asarray(scores, float)
    if order != 2 or S.ndim != 2:
        raise ValueError("matrix input only supported for pairs")
    d = S.shape[0]
    return {(i, j): float(max(S[i, j], S[j, i])) for i, j in itertools.combinations(range(d), 2)}


def to_matrix(scores: dict, d: int) -> np.ndarray:
    M = np.zeros((d, d))
    for (i, j), v in scores.items():
        M[i, j] = M[j, i] = v
    return M


def _eval_batched(f, blocks, max_rows: int = 200_000) -> list:
    """Evaluate f on a list of (n_i, d) arrays, concatenating into batches of <= max_rows rows."""
    out, buf, sizes = [], [], []
    rows = 0

    def flush():
        nonlocal buf, sizes, rows
        if not buf:
            return
        v = np.asarray(f(np.concatenate(buf, axis=0)), float).ravel()
        off = 0
        for s in sizes:
            out.append(v[off:off + s])
            off += s
        buf, sizes, rows = [], [], 0

    for b in blocks:
        if rows + len(b) > max_rows:
            flush()
        buf.append(b)
        sizes.append(len(b))
        rows += len(b)
    flush()
    return out


# ------------------------------------------------------------------------------- Monte-Carlo fANOVA
@dataclass
class FanovaMC:
    d: int
    n_mc: int
    n_evals: int
    mean: float
    var_total: float
    first: np.ndarray                     # V_i
    total: np.ndarray                     # VT_i
    pure_pair: dict = field(default_factory=dict)     # V_ij (pure 2nd-order component variance)
    tii_pair: dict = field(default_factory=dict)      # sum_{u >= {i,j}} sigma_u^2
    tii_triple: dict = field(default_factory=dict)    # sum_{u >= {i,j,k}} sigma_u^2
    signed_pair: dict = field(default_factory=dict)   # (i,j) -> (E[Delta*s], rho_syn)

    def nonadditive_share(self) -> float:
        """1 - sum_i V_i / Var(f): fraction of variance not explained by main effects."""
        return float(1.0 - self.first.sum() / self.var_total) if self.var_total > 0 else 0.0

    def shares(self, which: str) -> dict:
        src = {"pure": self.pure_pair, "superset": self.tii_pair, "triple": self.tii_triple}[which]
        v = self.var_total if self.var_total > 0 else 1.0
        return {k: val / v for k, val in src.items()}


def fanova_mc(f, X, n_mc: int = 2000, seed: int = 0, pairs="all", triples=None, features=None,
              signed: bool = True, max_rows: int = 200_000) -> FanovaMC:
    """Pick-freeze MC functional ANOVA of black box f, reference rows drawn (with replacement) from X.

    pairs / triples: 'all' | None | list of index tuples (restricted to `features` if given).
    Cost: n_mc * (2 + |features| + |pairs| + |triples|) evaluations of f.
    MC error: TII of a non-interacting pair is exactly 0 for a noise-free f (every summand vanishes);
    the pure-pair estimate mean(f_B * Delta_ij) has SE ~ sqrt(E[f_B^2 Delta^2]/N), which is large when
    higher-order terms dominate (~2 Var(f)/sqrt(N) for a pure 3-way parity) -> prefer TII for detection.
    """
    X = np.asarray(X, float)
    if np.isnan(X).any():
        raise ValueError("fanova_mc needs complete rows (impute first or pass X_full)")
    m, d = X.shape
    rng = np.random.default_rng(seed)
    ia = rng.integers(m, size=n_mc)
    ib = rng.integers(m, size=n_mc)
    if m > 1:  # avoid A and B sharing a row (Delta would be identically 0 there)
        same = ia == ib
        while same.any():
            ib[same] = rng.integers(m, size=int(same.sum()))
            same = ia == ib
    A, B = X[ia], X[ib]
    feats = list(range(d)) if features is None else sorted(map(int, features))
    if pairs == "all":
        pairs = list(itertools.combinations(feats, 2))
    pairs = [_canon(p) for p in (pairs or [])]
    if triples == "all":
        triples = list(itertools.combinations(feats, 3))
    triples = [_canon(t) for t in (triples or [])]
    need_pairs = sorted(set(pairs) | {p for t in triples for p in itertools.combinations(t, 2)})
    singles = sorted(set(feats) | {i for p in need_pairs for i in p})
    subsets = [()] + [(i,) for i in singles] + need_pairs + triples

    def block(u):
        Z = A.copy()
        if u:
            Z[:, list(u)] = B[:, list(u)]
        return Z

    vals = _eval_batched(f, [B] + [block(u) for u in subsets], max_rows)
    fB, fu = vals[0], dict(zip(subsets, vals[1:]))
    fA = fu[()]
    both = np.concatenate([fA, fB])
    mean, var = float(both.mean()), float(both.var())
    first = np.zeros(d)
    total = np.zeros(d)
    for i in singles:
        first[i] = np.mean(fB * (fu[(i,)] - fA))
        total[i] = 0.5 * np.mean((fA - fu[(i,)]) ** 2)
    res = FanovaMC(d=d, n_mc=n_mc, n_evals=n_mc * (1 + len(subsets)), mean=mean, var_total=var,
                   first=first, total=total)
    for (i, j) in pairs:
        closed = np.mean(fB * (fu[(i, j)] - fA))
        res.pure_pair[(i, j)] = float(closed - first[i] - first[j])
        delta = fA - fu[(i,)] - fu[(j,)] + fu[(i, j)]
        res.tii_pair[(i, j)] = float(0.25 * np.mean(delta ** 2))
        if signed:
            s = np.sign(A[:, i] - B[:, i]) * np.sign(A[:, j] - B[:, j])
            num = float(np.mean(delta * s))
            den = float(np.sqrt(np.mean(delta ** 2)))
            res.signed_pair[(i, j)] = (num, num / den if den > 0 else 0.0)
    for t in triples:
        acc = np.zeros(n_mc)
        for r in range(4):
            for v in itertools.combinations(t, r):
                acc += (-1) ** (3 - r) * fu[v if r else ()]
        res.tii_triple[t] = float(np.mean(acc ** 2) / 8.0)
    return res


# ------------------------------------------------------------------------------------ H-statistic
def h_statistic(f, X, pairs="all", n: int = 150, seed: int = 0, features=None,
                max_rows: int = 200_000) -> dict:
    """Friedman-Popescu H^2 for pairs, on n reference rows (also used as PD background).

    Returns {'H2': {pair: normalised H^2}, 'H2_unnorm': {pair: mean_l (PD_jk - PD_j - PD_k)^2}}.
    H2_unnorm estimates the variance of the pure pairwise component (not the superset); a pure 3-way
    term gives H = 0 for all its pairs. Cost: n^2 * (|features| + |pairs|) evaluations.
    """
    X = np.asarray(X, float)
    if np.isnan(X).any():
        raise ValueError("h_statistic needs complete rows")
    m, d = X.shape
    rng = np.random.default_rng(seed)
    S = X[rng.choice(m, size=min(n, m), replace=False)]
    nn = len(S)
    feats = list(range(d)) if features is None else sorted(map(int, features))
    if pairs == "all":
        pairs = list(itertools.combinations(feats, 2))
    pairs = [_canon(p) for p in pairs]
    singles = sorted({i for p in pairs for i in p})

    def grid(cols):
        G = np.repeat(S[None, :, :], nn, axis=0)          # G[l, r] = background row r ...
        G[:, :, list(cols)] = S[:, None, list(cols)]      # ... with cols set to those of eval row l
        return G.reshape(-1, d)

    keys = [(i,) for i in singles] + pairs
    vals = _eval_batched(f, [grid(k) for k in keys], max_rows)
    pd = {}
    for k, v in zip(keys, vals):
        p = v.reshape(nn, nn).mean(axis=1)
        pd[k] = p - p.mean()
    H2, H2u = {}, {}
    # guard 0/0: for pairs whose joint PD is (numerically) constant, e.g. two irrelevant features, both
    # numerator and denominator are round-off (~1e-30) and their ratio is meaningless -> H^2 := 0
    scale = max([float(np.sum(v ** 2)) for v in pd.values()] + [0.0])
    for (i, j) in pairs:
        r = pd[(i, j)] - pd[(i,)] - pd[(j,)]
        num = float(np.sum(r ** 2))
        den = float(np.sum(pd[(i, j)] ** 2))
        H2[(i, j)] = num / den if den > 1e-10 * scale else 0.0
        H2u[(i, j)] = num / nn
    return {"H2": H2, "H2_unnorm": H2u, "n": nn}


# ------------------------------------------------------------------------- finite-difference mixed
def mixed_partial_fd(f, X, pairs="all", h: float = 0.05, n: int = 500, seed: int = 0,
                     features=None) -> dict:
    """{pair: E[(d^2 f/dx_i dx_j)^2]} by central differences at n reference rows.

    Only meaningful for smooth f (piecewise-constant models such as trees give 0 or spikes; step-like
    ground truths such as sign() give 0 almost everywhere). Points may leave the data range by h.
    """
    X = np.asarray(X, float)
    m, d = X.shape
    rng = np.random.default_rng(seed)
    S = X[rng.choice(m, size=min(n, m), replace=False)]
    feats = list(range(d)) if features is None else sorted(map(int, features))
    if pairs == "all":
        pairs = list(itertools.combinations(feats, 2))
    pairs = [_canon(p) for p in pairs]
    blocks = []
    for (i, j) in pairs:
        for si, sj in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            Z = S.copy()
            Z[:, i] += si * h
            Z[:, j] += sj * h
            blocks.append(Z)
    vals = _eval_batched(f, blocks)
    out = {}
    for q, p in enumerate(pairs):
        fpp, fpm, fmp, fmm = vals[4 * q:4 * q + 4]
        D = (fpp - fpm - fmp + fmm) / (4 * h * h)
        out[p] = float(np.mean(D ** 2))
    return out


def ebm_pair_importance(ebm) -> dict:
    """{(i,j): importance} of the pair terms of a fitted interpret EBM (mean |score| on the logit scale)."""
    imps = ebm.term_importances()
    out = {}
    for feats, imp in zip(ebm.term_features_, imps):
        if len(feats) == 2:
            out[_canon(feats)] = float(imp)
    return out


# ------------------------------------------------------------------------------ recovery metrics
def _collapse(scores: dict, alias_map: dict | None) -> dict:
    if not alias_map:
        return scores
    out = {}
    for k, v in scores.items():
        kk = tuple(sorted({int(alias_map.get(i, i)) for i in k}))
        if len(kk) != len(k):
            continue  # became a self-pair (feature with its own copy)
        out[kk] = max(out.get(kk, -np.inf), v)
    return out


def _set_recovery(scores: dict, true_sets, order: int, d: int, true_strength: dict | None,
                  k: int | None, alias_map: dict | None, tol: float) -> dict:
    from scipy.stats import pearsonr, spearmanr
    from sklearn.metrics import average_precision_score, roc_auc_score
    scores = _collapse(_as_dict(scores, order) if order == 2 else {_canon(a): float(b) for a, b in scores.items()},
                       alias_map)
    universe = [i for i in range(d) if not (alias_map and i in alias_map)]
    cands = list(itertools.combinations(universe, order))
    true = {_canon(t) for t in true_sets}
    if not true <= set(cands):
        raise ValueError("true sets outside the candidate universe")
    s = np.array([scores.get(c, 0.0) for c in cands])
    s = np.where(np.isfinite(s), s, 0.0)
    yv = np.array([c in true for c in cands], int)
    kk = len(true) if k is None else int(k)
    order_idx = np.argsort(-s, kind="stable")
    sel = [i for i in order_idx[:kk] if s[i] > tol]
    tp = int(yv[sel].sum()) if sel else 0
    res = {"k": kk, "n_true": len(true), "n_candidates": len(cands), "n_selected": len(sel), "tp": tp,
           "chance_recall": kk / len(cands) if cands else None}  # E[recall@k] of a random ranking
    res["precision"] = tp / len(sel) if sel else (None if not true else 0.0)
    res["recall"] = tp / len(true) if true else None
    p, r = res["precision"], res["recall"]
    res["f1"] = (2 * p * r / (p + r) if (p and r) else 0.0) if (p is not None and r is not None) else None
    if 0 < yv.sum() < len(yv):
        res["auroc"] = float(roc_auc_score(yv, s))
        res["ap"] = float(average_precision_score(yv, s))
    else:
        res["auroc"] = res["ap"] = None
    if true_strength is not None:
        ts = {_canon(a): float(b) for a, b in true_strength.items()}
        tv = np.array([ts.get(c, 0.0) for c in cands])
        if np.ptp(s) > 0 and np.ptp(tv) > 0:
            res["spearman_all"] = float(spearmanr(s, tv).statistic)
            res["pearson_all"] = float(pearsonr(s, tv).statistic)
        else:
            res["spearman_all"] = res["pearson_all"] = None
        ti = [i for i, c in enumerate(cands) if c in true]
        if len(ti) >= 3 and np.ptp(s[ti]) > 0 and np.ptp(tv[ti]) > 0:
            res["spearman_true"] = float(spearmanr(s[ti], tv[ti]).statistic)
        else:
            res["spearman_true"] = None
    return res


def edge_recovery(scores, true_edges, d: int, true_strength: dict | None = None, k: int | None = None,
                  alias_map: dict | None = None, tol: float = 1e-12) -> dict:
    """Recovery of a pairwise interaction graph from estimated pair strengths.

    scores: {(i,j): strength} or symmetric (d,d) matrix (any attribution; larger = stronger).
    Top-k selection with k = |true_edges| by default; pairs with score <= tol are never selected
    (an additive model therefore recovers nothing). AUROC/AP are over all candidate pairs.
    alias_map {redundant_col: source_col} collapses redundant copies onto their source (lenient mode).
    """
    return _set_recovery(scores, true_edges, 2, d, true_strength, k, alias_map, tol)


def triple_recovery(scores: dict, true_triples, d: int, true_strength: dict | None = None,
                    k: int | None = None, alias_map: dict | None = None, tol: float = 1e-12) -> dict:
    return _set_recovery(scores, true_triples, 3, d, true_strength, k, alias_map, tol)


def share_error(est_shares: dict, true_shares: dict, cands) -> dict:
    """Mean / max absolute error between estimated and true variance shares over candidate sets."""
    e = np.array([abs(est_shares.get(_canon(c), 0.0) - true_shares.get(_canon(c), 0.0)) for c in cands])
    return {"mae": float(e.mean()), "max_abs": float(e.max())}
