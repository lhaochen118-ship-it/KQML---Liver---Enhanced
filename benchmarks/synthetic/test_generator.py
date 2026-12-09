"""Unit tests: ground-truth ANOVA correctness, determinism, data-generating controls."""
import itertools

import numpy as np
import pytest
from scipy import integrate
from scipy.stats import qmc, spearmanr

from benchmarks.synthetic import metrics as M
from benchmarks.synthetic.basis import POOLS, Basis1D, draw_basis
from benchmarks.synthetic.families import FAMILIES, make_task
from benchmarks.synthetic.generator import build_pairs, generate

ALL = sorted(FAMILIES)
INDEP = [f for f in ALL if FAMILIES[f].params.get("correlation", {}).get("kind", "none") == "none"]


def _breaks(phi):
    if phi.kind in ("step", "sigmoid"):
        return [phi.params["c"]]
    if phi.kind in ("sign", "abs"):
        return [0.0]
    if phi.kind == "spline":
        t = np.asarray(phi.params["knots"])
        return list(t[(t > -1) & (t < 1)])
    if phi.kind == "fourier":
        return list(np.linspace(-1, 1, 2 * phi.params["k"] + 1)[1:-1])
    return []


# ------------------------------------------------------------------------------------------ basis
@pytest.mark.parametrize("pool", POOLS)
def test_basis_centred_unit_variance_independent_quadrature(pool):
    rng = np.random.default_rng(123)
    for _ in range(6):
        phi = draw_basis(pool, rng, {"high_k": (3, 6), "spline_knots": 5})
        pts = _breaks(phi)
        m = integrate.quad(lambda x: phi(np.array([x]))[0], -1, 1, points=pts or None, limit=400)[0] / 2
        v = integrate.quad(lambda x: phi(np.array([x]))[0] ** 2, -1, 1, points=pts or None, limit=400)[0] / 2
        assert abs(m) < 1e-8, (pool, phi.describe(), m)
        assert abs(v - 1) < 1e-7, (pool, phi.describe(), v)


def test_monotonicity_sign():
    assert Basis1D("legendre", k=1).monotonicity() == pytest.approx(2 / np.sqrt(3), abs=1e-10)
    assert Basis1D("legendre", k=2).monotonicity() == pytest.approx(0.0, abs=1e-10)
    assert Basis1D("sigmoid", c=0.1, w=0.3).monotonicity() > 0


# --------------------------------------------------------------------------- ANOVA ground truth
@pytest.mark.parametrize("fam", ALL)
def test_shares_sum_to_one_and_graph_consistency(fam):
    for seed in (0, 1):
        g = make_task(fam, seed=seed, n=50).gt
        assert sum(g.shares) == pytest.approx(1.0, abs=1e-12)
        assert sum(g.share_by_order().values()) == pytest.approx(1.0, abs=1e-12)
        sets = [t.vars for t in g.terms]
        assert len(set(sets)) == len(sets), "one component per ANOVA set"
        assert set(g.relevant) == {i for i, r in enumerate(g.feature_roles) if r == "relevant"}
        assert (len(g.edges_superset) > 0) == FAMILIES[fam].has_interactions
        ps = g.pair_strength("superset")
        assert set(ps) == set(g.edges_superset)


@pytest.mark.parametrize("fam", ALL)
def test_terms_are_pure_anova_components(fam):
    """E[term | x_{-v}] = 0 for every variable v of every term (Gauss-Legendre over x_v)."""
    g = make_task(fam, seed=2, n=50).gt
    rng = np.random.default_rng(0)
    base = rng.uniform(-1, 1, size=(40, g.d))
    for t in g.terms:
        for v, phi in zip(t.vars, t.factors):
            edges = np.unique(np.concatenate([np.linspace(-1, 1, 65), _breaks(phi)]))
            xg, wg = np.polynomial.legendre.leggauss(16)
            nodes = (0.5 * (edges[1:, None] - edges[:-1, None]) * xg + 0.5 * (edges[1:, None] + edges[:-1, None])).ravel()
            w = (0.5 * (edges[1:, None] - edges[:-1, None]) * wg).ravel() / 2
            Xq = np.repeat(base, len(nodes), axis=0)
            Xq[:, v] = np.tile(nodes, len(base))
            cond = (t(Xq).reshape(len(base), len(nodes)) * w).sum(axis=1)
            tol = 1e-9  # panels split at kinks/jumps: Gauss-Legendre is exact per piece
            assert np.max(np.abs(cond)) < tol, (fam, t.vars, v, phi.describe(), np.max(np.abs(cond)))


@pytest.mark.parametrize("fam", INDEP)
def test_terms_orthogonal_qmc(fam):
    """Gram matrix of components under independent U[-1,1] inputs ~ diag(s^2 a_t^2)."""
    g = make_task(fam, seed=0, n=50).gt
    U = qmc.Sobol(d=g.d, scramble=True, seed=7).random(2 ** 15)
    X = 2 * U - 1
    C = g.term_values(X)
    G = C.T @ C / len(X)
    expect = g.signal_scale ** 2 * np.array(g.shares)
    assert np.allclose(np.diag(G), expect, atol=0.02 * g.signal_scale ** 2)
    off = G - np.diag(np.diag(G))
    assert np.max(np.abs(off)) < 0.02 * g.signal_scale ** 2
    assert np.max(np.abs(C.mean(axis=0))) < 0.02 * g.signal_scale
    assert g.f(X).var() / g.signal_scale ** 2 == pytest.approx(1.0, abs=0.03)


@pytest.mark.parametrize("fam", ["pairwise_sparse_low", "chain", "mixed_messy", "parity3"])
def test_mc_fanova_matches_analytic_shares(fam):
    t = make_task(fam, seed=3, correlation={"kind": "none"}, n=4000)
    g = t.gt
    # pure-pair pick-freeze SE ~ sqrt(E[f_B^2 Delta^2])/sqrt(N)/V: ~2/sqrt(N) when a 3-way term dominates
    fa = M.fanova_mc(g.f, t.X_full, n_mc=16000, seed=1, triples="all" if g.hyperedges else None)
    cands = list(itertools.combinations(range(g.d), 2))
    assert M.share_error(fa.shares("superset"), g.pair_strength("superset"), cands)["max_abs"] < 0.05
    assert M.share_error(fa.shares("pure"), g.pair_strength("pure"), cands)["max_abs"] < 0.06
    main_true = g.share_by_order().get(1, 0.0)
    assert 1 - fa.nonadditive_share() == pytest.approx(main_true, abs=0.1)


# ------------------------------------------------------------------------------ determinism
@pytest.mark.parametrize("fam", ALL)
def test_determinism_by_seed(fam):
    a, b = make_task(fam, seed=5, n=200), make_task(fam, seed=5, n=200)
    assert np.array_equal(a.X_full, b.X_full)
    assert np.array_equal(np.isnan(a.X), np.isnan(b.X))
    assert np.array_equal(a.y, b.y)
    assert a.gt.to_json() == b.gt.to_json()
    c = make_task(fam, seed=6, n=200)
    assert not np.array_equal(a.X_full, c.X_full)


def test_structure_vs_data_seed_and_prefix_nesting():
    a = make_task("mixed_messy", seed=1, n=300)
    b = make_task("mixed_messy", seed=1, n=100)
    assert np.array_equal(a.X_full[:100], b.X_full)
    assert np.array_equal(a.y[:100], b.y)
    assert np.array_equal(np.isnan(a.X[:100]), np.isnan(b.X))
    c = make_task("mixed_messy", seed=1, data_seed=99, n=100)
    assert c.gt.to_json() == b.gt.to_json()            # same structure
    assert not np.array_equal(c.X_full, b.X_full)      # different data
    s = a.sample(100, data_seed=1)                     # Task.sample reproduces the training draw
    assert np.array_equal(s.X_full, b.X_full)
    assert np.array_equal(a.sample_X(50, data_seed=1), b.X_full[:50])


# ------------------------------------------------------------------------------- controls
def test_prevalence_and_label_flip():
    t = make_task("mixed_messy", seed=0, n=20000)
    assert t.gt.info["prevalence_clean"] == pytest.approx(0.3, abs=1e-6)
    pobs = 0.3 * 0.95 + 0.7 * 0.05
    assert t.y.mean() == pytest.approx(pobs, abs=0.015)


def test_missingness_mcar_and_mar():
    t = make_task("pairwise_sparse_low", seed=0, n=20000, missing={"kind": "mcar", "rate": 0.2})
    assert np.isnan(t.X).mean() == pytest.approx(0.2, abs=0.01)
    assert np.array_equal(np.isnan(t.X), t.missing_mask)
    t = make_task("mixed_messy", seed=0, n=20000)
    drv = [c for c in range(t.gt.d) if not np.isnan(t.X[:, c]).any()]
    assert len(drv) == 1                                # MAR driver is always observed
    others = [c for c in range(t.gt.d) if c != drv[0]]
    assert np.isnan(t.X[:, others]).mean() == pytest.approx(0.1, abs=0.01)
    miss = np.isnan(t.X[:, others[0]])                  # missingness depends on the driver
    assert t.X_full[miss, drv[0]].mean() > t.X_full[~miss, drv[0]].mean() + 0.2


def test_correlation_and_redundancy():
    t = make_task("correlated_pairwise", seed=0, n=20000)
    for i, j in t.gt.edges_pure:
        r = spearmanr(t.X_full[:, i], t.X_full[:, j]).statistic
        assert r == pytest.approx(6 / np.pi * np.arcsin(0.7 / 2), abs=0.03)
    t = make_task("irrelevant_heavy", seed=0, n=20000)
    assert len(t.gt.redundant_map) == 4
    for r, s in t.gt.redundant_map.items():
        assert t.gt.feature_roles[r] == "redundant" and t.gt.feature_roles[s] == "relevant"
        assert spearmanr(t.X_full[:, r], t.X_full[:, s]).statistic > 0.8
    assert np.all(np.abs(t.X_full) <= 1)


def test_regression_noise_and_no_permutation():
    t = make_task("pairwise_sparse_low", seed=0, n=20000, task="regression", noise={"sd": 0.5}, permute=False)
    assert np.std(t.y - t.eta) == pytest.approx(0.5, rel=0.03)
    assert t.gt.relevant == list(range(6))
    assert t.gt.info["bayes_r2"] == pytest.approx(4 / 4.25)


def test_xor_and_parity_have_uninformative_lower_orders():
    for fam in ("xor_pairwise", "parity3"):
        g = make_task(fam, seed=0, n=50).gt
        assert g.info["main_effect_projection_auroc"] == 0.5
        assert g.share_by_order().get(1, 0.0) == 0.0
    g = make_task("parity3", seed=0, n=50).gt
    assert g.edges_pure == [] and len(g.hyperedges) == 1 and len(g.edges_superset) == 3


def test_graph_builders():
    rng = np.random.default_rng(0)
    assert len(build_pairs({"kind": "chain"}, 6, rng)) == 5
    assert len(build_pairs({"kind": "ring"}, 6, rng)) == 6
    assert build_pairs({"kind": "star"}, 5, rng) == [(0, 1), (0, 2), (0, 3), (0, 4)]
    assert len(build_pairs({"kind": "clique", "n_nodes": 4}, 6, rng)) == 6
    assert len(build_pairs({"kind": "random", "n_edges": 4}, 6, rng)) == 4
    with pytest.raises(ValueError):
        generate({"n_active": 4, "pairs": {"kind": "chain", "n_nodes": 3}, "main": "none",
                  "shares": {"pair": 1.0}}, seed=0)   # slot 3 unused -> error
    with pytest.raises(ValueError):
        generate({"n_active": 3, "main": "all", "shares": {"main": 0.5, "pair": 0.5}}, seed=0)


def test_family_registry_metadata():
    assert 8 <= len(FAMILIES) <= 14
    n_add = sum(not f.has_interactions for f in FAMILIES.values())
    assert n_add >= 2, "benchmark must contain additive (classical-favouring) controls"
    for f in FAMILIES.values():
        assert f.rationale and f.favours and f.hypotheses
