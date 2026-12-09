"""Unit tests: interaction estimators and recovery metrics on functions with known answers."""
import numpy as np
import pytest

from benchmarks.synthetic import metrics as M


def _X(n=50000, d=5, seed=0):  # large pool: finite-pool variance error << tolerances
    return np.random.default_rng(seed).uniform(-1, 1, size=(n, d))


def f_lin_pair(X):  # V(x0)=1/3, pure pair (1,2): Var(2 x1 x2) = 4/9; total 7/9
    return X[:, 0] + 2 * X[:, 1] * X[:, 2]


def test_edge_recovery_perfect_reversed_zero():
    true = [(0, 1), (2, 3)]
    strength = {(0, 1): 0.6, (2, 3): 0.4}
    perfect = {(0, 1): 2.0, (2, 3): 1.0, (0, 2): 0.1}
    r = M.edge_recovery(perfect, true, d=5, true_strength=strength)
    assert r["precision"] == r["recall"] == r["f1"] == 1.0
    assert r["auroc"] == 1.0 and r["ap"] == pytest.approx(1.0)
    assert r["chance_recall"] == pytest.approx(2 / 10)
    rev = {p: 1.0 for p in [(0, 2), (0, 3), (1, 2), (1, 3), (0, 4), (1, 4), (2, 4), (3, 4)]}
    r = M.edge_recovery(rev, true, d=5)
    assert r["recall"] == 0.0 and r["auroc"] == 0.0
    r = M.edge_recovery({}, true, d=5)
    assert r["n_selected"] == 0 and r["recall"] == 0.0 and r["f1"] == 0.0
    # matrix input
    S = M.to_matrix(perfect, 5)
    assert M.edge_recovery(S, true, d=5)["f1"] == 1.0


def test_edge_recovery_no_true_edges_and_alias():
    r = M.edge_recovery({(0, 1): 1.0}, [], d=4)
    assert r["recall"] is None and r["auroc"] is None
    # feature 4 is a redundant copy of feature 1: strength on (0,4) counts for (0,1) in lenient mode
    r = M.edge_recovery({(0, 4): 1.0, (1, 4): 5.0}, [(0, 1)], d=5, alias_map={4: 1})
    assert r["recall"] == 1.0 and r["n_candidates"] == 6


def test_fanova_mc_known_function():
    X = _X()
    fa = M.fanova_mc(f_lin_pair, X, n_mc=20000, seed=0)
    assert fa.var_total == pytest.approx(7 / 9, rel=0.03)
    assert fa.first[0] == pytest.approx(1 / 3, abs=0.02)
    assert fa.first[1] == pytest.approx(0.0, abs=0.02)
    assert fa.pure_pair[(1, 2)] == pytest.approx(4 / 9, abs=0.03)
    assert fa.tii_pair[(1, 2)] == pytest.approx(4 / 9, rel=0.03)
    assert fa.total[1] == pytest.approx(4 / 9, rel=0.03)
    for p, v in fa.tii_pair.items():
        if p != (1, 2):
            assert v < 1e-20, "superset index is exactly 0 for non-interacting pairs"
    assert fa.nonadditive_share() == pytest.approx(4 / 7, abs=0.04)


def test_fanova_triple_and_signed():
    X = _X(d=4)
    fa = M.fanova_mc(lambda Z: Z[:, 0] * Z[:, 1] * Z[:, 2], X, n_mc=80000, seed=1, triples="all")  # pure-pair SE ~0.012
    V = fa.var_total
    assert fa.tii_triple[(0, 1, 2)] / V == pytest.approx(1.0, abs=0.03)
    assert fa.tii_triple[(0, 1, 3)] < 1e-20
    assert abs(fa.pure_pair[(0, 1)]) / V < 0.03          # no pure pairwise component
    assert fa.tii_pair[(0, 1)] / V == pytest.approx(1.0, abs=0.03)  # but in the superset of {0,1}
    pos = M.fanova_mc(lambda Z: Z[:, 0] * Z[:, 1], X, n_mc=5000, seed=2).signed_pair[(0, 1)][1]
    neg = M.fanova_mc(lambda Z: -Z[:, 0] * Z[:, 1], X, n_mc=5000, seed=2).signed_pair[(0, 1)][1]
    assert pos > 0.3 and neg < -0.3                       # synergy vs antagonism


def test_h_statistic_and_fd():
    X = _X(d=4)
    h = M.h_statistic(lambda Z: Z[:, 0] * Z[:, 1] + Z[:, 2], X, n=150, seed=0)
    assert h["H2"][(0, 1)] == pytest.approx(1.0, abs=0.05)   # pure product: ~all PD variance is pairwise
    assert h["H2_unnorm"][(0, 1)] == pytest.approx(1 / 9, abs=0.04)
    assert h["H2"][(0, 2)] < 1e-12 and h["H2"][(2, 3)] < 1e-12
    assert h["H2"][(0, 3)] < 1e-12 and h["H2"][(1, 3)] < 1e-12
    h = M.h_statistic(lambda Z: Z[:, 0] * Z[:, 1], X, n=100, seed=0)
    assert h["H2"][(2, 3)] == 0.0                              # both irrelevant: PD constant
    fd = M.mixed_partial_fd(lambda Z: 3 * Z[:, 0] * Z[:, 1] + np.sin(Z[:, 2]), X, n=200)
    assert fd[(0, 1)] == pytest.approx(9.0, rel=1e-6)
    assert fd[(0, 2)] < 1e-12


def test_eval_noise_and_logit_wrapper():
    X = _X(d=3)
    g = M.with_eval_noise(f_lin_pair, sd=0.1, seed=0)
    fa = M.fanova_mc(g, X, n_mc=5000, seed=0)
    assert fa.tii_pair[(0, 1)] == pytest.approx(0.01, rel=0.2)   # noise floor sd^2 for non-edges
    assert fa.tii_pair[(1, 2)] > 30 * fa.tii_pair[(0, 1)]
    from scipy.special import expit
    lf = M.as_logit(lambda Z: np.column_stack([1 - expit(f_lin_pair(Z)), expit(f_lin_pair(Z))]))
    assert np.allclose(lf(X), f_lin_pair(X), atol=1e-6)


def test_ebm_pair_importance_smoke():
    from interpret.glassbox import ExplainableBoostingClassifier
    rng = np.random.default_rng(0)
    X = rng.uniform(-1, 1, size=(600, 4))
    y = (rng.random(600) < 1 / (1 + np.exp(-4 * np.sign(X[:, 0]) * np.sign(X[:, 1])))).astype(int)
    ebm = ExplainableBoostingClassifier(interactions=3, outer_bags=2, n_jobs=1, random_state=0).fit(X, y)
    imp = M.ebm_pair_importance(ebm)
    assert all(len(k) == 2 for k in imp)
    assert max(imp, key=imp.get) == (0, 1)
