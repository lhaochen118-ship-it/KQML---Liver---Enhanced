"""P4.5 — Synthetic tabular classification tasks with known functional-ANOVA structure.

Generative model
  Z ~ N(0, Σ), Σ_ij = rho^|i-j| (Toeplitz);  X = 2 Φ(Z) − 1  (each feature Uniform[−1, 1]; Gaussian copula).
  η(x) = b + s · Σ_t w_t f_t(x_{S_t}) / sd_t,   p(x) = σ(η(x)),   y ~ Bernoulli(p), optional label flips.
Each term f_t is a product of *centred* univariate factors φ(x_j) (E[φ(X_j)] = 0 under Uniform[−1,1]):
  linear x, quad x² − 1/3, sin(kπx) (k integer), step sign(x), cos(kπx) (k integer, centred).
With rho = 0 the features are independent and a product of centred factors over a set S is exactly the
functional-ANOVA component for S (all lower-order projections vanish), so the ground-truth decomposition is
identifiable: variance share of term t = w_t² / Σ w². With rho > 0 the components are no longer orthogonal
(generalised ANOVA, Hooker 2007 [UNVERIFIED citation]); `variance_shares` then reports Monte-Carlo shares
and `identifiable=False`.
Scale s is set so that the *Bayes* AUROC (of the true p) hits a target; bias b sets the prevalence.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field

import numpy as np
from scipy.special import expit
from scipy.stats import norm
from sklearn.metrics import roc_auc_score

FACTORS = {
    "linear": lambda x, k: x,
    "quad": lambda x, k: x ** 2 - 1.0 / 3.0,
    "sin": lambda x, k: np.sin(k * np.pi * x),
    "cos": lambda x, k: np.cos(k * np.pi * x),  # mean 0 for integer k >= 1 on [-1, 1]
    "step": lambda x, k: np.sign(x),
}


@dataclass
class Term:
    vars: tuple[int, ...]
    factors: tuple[str, ...]          # one factor name per variable
    weight: float = 1.0
    freq: tuple[int, ...] = ()        # k per variable for sin/cos (default 1)

    @property
    def order(self) -> int:
        return len(self.vars)

    def __call__(self, X: np.ndarray) -> np.ndarray:
        out = np.ones(len(X))
        ks = self.freq or (1,) * self.order
        for j, f, k in zip(self.vars, self.factors, ks):
            out = out * FACTORS[f](X[:, j], k)
        return out


@dataclass
class TaskSpec:
    name: str
    d: int
    terms: list[Term]
    rho: float = 0.0
    prevalence: float = 0.5
    bayes_auroc: float = 0.85
    label_noise: float = 0.0
    notes: str = ""
    # calibrated at construction
    scale: float = field(default=np.nan)
    bias: float = field(default=np.nan)
    term_sd: list[float] = field(default_factory=list)

    def to_dict(self) -> dict:
        d = asdict(self)
        d["terms"] = [asdict(t) for t in self.terms]
        return d


def sample_X(n: int, d: int, rho: float, rng: np.random.Generator) -> np.ndarray:
    if rho == 0:
        return rng.uniform(-1, 1, size=(n, d))
    idx = np.arange(d)
    cov = rho ** np.abs(idx[:, None] - idx[None, :])
    Z = rng.multivariate_normal(np.zeros(d), cov, size=n)
    return 2 * norm.cdf(Z) - 1


def _raw_eta(spec: TaskSpec, X: np.ndarray) -> np.ndarray:
    return sum(t.weight * t(X) / sd for t, sd in zip(spec.terms, spec.term_sd))


def calibrate(spec: TaskSpec, n_ref: int = 200_000, seed: int = 12345) -> TaskSpec:
    """Set term_sd (unit-variance terms), scale (Bayes AUROC target) and bias (prevalence) on a reference sample."""
    rng = np.random.default_rng(seed)
    X = sample_X(n_ref, spec.d, spec.rho, rng)
    spec.term_sd = [float(np.std(t(X))) or 1.0 for t in spec.terms]
    g = _raw_eta(spec, X)
    g = (g - g.mean()) / g.std()
    u = rng.uniform(size=n_ref)

    def stats_for(s):
        lo, hi = -20.0, 20.0  # bias by bisection for prevalence
        for _ in range(60):
            b = (lo + hi) / 2
            if expit(b + s * g).mean() < spec.prevalence:
                lo = b
            else:
                hi = b
        p = expit(b + s * g)
        y = (u < p).astype(int)
        return b, roc_auc_score(y, p)

    lo, hi = 0.0, 30.0
    for _ in range(40):  # Bayes AUROC is increasing in s
        s = (lo + hi) / 2
        _, a = stats_for(s)
        if a < spec.bayes_auroc:
            lo = s
        else:
            hi = s
    s = (lo + hi) / 2
    b, _ = stats_for(s)
    # fold the standardisation of g into scale/bias
    g_raw = _raw_eta(spec, X)
    spec.scale = float(s / g_raw.std())
    spec.bias = float(b - s * g_raw.mean() / g_raw.std())
    return spec


def generate(spec: TaskSpec, n: int, seed: int) -> dict:
    if np.isnan(spec.scale):
        calibrate(spec)
    rng = np.random.default_rng(seed)
    X = sample_X(n, spec.d, spec.rho, rng)
    eta = spec.bias + spec.scale * _raw_eta(spec, X)
    p = expit(eta)
    y = (rng.uniform(size=n) < p).astype(int)
    if spec.label_noise > 0:
        flip = rng.uniform(size=n) < spec.label_noise
        y = np.where(flip, 1 - y, y)
    return {"X": X, "y": y, "p": p, "eta": eta}


def variance_shares(spec: TaskSpec, n_mc: int = 100_000, seed: int = 7) -> dict:
    """Share of Var(η − b) per term (exact under rho = 0; Monte-Carlo and non-orthogonal otherwise)."""
    rng = np.random.default_rng(seed)
    X = sample_X(n_mc, spec.d, spec.rho, rng)
    comps = np.stack([t.weight * t(X) / sd for t, sd in zip(spec.terms, spec.term_sd)], 1)
    tot = comps.sum(1).var()
    shares = {f"{t.order}:{t.vars}": float(comps[:, i].var() / tot) for i, t in enumerate(spec.terms)}
    by_order = {}
    for t, (k, v) in zip(spec.terms, shares.items()):
        by_order[t.order] = by_order.get(t.order, 0.0) + v
    return {"per_term": shares, "by_order": by_order, "sum_of_shares": float(sum(shares.values())),
            "identifiable": spec.rho == 0}


def regimes(d: int = 10) -> dict[str, TaskSpec]:
    """Named regimes of the suite (P4.5). Variables beyond those used are irrelevant features."""
    T = Term
    R = {
        "additive": TaskSpec("additive", d, [T((0,), ("linear",)), T((1,), ("sin",)), T((2,), ("quad",)),
                                             T((3,), ("step",))], notes="main effects only"),
        "pair_sparse": TaskSpec("pair_sparse", d, [T((0,), ("linear",)), T((1,), ("sin",)),
                                                   T((0, 1), ("linear", "linear"), 1.0),
                                                   T((2, 3), ("sin", "linear"), 1.0)],
                                notes="2 main + 2 pairwise (50% interaction variance)"),
        "pair_dense": TaskSpec("pair_dense", d, [T((i,), ("linear",), 0.5) for i in range(4)]
                               + [T((i, j), ("linear", "linear"), 0.5) for i in range(4) for j in range(i + 1, 4)],
                               notes="all 6 pairs among 4 features"),
        "triple": TaskSpec("triple", d, [T((0,), ("linear",)), T((0, 1, 2), ("linear", "linear", "linear"), 1.5)],
                           notes="third-order term dominates"),
        "xor_pure": TaskSpec("xor_pure", d, [T((0, 1), ("step", "step"))],
                             notes="pure interaction, zero main effects: adversarial for additive models"),
        "high_freq": TaskSpec("high_freq", d, [T((0,), ("sin",), 1.0, (3,)), T((1,), ("sin",), 1.0, (4,)),
                                               T((0, 1), ("sin", "sin"), 1.0, (2, 2))],
                              notes="high-frequency main + interaction (spectral-bias probe)"),
        "tree_friendly": TaskSpec("tree_friendly", d, [T((0,), ("step",)), T((1, 2), ("step", "step")),
                                                       T((3,), ("step",))],
                                  notes="axis-aligned steps: favours trees (adversarial for smooth models)"),
    }
    return R
