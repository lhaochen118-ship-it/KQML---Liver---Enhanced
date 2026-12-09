"""E000 - Preliminary audit of the KQML-Liver data pipeline and evaluation protocol.

Scope (first task, pre-approval): verify facts that the Research Master Plan depends on.
This is NOT the Phase 2 baseline reproduction (torch / pykan / pennylane are not run here).

Checks
  1. Dataset facts: size, class balance, missing values, duplicates.
  2. The 18 rows removed by hand in the original notebook (cell 11): labels and
     how "hard" they are for a simple reference model (out-of-fold probabilities).
  3. Uncertainty of the reported single-split test metrics (Wilson CIs, Hanley-McNeil SE).
  4. Reference baselines (majority, logistic regression, random forest) on
     (a) the original single split and (b) repeated stratified 5-fold CV,
     with and without the 18-row removal.

Run:  python experiments/E000_preliminary_audit/preliminary_audit.py
Output: experiments/E000_preliminary_audit/results.json (+ stdout log)
"""
from __future__ import annotations

import json
import math
import platform
from pathlib import Path

import numpy as np
import pandas as pd
import sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.experimental import enable_iterative_imputer  # noqa: F401
from sklearn.impute import IterativeImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score, roc_auc_score, accuracy_score, recall_score
from sklearn.model_selection import RepeatedStratifiedKFold, StratifiedKFold, cross_val_predict, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "raw" / "IndianLiverPatientDataset(ILPD).csv"
OUT = Path(__file__).resolve().parent / "results.json"

# Copied verbatim from original/notebooks/kqml-liver.ipynb, cell 11.
DROP_IDX = [134, 102, 496, 367, 33, 34, 474, 417, 493, 105, 106, 413, 414, 145, 36, 532, 182, 411]


def load() -> pd.DataFrame:
    df = pd.read_csv(DATA)
    df["Gender"] = df["Gender"].map({"Male": 0, "Female": 1})
    df["Sickness"] = df["Sickness"].replace(2, 0)  # 1 = liver patient (positive), 0 = non-patient
    return df


def original_preprocess(df: pd.DataFrame) -> pd.DataFrame:
    """Exactly the row filtering of the original notebook."""
    df = df.drop([i for i in DROP_IDX if i in df.index], errors="ignore")
    return df.drop_duplicates().reset_index(drop=True)


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return round(c - h, 4), round(c + h, 4)


def hanley_mcneil_se(auc: float, n_pos: int, n_neg: int) -> float:
    q1 = auc / (2 - auc)
    q2 = 2 * auc * auc / (1 + auc)
    var = (auc * (1 - auc) + (n_pos - 1) * (q1 - auc ** 2) + (n_neg - 1) * (q2 - auc ** 2)) / (n_pos * n_neg)
    return math.sqrt(var)


def models(seed: int):
    imp = lambda: IterativeImputer(random_state=seed)  # noqa: E731
    return {
        "logreg": make_pipeline(imp(), StandardScaler(), LogisticRegression(max_iter=2000, class_weight="balanced")),
        "rf": make_pipeline(imp(), RandomForestClassifier(n_estimators=500, min_samples_leaf=3,
                                                          class_weight="balanced", random_state=seed, n_jobs=-1)),
    }


def main() -> None:
    res: dict = {"env": {"python": platform.python_version(), "sklearn": sklearn.__version__,
                         "numpy": np.__version__, "pandas": pd.__version__}}
    raw = load()
    X_cols = [c for c in raw.columns if c != "Sickness"]

    # ---------------- 1. dataset facts ----------------
    res["dataset"] = {
        "n_rows": int(len(raw)),
        "class_counts(1=patient)": raw["Sickness"].value_counts().to_dict(),
        "missing_per_column": {k: int(v) for k, v in raw.isna().sum().items() if v},
        "n_exact_duplicate_rows_extra": int(raw.duplicated().sum()),
    }
    filt = original_preprocess(raw)
    res["dataset"]["after_original_filtering"] = {
        "n_rows": int(len(filt)),
        "class_counts": filt["Sickness"].value_counts().to_dict(),
    }

    # ---------------- 2. the 18 hand-removed rows ----------------
    dropped = raw.loc[DROP_IDX]
    oof = np.zeros(len(raw))
    Xr, yr = raw[X_cols], raw["Sickness"].values
    rskf = RepeatedStratifiedKFold(n_splits=5, n_repeats=20, random_state=0)
    counts = np.zeros(len(raw))
    for tr, te in rskf.split(Xr, yr):
        m = models(0)["logreg"].fit(Xr.iloc[tr], yr[tr])
        oof[te] += m.predict_proba(Xr.iloc[te])[:, 1]
        counts[te] += 1
    oof /= counts
    p_true = np.where(yr == 1, oof, 1 - oof)  # prob assigned to the true class
    in_drop = np.isin(np.arange(len(raw)), DROP_IDX)
    neg = yr == 0
    res["dropped_rows"] = {
        "indices": DROP_IDX,
        "labels": dropped["Sickness"].value_counts().to_dict(),
        "share_negative_in_dropped": round(float((dropped["Sickness"] == 0).mean()), 4),
        "share_negative_in_full_data": round(float((raw["Sickness"] == 0).mean()), 4),
        "oof_logreg_prob_true_class_mean_dropped": round(float(p_true[in_drop].mean()), 4),
        "oof_logreg_prob_true_class_mean_others": round(float(p_true[~in_drop].mean()), 4),
        "oof_logreg_prob_true_class_mean_dropped_negatives": round(float(p_true[in_drop & neg].mean()), 4),
        "oof_logreg_prob_true_class_mean_other_negatives": round(float(p_true[~in_drop & neg].mean()), 4),
        "oof_logreg_balanced_misclassified_dropped_negatives": int(((oof >= 0.5) & in_drop & neg).sum()),
        "n_dropped_negatives": int((in_drop & neg).sum()),
        "oof_logreg_misclassification_rate_other_negatives": round(float(((oof >= 0.5) & ~in_drop & neg).sum() / (~in_drop & neg).sum()), 4),
        "note": "logreg with class_weight='balanced', 5x20 repeated stratified CV on the full 583 rows",
    }

    # ---------------- 3. uncertainty of reported metrics ----------------
    # Reported confusion matrix implied by notebook output: TP=81, FN=0, TN=10, FP=20 (n=111)
    tp, fn, tn, fp = 81, 0, 10, 20
    res["reported_metric_uncertainty"] = {
        "implied_confusion": {"TP": tp, "FN": fn, "TN": tn, "FP": fp},
        "accuracy_95CI_wilson": wilson(tp + tn, 111),
        "recall_95CI_wilson": wilson(tp, tp + fn),
        "specificity_95CI_wilson": wilson(tn, tn + fp),
        "majority_class_accuracy_on_same_test": round(81 / 111, 4),
        "reported_auc": 0.6996,
        "auc_95CI_hanley_mcneil": [round(0.6996 - 1.96 * hanley_mcneil_se(0.6996, 81, 30), 4),
                                   round(0.6996 + 1.96 * hanley_mcneil_se(0.6996, 81, 30), 4)],
    }

    # ---------------- 4. reference baselines ----------------
    def single_split(df):
        tr, te = train_test_split(df, test_size=0.2, stratify=df["Sickness"], random_state=42)
        out = {"n_test": int(len(te)), "test_class_counts": te["Sickness"].value_counts().to_dict()}
        for name, m in models(42).items():
            m.fit(tr[X_cols], tr["Sickness"])
            p = m.predict_proba(te[X_cols])[:, 1]
            yhat = (p >= 0.5).astype(int)
            out[name] = {"auc": round(roc_auc_score(te["Sickness"], p), 4),
                         "bal_acc@0.5": round(balanced_accuracy_score(te["Sickness"], yhat), 4),
                         "acc@0.5": round(accuracy_score(te["Sickness"], yhat), 4),
                         "recall@0.5": round(recall_score(te["Sickness"], yhat), 4)}
        return out

    def repeated_cv(df, n_repeats=10):
        X, y = df[X_cols], df["Sickness"].values
        out = {}
        for name in ["logreg", "rf"]:
            aucs, bals = [], []
            for r in range(n_repeats):
                skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=r)
                p = cross_val_predict(models(r)[name], X, y, cv=skf, method="predict_proba")[:, 1]
                aucs.append(roc_auc_score(y, p))
                bals.append(balanced_accuracy_score(y, (p >= 0.5).astype(int)))
            out[name] = {"auc_mean": round(float(np.mean(aucs)), 4), "auc_sd_over_repeats": round(float(np.std(aucs)), 4),
                         "bal_acc_mean": round(float(np.mean(bals)), 4)}
        return out

    dedup_only = raw.drop_duplicates().reset_index(drop=True)
    res["baselines"] = {
        "original_split_with_18_rows_removed": single_split(filt),
        "repeated_cv_5x10_with_18_rows_removed": repeated_cv(filt),
        "repeated_cv_5x10_dedup_only_(no_hand_removal)": repeated_cv(dedup_only),
    }
    OUT.write_text(json.dumps(res, indent=2, default=lambda o: int(o) if isinstance(o, np.integer) else str(o)))
    print(json.dumps(res, indent=2, default=lambda o: int(o) if isinstance(o, np.integer) else str(o)))


if __name__ == "__main__":
    main()
