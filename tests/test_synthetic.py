"""Checks of the P4.5 synthetic generator (run: .venv/bin/python tests/test_synthetic.py).

1. centred + orthogonal terms under rho = 0 (exact ANOVA): shares sum to 1, cross-covariances ~ 0;
2. calibration: prevalence and Bayes AUROC hit their targets on fresh samples;
3. oracle recovery: logistic regression on the TRUE term features approaches the Bayes AUROC;
4. regime sanity: an additive (main-effects) model is at chance on `xor_pure` while the oracle is not.
"""
import sys
from pathlib import Path

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import SplineTransformer

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.kqml.synthetic import generate, regimes, variance_shares  # noqa: E402


def term_features(spec, X):
    return np.stack([t(X) for t in spec.terms], 1)


def main():
    R = regimes(10)
    res = {}
    for name, spec in R.items():
        tr, te = generate(spec, 4000, seed=1), generate(spec, 20000, seed=2)
        vs = variance_shares(spec)
        assert abs(vs["sum_of_shares"] - 1) < 0.02, (name, vs)          # orthogonality (rho = 0)
        assert abs(te["y"].mean() - spec.prevalence) < 0.02, name         # prevalence
        bayes = roc_auc_score(te["y"], te["p"])
        assert abs(bayes - spec.bayes_auroc) < 0.01, (name, bayes)       # Bayes AUROC target
        oracle = LogisticRegression(max_iter=2000).fit(term_features(spec, tr["X"]), tr["y"])
        a_or = roc_auc_score(te["y"], oracle.predict_proba(term_features(spec, te["X"]))[:, 1])
        assert a_or > bayes - 0.01, (name, a_or, bayes)                   # oracle recovery
        add = LogisticRegression(max_iter=2000).fit(SplineTransformer(n_knots=6).fit_transform(tr["X"]), tr["y"])
        a_add = roc_auc_score(te["y"], add.predict_proba(SplineTransformer(n_knots=6).fit(tr["X"])
                                                         .transform(te["X"]))[:, 1])
        res[name] = (round(bayes, 3), round(a_or, 3), round(a_add, 3), {k: round(v, 2) for k, v in vs["by_order"].items()})
        print(f"{name:14s} bayes={bayes:.3f} oracle={a_or:.3f} additive-spline={a_add:.3f} shares_by_order={res[name][3]}")
    assert res["xor_pure"][2] < 0.56, "additive model should be near chance on xor_pure"
    assert res["additive"][2] > res["additive"][0] - 0.02, "additive model should reach Bayes on additive regime"
    # correlated features: still calibrated, shares flagged non-identifiable
    spec = regimes(10)["pair_sparse"]
    spec.rho, spec.scale = 0.6, float("nan")
    te = generate(spec, 20000, seed=3)
    vs = variance_shares(spec)
    assert not vs["identifiable"]
    print("rho=0.6 pair_sparse: bayes=%.3f sum_of_shares=%.3f (non-orthogonal)" % (roc_auc_score(te["y"], te["p"]),
                                                                                vs["sum_of_shares"]))
    print("ALL OK")


if __name__ == "__main__":
    main()
