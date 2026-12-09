"""Synthetic tabular tasks with a known functional-ANOVA decomposition (P4.5).

Model (link scale):
    eta(x) = b + s * f~(x),   f~(x) = sum_t a_t * prod_{v in S_t} phi_{t,v}(x_v),   sum_t a_t^2 = 1
  * each phi is exactly mean-0 / variance-1 under the reference marginal U[-1,1] (see basis.py);
  * every variable set S_t appears at most once (one component per ANOVA set);
  * hence, under the *product* reference measure (independent U[-1,1] inputs), each term is a pure
    Hoeffding/functional-ANOVA component with variance a_t^2, components are mutually orthogonal and the
    variance share of term t is exactly a_t^2 (shares sum to 1 by construction).
  * regression:     y = b + s f~(x) + N(0, noise.sd^2)
  * classification: y ~ Bernoulli(sigmoid(b + s f~(x) + N(0, noise.logit_sd^2))), then labels flipped
                    with probability noise.label_flip; b solved so that the clean prevalence = `prevalence`.
Ground truth is defined on the LINK scale (logit for classification) and on COMPLETE inputs.

Inputs: latent Z ~ N(0, R) (R from `correlation`), X = 2*Phi(Z) - 1 (Gaussian copula -> exact U[-1,1]
marginals). With correlation, the analytic shares still describe f under the product-of-marginals
(interventional) measure; data-level (joint-distribution) diagnostics are reported in
`GroundTruth.joint_diagnostics` (non-zero component means / covariances, additive-R^2 of interaction
terms = how much of an interaction is not identifiable from on-manifold data).

Reproducibility: everything is a deterministic function of (family name, spec, seed[, data_seed]).
Structure (graph, factors, coefficients, permutation, correlation) uses `seed`; data uses `data_seed`
(default = seed) with separate RNG streams per quantity, so samples are prefix-nested in n.
"""
from __future__ import annotations

import copy
import itertools
import json
import zlib
from dataclasses import dataclass, field

import numpy as np
from scipy.optimize import brentq
from scipy.special import expit, ndtr

from .basis import Basis1D, draw_basis

DEFAULT_SPEC: dict = {
    "family": "custom",
    "task": "classification",           # 'classification' | 'regression'
    "n": 1000,
    "n_active": 8,                      # relevant feature slots (those used by f)
    "n_irrelevant": 0,                  # independent-of-y features (may be correlated with relevant ones)
    "n_redundant": 0,                   # noisy copies (latent corr `redundant_rho`) of relevant features
    "redundant_rho": 0.9,
    "main": "all",                      # 'all' | 'none' | int (first k slots) | list of slots
    "pairs": {"kind": "none"},          # see build_pairs
    "triples": {"kind": "none"},        # see build_triples
    "shares": None,                     # {'main','pair','triple'} variance budget (renormalised);
                                        # None -> {'main': 1}; a family's dict is replaced, not merged
    "alloc": {"kind": "equal"},         # within-order split: equal | dirichlet(alpha) | decay(ratio)
    "basis": {"main": "smooth", "pair": "low", "triple": "low"},
    "basis_opts": {"high_k": [3, 6], "spline_knots": 4, "poly_max_degree": 3},
    "signs": {"main": "random", "pair": "random", "triple": "random"},  # random | positive | negative
    "signal_scale": 2.0,                # sd of s*f~ on the link scale
    "intercept": 0.0,                   # used when prevalence is None
    "prevalence": None,                 # classification: target clean prevalence (sets intercept)
    "correlation": {"kind": "none", "rho": 0.0},  # none | equi | ar1 | block | interacting | pairs
    "noise": {"sd": 0.0, "logit_sd": 0.0, "label_flip": 0.0},
    "missing": {"kind": "none", "rate": 0.0, "features": "all", "mar_strength": 3.0},
    "permute": True,                    # random column order (avoid accidental index-topology matches)
    "n_ref": 100_000,                   # reference sample size for intercept / Bayes AUROC / diagnostics
}

_STRUCT, _DATA, _REF = 0, 1, 2


def _deep_update(base: dict, upd: dict) -> dict:
    out = copy.deepcopy(base)
    for k, v in (upd or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_update(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def resolve_spec(spec: dict | None) -> dict:
    s = _deep_update(DEFAULT_SPEC, spec or {})
    unknown = set(s) - set(DEFAULT_SPEC)
    if unknown:
        raise ValueError(f"unknown spec keys: {sorted(unknown)}")
    if s["task"] not in ("classification", "regression"):
        raise ValueError("task must be 'classification' or 'regression'")
    return s


def _rng(seed: int, tag: int, family: str) -> np.random.Generator:
    return np.random.default_rng(np.random.SeedSequence([int(seed), tag, zlib.crc32(family.encode())]))


# --------------------------------------------------------------------------------------------- graphs
def build_pairs(spec: dict, k: int, rng: np.random.Generator) -> list[tuple[int, int]]:
    """Pair graph over slots 0..k-1 (before column permutation)."""
    kind = spec.get("kind", "none")
    m = int(spec.get("n_nodes", k))
    if m > k:
        raise ValueError("pairs.n_nodes > n_active")
    if kind == "none":
        e = []
    elif kind == "explicit":
        e = [tuple(sorted(map(int, p))) for p in spec["edges"]]
    elif kind == "chain":
        e = [(i, i + 1) for i in range(m - 1)]
    elif kind == "ring":
        e = [(i, i + 1) for i in range(m - 1)] + ([(0, m - 1)] if m > 2 else [])
    elif kind == "star":
        e = [(0, i) for i in range(1, m)]
    elif kind in ("clique", "dense"):
        e = list(itertools.combinations(range(m), 2))
    elif kind == "disjoint":
        ne = int(spec.get("n_edges", m // 2))
        if 2 * ne > m:
            raise ValueError("disjoint pairs need 2*n_edges <= n_nodes")
        e = [(2 * i, 2 * i + 1) for i in range(ne)]
    elif kind == "random":
        allp = list(itertools.combinations(range(m), 2))
        ne = int(spec["n_edges"])
        idx = rng.choice(len(allp), size=ne, replace=False)
        e = [allp[i] for i in sorted(idx)]
    else:
        raise ValueError(f"unknown pairs.kind {kind!r}")
    if len(set(e)) != len(e) or any(i == j for i, j in e) or any(max(p) >= k for p in e):
        raise ValueError(f"invalid edge list {e}")
    return e


def build_triples(spec: dict, k: int, rng: np.random.Generator) -> list[tuple[int, int, int]]:
    kind = spec.get("kind", "none")
    m = int(spec.get("n_nodes", k))
    if kind == "none":
        t = []
    elif kind == "explicit":
        t = [tuple(sorted(map(int, p))) for p in spec["triples"]]
    elif kind == "chain":  # (0,1,2),(2,3,4),...
        nt = int(spec.get("n_triples", (m - 1) // 2))
        t = [(2 * i, 2 * i + 1, 2 * i + 2) for i in range(nt)]
    elif kind == "disjoint":
        nt = int(spec.get("n_triples", m // 3))
        t = [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(nt)]
    elif kind == "random":
        allt = list(itertools.combinations(range(m), 3))
        idx = rng.choice(len(allt), size=int(spec["n_triples"]), replace=False)
        t = [allt[i] for i in sorted(idx)]
    else:
        raise ValueError(f"unknown triples.kind {kind!r}")
    if len(set(t)) != len(t) or any(len(set(x)) != 3 for x in t) or any(max(x) >= k for x in t):
        raise ValueError(f"invalid triple list {t}")
    return t


# ---------------------------------------------------------------------------------------- correlation
def _nearest_corr(R: np.ndarray, eps: float = 1e-6) -> tuple[np.ndarray, bool]:
    w, V = np.linalg.eigh((R + R.T) / 2)
    if w.min() >= eps:
        return R, False
    w = np.clip(w, eps, None)
    R2 = V @ np.diag(w) @ V.T
    dd = np.sqrt(np.diag(R2))
    return R2 / np.outer(dd, dd), True


def build_latent_corr(spec: dict, n_base: int, edges, triples) -> tuple[np.ndarray, bool]:
    kind, rho = spec.get("kind", "none"), float(spec.get("rho", 0.0))
    R = np.eye(n_base)
    if kind == "none":
        pass
    elif kind == "equi":
        R = np.full((n_base, n_base), rho)
        np.fill_diagonal(R, 1.0)
    elif kind == "ar1":
        i = np.arange(n_base)
        R = rho ** np.abs(i[:, None] - i[None, :])
    elif kind == "block":
        b = int(spec.get("block_size", 4))
        for s in range(0, n_base, b):
            R[s:s + b, s:s + b] = rho
        np.fill_diagonal(R, 1.0)
    elif kind in ("interacting", "pairs"):
        plist = list(edges) + [p for t in triples for p in itertools.combinations(t, 2)] \
            if kind == "interacting" else [tuple(p[:2]) for p in spec["pairs"]]
        vals = [rho] * len(plist) if kind == "interacting" else [float(p[2]) for p in spec["pairs"]]
        for (i, j), v in zip(plist, vals):
            R[i, j] = R[j, i] = v
    else:
        raise ValueError(f"unknown correlation.kind {kind!r}")
    return _nearest_corr(R)


# ------------------------------------------------------------------------------------------- objects
@dataclass
class Term:
    vars: tuple            # output column indices (sorted)
    factors: list          # Basis1D per variable (same order as vars)
    coef: float            # a_t (signed), sum a_t^2 = 1

    @property
    def order(self) -> int:
        return len(self.vars)

    def __call__(self, X: np.ndarray) -> np.ndarray:
        out = np.full(X.shape[0], self.coef)
        for v, phi in zip(self.vars, self.factors):
            out = out * phi(X[:, v])
        return out


@dataclass
class GroundTruth:
    spec: dict
    seed: int
    d: int
    terms: list
    signal_scale: float
    intercept: float
    feature_roles: list                      # 'relevant' | 'irrelevant' | 'redundant'
    redundant_map: dict                      # redundant column -> source relevant column
    latent_corr: np.ndarray                  # latent Gaussian correlation (output column order)
    psd_repaired: bool
    info: dict = field(default_factory=dict)  # prevalence, Bayes AUROC, synergy, joint diagnostics ...

    # ---- functions (noise-free, complete inputs)
    def f(self, X: np.ndarray) -> np.ndarray:
        """Signal s*f~(X) on the link scale, without intercept."""
        X = np.asarray(X, float)
        out = np.zeros(X.shape[0])
        for t in self.terms:
            out += t(X)
        return self.signal_scale * out

    def link(self, X: np.ndarray) -> np.ndarray:
        return self.intercept + self.f(X)

    def proba(self, X: np.ndarray) -> np.ndarray:
        return expit(self.link(X))

    def term_values(self, X: np.ndarray) -> np.ndarray:
        """(n, n_terms) matrix of s * term_t(X) (link-scale components)."""
        return self.signal_scale * np.column_stack([t(X) for t in self.terms]) if self.terms \
            else np.zeros((len(X), 0))

    # ---- structure
    @property
    def shares(self) -> list:
        return [t.coef ** 2 for t in self.terms]  # exact, sum to 1

    def share_by_order(self) -> dict:
        out = {}
        for t in self.terms:
            out[t.order] = out.get(t.order, 0.0) + t.coef ** 2
        return out

    @property
    def relevant(self) -> list:
        return sorted({v for t in self.terms for v in t.vars})

    @property
    def edges_pure(self) -> list:
        """Pairs with a pure 2nd-order ANOVA component (targets of H-statistic / EBM pair terms)."""
        return sorted(t.vars for t in self.terms if t.order == 2)

    @property
    def edges_superset(self) -> list:
        """2-section of all terms of order >= 2 (targets of the total-interaction / superset index)."""
        s = set()
        for t in self.terms:
            if t.order >= 2:
                s.update(itertools.combinations(t.vars, 2))
        return sorted(s)

    @property
    def hyperedges(self) -> list:
        return sorted(t.vars for t in self.terms if t.order >= 3)

    def pair_strength(self, kind: str = "superset") -> dict:
        """{(i,j): variance share}. 'pure' = share of the 2nd-order term; 'superset' = sum of shares
        of all terms containing {i,j} (= true total interaction index / Var(f))."""
        out = {}
        for t in self.terms:
            if kind == "pure" and t.order == 2:
                out[t.vars] = out.get(t.vars, 0.0) + t.coef ** 2
            elif kind == "superset" and t.order >= 2:
                for p in itertools.combinations(t.vars, 2):
                    out[p] = out.get(p, 0.0) + t.coef ** 2
        return out

    def triple_strength(self) -> dict:
        out = {}
        for t in self.terms:
            if t.order >= 3:
                for p in itertools.combinations(t.vars, 3):
                    out[p] = out.get(p, 0.0) + t.coef ** 2
        return out

    def to_dict(self) -> dict:
        def key(p):
            return "-".join(map(str, p))
        return {
            "family": self.spec["family"], "seed": self.seed, "d": self.d, "task": self.spec["task"],
            "signal_scale": self.signal_scale, "intercept": self.intercept,
            "terms": [{"vars": list(t.vars), "order": t.order, "coef": t.coef, "share": t.coef ** 2,
                       "factors": [phi.describe() for phi in t.factors]} for t in self.terms],
            "share_by_order": {str(k): v for k, v in sorted(self.share_by_order().items())},
            "relevant": self.relevant, "feature_roles": self.feature_roles,
            "redundant_map": {str(k): v for k, v in self.redundant_map.items()},
            "edges_pure": [list(e) for e in self.edges_pure],
            "edges_superset": [list(e) for e in self.edges_superset],
            "hyperedges": [list(e) for e in self.hyperedges],
            "pair_strength_pure": {key(k): v for k, v in self.pair_strength("pure").items()},
            "pair_strength_superset": {key(k): v for k, v in self.pair_strength("superset").items()},
            "latent_corr_max_offdiag": float(np.max(np.abs(self.latent_corr - np.eye(self.d)))) if self.d > 1 else 0.0,
            "psd_repaired": self.psd_repaired,
            "info": self.info, "spec": self.spec,
        }

    def to_json(self, **kw) -> str:
        return json.dumps(self.to_dict(), default=_json_default, **kw)


def _json_default(o):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, tuple):
        return list(o)
    raise TypeError(type(o))


@dataclass
class Sample:
    X: np.ndarray          # observed features (NaN where missing)
    y: np.ndarray
    X_full: np.ndarray     # complete features (ground truth is defined on these)
    eta: np.ndarray        # noise-free link value b + s f~(X_full)
    missing_mask: np.ndarray


@dataclass
class Task:
    gt: GroundTruth
    X: np.ndarray
    y: np.ndarray
    X_full: np.ndarray
    eta: np.ndarray
    missing_mask: np.ndarray
    _struct: dict = field(repr=False, default_factory=dict)

    @property
    def spec(self) -> dict:
        return self.gt.spec

    def sample(self, n: int, data_seed: int) -> Sample:
        """Fresh i.i.d. sample from the same task structure (e.g. a large test set)."""
        return _sample(self.gt, self._struct, n, data_seed)

    def sample_X(self, n: int, data_seed: int) -> np.ndarray:
        return _sample_X(self._struct, n, _rng(data_seed, _DATA, self.gt.spec["family"]))


# ------------------------------------------------------------------------------------------ sampling
def _sample_X(struct: dict, n: int, rng_data: np.random.Generator) -> np.ndarray:
    streams = rng_data.spawn(5)  # X, y, logit-noise, flips, missing
    E = streams[0].standard_normal((n, struct["n_latent"]))
    return _latent_to_X(struct, E)


def _latent_to_X(struct: dict, E: np.ndarray) -> np.ndarray:
    nb = struct["n_base"]
    Zb = E[:, :nb] @ struct["chol"].T
    Zs = [Zb]
    if struct["red_src"]:
        rr = struct["redundant_rho"]
        Zr = rr * Zb[:, struct["red_src"]] + np.sqrt(1 - rr ** 2) * E[:, nb:]
        Zs.append(Zr)
    Z = np.concatenate(Zs, axis=1)
    X = np.empty_like(Z)
    X[:, struct["pos"]] = 2.0 * ndtr(Z) - 1.0  # internal column i -> output column pos[i]
    return X


def _sample(gt: GroundTruth, struct: dict, n: int, data_seed: int) -> Sample:
    spec = gt.spec
    streams = _rng(data_seed, _DATA, spec["family"]).spawn(5)
    E = streams[0].standard_normal((n, struct["n_latent"]))
    X_full = _latent_to_X(struct, E)
    eta = gt.link(X_full)
    nz = spec["noise"]
    if spec["task"] == "regression":
        y = eta + float(nz.get("sd", 0.0)) * streams[2].standard_normal(n)
    else:
        e = eta + float(nz.get("logit_sd", 0.0)) * streams[2].standard_normal(n)
        y = (streams[1].random(n) < expit(e)).astype(int)
        q = float(nz.get("label_flip", 0.0))
        flip = streams[3].random(n) < q
        y = np.where(flip, 1 - y, y)
    mask = _missing_mask(spec["missing"], struct, X_full, streams[4])
    X = X_full.copy()
    X[mask] = np.nan
    return Sample(X=X, y=y, X_full=X_full, eta=eta, missing_mask=mask)


def _missing_mask(ms: dict, struct: dict, X_full: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    n, d = X_full.shape
    kind, rate = ms.get("kind", "none"), float(ms.get("rate", 0.0))
    U = rng.random((n, d))
    mask = np.zeros((n, d), bool)
    if kind == "none" or rate <= 0:
        return mask
    cols = struct["miss_cols"]
    if kind == "mcar":
        mask[:, cols] = U[:, cols] < rate
    elif kind == "mar":  # P(miss_ij) = sigmoid(alpha + beta * x_i,driver); driver always observed
        drv, beta = struct["mar_driver"], float(ms.get("mar_strength", 3.0))
        alpha = struct["mar_alpha"]
        p = expit(alpha + beta * X_full[:, drv])
        mask[:, cols] = U[:, cols] < p[:, None]
    else:
        raise ValueError(f"unknown missing.kind {kind!r}")
    return mask


# ----------------------------------------------------------------------------------------- generate
def generate(spec: dict | None = None, seed: int = 0, data_seed: int | None = None) -> Task:
    """Build a task from a spec (see DEFAULT_SPEC) and a seed. Deterministic."""
    spec = resolve_spec(spec)
    fam = spec["family"]
    rng = _rng(seed, _STRUCT, fam)
    k = int(spec["n_active"])
    n_irr, n_red = int(spec["n_irrelevant"]), int(spec["n_redundant"])

    # 1) structure in slot space ------------------------------------------------------------------
    edges = build_pairs(spec["pairs"], k, rng)
    triples = build_triples(spec["triples"], k, rng)
    m = spec["main"]
    mains = list(range(k)) if m == "all" else [] if m == "none" else list(range(int(m))) \
        if isinstance(m, (int, np.integer)) else sorted(map(int, m))
    used = set(mains) | {v for e in edges for v in e} | {v for t in triples for v in t}
    if used != set(range(k)):
        raise ValueError(f"n_active={k} but slots used by terms are {sorted(used)}; "
                         "every active slot must appear in at least one term")
    groups = {"main": [(v,) for v in mains], "pair": edges, "triple": triples}
    sh = spec["shares"] if spec["shares"] is not None else {"main": 1.0}
    shares = {o: float(sh.get(o, 0.0)) for o in groups}
    for o in groups:
        if groups[o] and shares[o] <= 0:
            raise ValueError(f"order {o!r} has terms but zero variance share")
        if not groups[o] and shares[o] > 0:
            raise ValueError(f"order {o!r} has a positive share but no terms")
    tot = sum(shares.values())
    shares = {o: v / tot for o, v in shares.items()}

    slot_terms = []  # (slot vars, coef, factors)
    for o in ("main", "pair", "triple"):
        sets = groups[o]
        if not sets:
            continue
        w = _alloc(spec["alloc"], len(sets), rng) * shares[o]
        sign_pol = spec["signs"].get(o, "random")
        for vars_, wi in zip(sets, w):
            sgn = {"positive": 1.0, "negative": -1.0}.get(sign_pol)
            if sgn is None:
                sgn = 1.0 if rng.random() < 0.5 else -1.0
            facs = [draw_basis(spec["basis"][o], rng, spec["basis_opts"]) for _ in vars_]
            slot_terms.append((tuple(vars_), sgn * np.sqrt(wi), facs))

    # 2) features: base = active + irrelevant; redundant copies appended ---------------------------
    n_base = k + n_irr
    Rb, repaired = build_latent_corr(spec["correlation"], n_base, edges, triples)
    red_src = [int(v) for v in rng.choice(k, size=n_red, replace=n_red > k)] if n_red else []
    d = n_base + n_red
    pos = rng.permutation(d) if spec["permute"] else np.arange(d)
    rr = float(spec["redundant_rho"])
    R = np.eye(d)
    R[:n_base, :n_base] = Rb
    for a, s in enumerate(red_src):
        R[n_base + a, :n_base] = R[:n_base, n_base + a] = rr * Rb[s]
        for b2, s2 in enumerate(red_src):
            if a != b2:
                R[n_base + a, n_base + b2] = rr * rr * Rb[s, s2]
    R_out = np.empty_like(R)
    R_out[np.ix_(pos, pos)] = R

    terms = [Term(vars=tuple(sorted(int(pos[v]) for v in vs)),
                  factors=[f for _, f in sorted(zip([int(pos[v]) for v in vs], fs), key=lambda z: z[0])],
                  coef=float(c)) for vs, c, fs in slot_terms]
    roles = [""] * d
    for i in range(d):
        roles[int(pos[i])] = "relevant" if i < k else ("irrelevant" if i < n_base else "redundant")
    red_map = {int(pos[n_base + a]): int(pos[s]) for a, s in enumerate(red_src)}

    # missingness configuration (structure-level, deterministic)
    ms = spec["missing"]
    if ms.get("features", "all") == "all":
        miss_cols = list(range(d))
    elif ms["features"] == "relevant":
        miss_cols = sorted(int(pos[i]) for i in range(k))
    else:
        miss_cols = sorted(map(int, ms["features"]))
    struct = {"n_base": n_base, "n_latent": d, "chol": np.linalg.cholesky(Rb), "red_src": red_src,
              "redundant_rho": rr, "pos": pos, "miss_cols": miss_cols}
    if ms.get("kind") == "mar":
        drv = int(pos[0])  # first active slot drives missingness and is always observed
        struct["mar_driver"] = drv
        struct["miss_cols"] = [c for c in miss_cols if c != drv]
        beta, rate = float(ms.get("mar_strength", 3.0)), float(ms["rate"])
        xg = np.linspace(-1, 1, 2001)  # driver ~ U[-1,1]
        struct["mar_alpha"] = brentq(lambda a: expit(a + beta * xg).mean() - rate, -30, 30)

    gt = GroundTruth(spec=spec, seed=int(seed), d=d, terms=terms, signal_scale=float(spec["signal_scale"]),
                     intercept=float(spec["intercept"]), feature_roles=roles, redundant_map=red_map,
                     latent_corr=R_out, psd_repaired=repaired)

    # 3) reference-sample quantities (fixed reference stream) ---------------------------------------
    ref_rng = _rng(seed, _REF, fam)
    Xr = _latent_to_X(struct, ref_rng.standard_normal((int(spec["n_ref"]), d)))
    _calibrate_and_describe(gt, Xr, ref_rng)

    s = _sample(gt, struct, int(spec["n"]), seed if data_seed is None else data_seed)
    return Task(gt=gt, X=s.X, y=s.y, X_full=s.X_full, eta=s.eta, missing_mask=s.missing_mask, _struct=struct)


def _alloc(al: dict, m: int, rng: np.random.Generator) -> np.ndarray:
    kind = al.get("kind", "equal")
    if kind == "equal":
        w = np.ones(m)
    elif kind == "dirichlet":
        w = rng.dirichlet(np.full(m, float(al.get("alpha", 1.0))))
    elif kind == "decay":
        w = float(al.get("ratio", 0.7)) ** np.arange(m)
    else:
        raise ValueError(f"unknown alloc.kind {kind!r}")
    return w / w.sum()


def soft_auroc(score: np.ndarray, p: np.ndarray) -> float:
    """Expected AUROC of `score` when labels ~ Bernoulli(p) independently."""
    from sklearn.metrics import roc_auc_score
    s2 = np.concatenate([score, score])
    yy = np.concatenate([np.ones_like(p), np.zeros_like(p)])
    w = np.concatenate([p, 1 - p])
    return float(roc_auc_score(yy, s2, sample_weight=w))


def _calibrate_and_describe(gt: GroundTruth, Xr: np.ndarray, ref_rng: np.random.Generator) -> None:
    spec, info = gt.spec, gt.info
    f = gt.f(Xr)
    comps = gt.term_values(Xr)
    if spec["task"] == "classification":
        lsd = float(spec["noise"].get("logit_sd", 0.0))
        eps = lsd * ref_rng.standard_normal(len(f)) if lsd > 0 else 0.0
        if spec["prevalence"] is not None:
            pi = float(spec["prevalence"])
            gt.intercept = float(brentq(lambda b: expit(b + f + eps).mean() - pi, -60, 60))
        p_clean = expit(gt.intercept + f + eps)
        q = float(spec["noise"].get("label_flip", 0.0))
        p_obs = p_clean * (1 - q) + (1 - p_clean) * q
        info["prevalence_clean"] = float(p_clean.mean())
        info["prevalence_observed"] = float(p_obs.mean())
        info["bayes_auroc"] = soft_auroc(f, p_obs)
        main_idx = [i for i, t in enumerate(gt.terms) if t.order == 1]
        main_part = comps[:, main_idx].sum(axis=1) if main_idx else np.zeros(len(f))
        # AUROC of the main-effect (additive) projection of the logit: heuristic headroom for additive models
        info["main_effect_projection_auroc"] = soft_auroc(main_part, p_obs) if main_idx else 0.5
    else:
        sd = float(spec["noise"].get("sd", 0.0))
        info["snr"] = float(gt.signal_scale ** 2 / sd ** 2) if sd > 0 else float("inf")
        info["bayes_r2"] = float(gt.signal_scale ** 2 / (gt.signal_scale ** 2 + sd ** 2))
        info["main_effect_projection_r2"] = float(gt.share_by_order().get(1, 0.0) * info["bayes_r2"])
    # synergy (+) / antagonism (-) of every true pure pair, analytic: a * m(phi_i) * m(phi_j) and the
    # normalised version rho_syn = E[Delta*s]/sqrt(E[Delta^2]) with E[Delta^2] = 4 a^2 (unit factors)
    syn = {}
    for t in gt.terms:
        if t.order == 2:
            mi, mj = t.factors[0].monotonicity(), t.factors[1].monotonicity()
            si = t.coef * mi * mj
            syn["-".join(map(str, t.vars))] = {"signed_index": gt.signal_scale * si,
                                               "rho_syn": float(si / (2 * abs(t.coef)))}
    info["pair_synergy"] = syn
    # joint (data-distribution) diagnostics: only differ from the analytic values under correlation
    info["joint_diagnostics"] = _joint_diagnostics(gt, Xr[:20000], comps[:20000], f[:20000])


def _joint_diagnostics(gt: GroundTruth, X: np.ndarray, comps: np.ndarray, f: np.ndarray) -> dict:
    from sklearn.preprocessing import SplineTransformer
    if comps.shape[1] == 0:
        return {}
    var_f = float(f.var())
    out = {"var_f_joint_over_s2": var_f / gt.signal_scale ** 2,
           "sum_component_var_over_var_f": float(comps.var(axis=0).sum() / var_f) if var_f > 0 else None,
           "max_abs_component_corr": float(np.max(np.abs(np.corrcoef(comps.T) - np.eye(comps.shape[1]))))
           if comps.shape[1] > 1 else 0.0,
           "terms": []}
    for i, t in enumerate(gt.terms):
        c = comps[:, i]
        row = {"vars": list(t.vars), "mean_over_sd": float(c.mean() / (c.std() + 1e-300))}
        if t.order >= 2:
            # R^2 of the best additive (spline) function of the term's own variables, under the joint
            # distribution: 0 under independence (pure component); large -> interaction is (partly)
            # indistinguishable from main effects on-manifold.
            Zs = SplineTransformer(n_knots=8, degree=3).fit_transform(X[:, list(t.vars)])
            Zs = np.column_stack([np.ones(len(Zs)), Zs - Zs.mean(axis=0)])
            beta = np.linalg.solve(Zs.T @ Zs + 1e-8 * np.eye(Zs.shape[1]), Zs.T @ c)
            r2 = 1.0 - np.mean((c - Zs @ beta) ** 2) / c.var()
            row["additive_r2_joint"] = float(r2)
        out["terms"].append(row)
    return out
