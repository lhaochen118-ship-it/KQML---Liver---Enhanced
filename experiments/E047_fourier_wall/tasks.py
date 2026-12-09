"""E047 (X-7) — "Fourier-wall" target families on top of benchmarks.synthetic primitives (exploratory, synthetic).

Families (all d = 10, X ~ U[-1,1]^10 independent, classification, no label noise, no missingness):
  product_k{k}   eta = b + s * [ sqrt(0.3) * sum_{v in S} k^{-1/2} psi_v(x_v) + sqrt(0.7) * prod_{v in S} phi_v(x_v) ]
                 (rank-1 interaction on the hyperedge S, |S| = k)
  highrank_k{k}  same mains; interaction = unit-variance sum of M = 8 independent rank-1 products on the SAME S
                 (generic CP rank min(8, generic max rank of a 3x...x3 tensor): k=2 -> 3, k=3 -> 5, k>=4 -> 8 > 4)
  additive_k{k}  adversarial control: eta = b + s * sum_{v in S} k^{-1/2} psi_v(x_v)  (no interaction at all)
k in {2, 3, 4, 5}; S = random k-subset of the 10 columns (by seed); the other 10 - k features are irrelevant.
Every 1-D factor is a random direction in span{sin u, cos 2u, sin 2u}, u = (pi/2) x, normalised to mean 0 /
variance 1 under U[-1,1] exactly (sin u is odd; cos 2u, sin 2u integrate to 0). Hence (i) every product over
distinct independent variables is a pure functional-ANOVA component (Hoeffding), shares are exact (0.3 mains /
0.7 order-k); (ii) the target lies EXACTLY inside both the K = 2 Fourier twin class (u = (pi/2) x, the E043
basis) and the class of an L >= 2 re-uploading PQC whose light cone covers S (encoding init a = pi/2) — a
representability-fair stress test: any difference is statistical / optimisation, not expressivity.
s = signal_scale = 3.0 (as parity3 / xor_pairwise). Intercept 0 (signal mean 0 => prevalence ~ 0.5).

Reuse: generator.Term / GroundTruth / Task / _sample (data sampling, prefix-nested in n, separate RNG streams),
basis.composite_gl (exact normalisation), generator.soft_auroc (Bayes AUROC). benchmarks/ is NOT modified.
Determinism: structure RNG = generator._rng(seed, STRUCT, family); training sample data_seed = seed; the test sample
is a fresh 5000-row draw with data_seed = 100_000 + seed (as E040/E045). Split: E040 rule (20 % val, rng(seed)).
"""
from __future__ import annotations

import itertools
import sys
from collections import deque
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from benchmarks.synthetic.basis import composite_gl  # noqa: E402
from benchmarks.synthetic.generator import GroundTruth, Task, Term, _STRUCT, _rng, _sample, soft_auroc  # noqa: E402

D = 10
SIGNAL_SCALE = 3.0
MAIN_SHARE = 0.3
HIGHRANK_M = 8
KS = (2, 3, 4, 5)
KINDS = ("product", "highrank", "additive")
FAMILIES = [f"{kind}_k{k}" for kind in KINDS for k in KS]


def parse_family(name: str) -> tuple[str, int]:
    kind, k = name.rsplit("_k", 1)
    if kind not in KINDS or int(k) not in KS:
        raise KeyError(f"unknown E047 family {name!r}; available: {FAMILIES}")
    return kind, int(k)


# ------------------------------------------------------------------------------------------- 1-D factors
def _raw_basis(x):
    u = (np.pi / 2) * np.asarray(x, float)
    return np.stack([np.sin(u), np.cos(2 * u), np.sin(2 * u)], -1)


class TrigFactor:
    """phi(x) = alpha . [sin u, cos 2u, sin 2u] / sd, u = (pi/2) x; exactly mean 0, variance 1 under U[-1,1]."""

    def __init__(self, alpha):
        self.alpha = np.asarray(alpha, float)
        m = composite_gl(lambda x: _raw_basis(x) @ self.alpha) / 2.0
        m2 = composite_gl(lambda x: (_raw_basis(x) @ self.alpha) ** 2) / 2.0
        assert abs(m) < 1e-10, m
        self.scale = float(np.sqrt(m2))

    def __call__(self, x):
        return (_raw_basis(x) @ self.alpha) / self.scale

    def monotonicity(self) -> float:
        return 2.0 * composite_gl(lambda x: x * self(x)) / 2.0

    def describe(self) -> dict:
        return {"kind": "trig_u2", "alpha": [float(a) for a in self.alpha / self.scale]}


def inner(f, g) -> float:
    """E[f(X) g(X)], X ~ U[-1,1] (exact up to quadrature round-off for these trig polynomials)."""
    return composite_gl(lambda x: f(x) * g(x)) / 2.0


class SumOfProductsTerm:
    """Pure order-k component on `vars`: coef * c * sum_m prod_v phi_{m,v}(x_v), c normalising to variance 1."""

    def __init__(self, vars_, factor_sets, coef):
        self.vars, self.factor_sets, self.coef = tuple(vars_), factor_sets, float(coef)
        M = len(factor_sets)
        G = np.ones((M, M))
        for a, b in itertools.product(range(M), repeat=2):
            for v in range(len(self.vars)):
                G[a, b] *= inner(factor_sets[a][v], factor_sets[b][v])
        self.norm = 1.0 / float(np.sqrt(G.sum()))
        self.factors = factor_sets[0]  # GroundTruth.to_dict compatibility only (describe())

    @property
    def order(self) -> int:
        return len(self.vars)

    def __call__(self, X):
        out = np.zeros(X.shape[0])
        for fs in self.factor_sets:
            p = np.ones(X.shape[0])
            for v, phi in zip(self.vars, fs):
                p = p * phi(X[:, v])
            out += p
        return self.coef * self.norm * out


# ---------------------------------------------------------------------------------------------- tasks
def make_task(family: str, seed: int, n: int) -> Task:
    kind, k = parse_family(family)
    rng = _rng(seed, _STRUCT, family)
    S = tuple(sorted(int(v) for v in rng.choice(D, size=k, replace=False)))
    draw = lambda: TrigFactor(rng.standard_normal(3))  # noqa: E731
    mains = [draw() for _ in S]
    inter_sets = [[draw() for _ in S] for _ in range(1 if kind == "product" else HIGHRANK_M)]
    main_share = 1.0 if kind == "additive" else MAIN_SHARE
    terms = [Term(vars=(v,), factors=[f], coef=float(np.sqrt(main_share / k))) for v, f in zip(S, mains)]
    if kind == "product":
        terms.append(Term(vars=S, factors=inter_sets[0], coef=float(np.sqrt(1 - MAIN_SHARE))))
    elif kind == "highrank":
        terms.append(SumOfProductsTerm(S, inter_sets, np.sqrt(1 - MAIN_SHARE)))
    spec = {"family": family, "task": "classification", "n": int(n), "d": D, "kind": kind, "k": k,
            "signal_scale": SIGNAL_SCALE, "main_share": main_share, "highrank_M": HIGHRANK_M if kind == "highrank" else None,
            "noise": {"sd": 0.0, "logit_sd": 0.0, "label_flip": 0.0}, "missing": {"kind": "none", "rate": 0.0},
            "prevalence": None}
    roles = ["relevant" if j in S else "irrelevant" for j in range(D)]
    gt = GroundTruth(spec=spec, seed=int(seed), d=D, terms=terms, signal_scale=SIGNAL_SCALE, intercept=0.0,
                     feature_roles=roles, redundant_map={}, latent_corr=np.eye(D), psd_repaired=False)
    struct = {"n_base": D, "n_latent": D, "chol": np.eye(D), "red_src": [], "redundant_rho": 0.9,
              "pos": np.arange(D), "miss_cols": []}
    # reference sample: Bayes AUROC (noise-free labels => p_obs = p_clean) and realised prevalence
    ref = _sample(gt, struct, 100_000, 900_000 + int(seed))  # reference stream, disjoint from train/test seeds
    f = gt.f(ref.X_full)
    from scipy.special import expit
    p = expit(gt.intercept + f)
    gt.info.update(bayes_auroc=soft_auroc(f, p), prevalence_clean=float(p.mean()),
                   share_by_order={str(o): float(s) for o, s in sorted(gt.share_by_order().items())})
    s = _sample(gt, struct, int(n), int(seed))
    return Task(gt=gt, X=s.X, y=s.y, X_full=s.X_full, eta=s.eta, missing_mask=s.missing_mask, _struct=struct)


def setup(family: str, n: int, seed: int) -> dict:
    """Same contract as E040 run.setup (keys used by E043 fit: X, y, tr, va, test)."""
    task = make_task(family, seed, n)
    test = task.sample(5000, data_seed=100_000 + seed)
    X, y = np.nan_to_num(task.X), task.y.astype(int)
    rng = np.random.default_rng(seed)
    idx = rng.permutation(len(y))
    n_va = max(int(0.2 * len(y)), 10)
    va, tr = idx[:n_va], idx[n_va:]
    kind, k = parse_family(family)
    S = tuple(int(v) for v in task.gt.relevant)
    return dict(task=task, test=test, X=X, y=y, tr=tr, va=va, d=D, kind=kind, k=k, S=S,
                gt=dict(support=list(S), kind=kind, k=k, terms=[{"vars": list(t.vars), "order": t.order,
                                                                 "share": float(t.coef ** 2)} for t in task.gt.terms],
                        highrank_M=HIGHRANK_M if kind == "highrank" else None,
                        bayes_auroc=task.gt.info["bayes_auroc"], prevalence=task.gt.info["prevalence_clean"]))


# -------------------------------------------------------------------- topology covering S (I-17) + light cone
def star_cover(S, seed: int):
    """Star on S with a seed-chosen hub: S ⊆ B_G(hub, 1) (minimal-depth ball cover, k - 1 edges, no edge leaves S)."""
    S = list(S)
    hub = S[int(np.random.default_rng(20_000 + seed).integers(len(S)))]
    return hub, [tuple(sorted((hub, v))) for v in S if v != hub]


def ball(edges, q: int, r: int) -> set:
    adj = {}
    for a, b in edges:
        adj.setdefault(a, set()).add(b); adj.setdefault(b, set()).add(a)
    seen, dq = {q: 0}, deque([q])
    while dq:
        u = dq.popleft()
        if seen[u] == r:
            continue
        for v in adj.get(u, ()):
            if v not in seen:
                seen[v] = seen[u] + 1; dq.append(v)
    return set(seen)


def cone_groups(edges, d: int, L: int, max_order: int):
    """Reachable feature subsets (order 2..max_order) of a CZ re-uploading PQC with readout Rot: subsets of some
    graph ball B_G(q, L) (Cor N1 / Thm C, theory/CONJ2_MULTILAYER.md; same construction as E046)."""
    groups = set()
    for q in range(d):
        B = sorted(ball(edges, q, L))
        for m in range(2, max_order + 1):
            groups.update(itertools.combinations(B, m))
    return sorted(groups)


def structural_audit(S, edges, d: int, L: int) -> dict:
    groups = cone_groups(edges, d, L, max_order=d)
    S = tuple(sorted(S))
    covered = any(set(S) <= ball(edges, q, L) for q in range(d))
    outside = [g for g in groups if not set(g) <= set(S)]
    return dict(L=L, S_in_some_ball=bool(covered), n_reachable_groups=len(groups), n_groups_outside_S=len(outside))
