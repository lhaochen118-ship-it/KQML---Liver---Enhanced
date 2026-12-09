"""E013 - P2.4 strong baselines under the same outer folds as E011/E012 (5x5 repeated stratified CV, seed 2026).

Each outer-train part: model tuned by inner 5-fold GridSearchCV (scoring = roc_auc) over a small,
reported grid; preprocessing (IterativeImputer + StandardScaler) lives inside the pipeline (no leakage).
Threshold for threshold-dependent metrics: Youden on out-of-fold inner predictions (cross_val_predict on
the outer-train part with the tuned params), plus 0.5 for comparability with the original.
Branches: drop18 (main, D-010) and keep18 (sensitivity).
"""
import json
import sys
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
warnings.filterwarnings("ignore")

GRIDS = {
    "majority": {},
    "logreg": {"clf__C": [0.01, 0.1, 1, 10]},
    "svm_rbf": {"clf__C": [0.1, 1, 10], "clf__gamma": ["scale", 0.01, 0.1]},
    "rf": {"clf__min_samples_leaf": [1, 5, 10], "clf__max_features": ["sqrt", 0.5]},
    "xgboost": {"clf__max_depth": [2, 3, 5], "clf__learning_rate": [0.03, 0.1], "clf__n_estimators": [100, 300]},
    "lightgbm": {"clf__num_leaves": [4, 8, 16], "clf__learning_rate": [0.03, 0.1], "clf__n_estimators": [100, 300]},
    "catboost": {"clf__depth": [2, 4, 6], "clf__learning_rate": [0.03, 0.1]},
    "mlp": {"clf__hidden_layer_sizes": [(16,), (16, 8)], "clf__alpha": [1e-4, 1e-2, 1]},
    "ebm": {"clf__interactions": [0, 10]},
}


def make(name, seed):
    from sklearn.dummy import DummyClassifier
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.experimental import enable_iterative_imputer  # noqa: F401
    from sklearn.impute import IterativeImputer
    from sklearn.linear_model import LogisticRegression
    from sklearn.neural_network import MLPClassifier
    from sklearn.pipeline import Pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.svm import SVC
    clf = {
        "majority": lambda: DummyClassifier(strategy="prior"),
        "logreg": lambda: LogisticRegression(max_iter=5000, class_weight="balanced"),
        "svm_rbf": lambda: SVC(probability=True, class_weight="balanced", random_state=seed),
        "rf": lambda: RandomForestClassifier(n_estimators=500, class_weight="balanced", random_state=seed, n_jobs=1),
        "xgboost": lambda: __import__("xgboost").XGBClassifier(n_jobs=1, random_state=seed, verbosity=0),
        "lightgbm": lambda: __import__("lightgbm").LGBMClassifier(n_jobs=1, random_state=seed, verbose=-1,
                                                                    class_weight="balanced"),
        "catboost": lambda: __import__("catboost").CatBoostClassifier(iterations=300, random_seed=seed, verbose=0,
                                                                        thread_count=1, auto_class_weights="Balanced"),
        "mlp": lambda: MLPClassifier(max_iter=2000, early_stopping=True, random_state=seed),
        "ebm": lambda: __import__("interpret.glassbox", fromlist=["x"]).ExplainableBoostingClassifier(
            random_state=seed, n_jobs=1),
    }[name]()
    return Pipeline([("imp", IterativeImputer(random_state=seed)), ("sc", StandardScaler()), ("clf", clf)])


def job(args):
    name, branch, rep, fold, tr, te = args
    from sklearn.model_selection import GridSearchCV, StratifiedKFold, cross_val_predict
    from src.kqml.data import load_ilpd, xy
    from src.kqml.metrics import all_metrics, youden_threshold
    df = load_ilpd(drop_18=(branch == "drop18"))
    X, y = xy(df)
    Xtr, ytr, Xte, yte = X.iloc[tr], y.iloc[tr].values, X.iloc[te], y.iloc[te].values
    seed = 1000 * rep + fold
    t0 = time.time()
    inner = StratifiedKFold(5, shuffle=True, random_state=seed)
    if GRIDS[name]:
        gs = GridSearchCV(make(name, seed), GRIDS[name], scoring="roc_auc", cv=inner, n_jobs=1).fit(Xtr, ytr)
        est, best = gs.best_estimator_, gs.best_params_
    else:
        est, best = make(name, seed).fit(Xtr, ytr), {}
    p_oof = cross_val_predict(est, Xtr, ytr, cv=inner, method="predict_proba")[:, 1]
    thr = youden_threshold(ytr, p_oof) if name != "majority" else 0.5
    p = est.predict_proba(Xte)[:, 1]
    return {"model": name, "branch": branch, "rep": rep, "fold": fold, "best_params": best,
            "seconds": time.time() - t0, "thr0.5": all_metrics(yte, p, 0.5), "thr_val_youden": all_metrics(yte, p, thr)}


if __name__ == "__main__":
    from src.kqml.cv_runner import fold_indices
    from src.kqml.data import load_ilpd
    out = Path(__file__).with_name("results.jsonl")
    done = set()
    if out.exists():
        done = {(r["model"], r["branch"], r["rep"], r["fold"]) for r in map(json.loads, out.read_text().splitlines())}
    jobs = []
    for branch in ("drop18", "keep18"):
        y = load_ilpd(drop_18=(branch == "drop18"))["Sickness"].values
        for rep, fold, tr, te in fold_indices(y, 5):
            for name in GRIDS:
                if (name, branch, rep, fold) not in done:
                    jobs.append((name, branch, rep, fold, tr, te))
    n_jobs = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    with ProcessPoolExecutor(n_jobs) as ex, open(out, "a") as f:
        for r in ex.map(job, jobs):
            f.write(json.dumps(r, default=float) + "\n")
            f.flush()
    _ = np
