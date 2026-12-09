"""P4.1 — thống kê audit mô tả cho mọi dataset trong datasets/loaders.py → datasets/audit_stats.json.

Chỉ mô tả (không chọn mô hình/feature). Gồm: n, d, loại feature, cân bằng lớp, missingness (theo cột, theo
lớp, Fisher exact p cho liên hệ missing↔nhãn), dòng trùng (raw / feature-only với nhãn mâu thuẫn),
sàng lọc leakage (AUROC đơn biến, tên cột đáng ngờ), feature gần hằng, cặp tương quan |Spearman| > 0.95,
và đối chiếu ILPD bản repo (data/raw) với bản UCI vừa tải.
Usage: .venv/bin/python datasets/audit_datasets.py
"""
from __future__ import annotations

import io
import json
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import fisher_exact
from sklearn.metrics import roc_auc_score

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from datasets.loaders import DATASETS, EXT, load  # noqa: E402


def audit_one(ds: str) -> dict:
    X, y, m = load(ds)
    out = {k: m[k] for k in ("ds_id", "name", "organ", "n", "d", "n_pos", "prevalence", "target_definition",
                             "rows_removed", "excluded_columns", "missing_cells", "rows_with_missing",
                             "exact_duplicates_found", "license", "citation", "sha256") if k in m}
    out["feature_types"] = {k: len(m[k]) for k in ("continuous", "binary", "ordinal", "nominal")}
    out["features"] = {k: m[k] for k in ("continuous", "binary", "ordinal", "nominal")}
    for k in ("zeros_recoded_missing", "identity_PI_eq_PT_plus_SS_max_abs_residual", "id_duplicates",
              "exact_duplicates_after_label", "notes", "cleaning"):
        if k in m:
            out[k] = m[k]
    # missingness
    miss = {}
    for c in X.columns:
        k = int(X[c].isna().sum())
        if k:
            r1, r0 = X.loc[y == 1, c].isna().mean(), X.loc[y == 0, c].isna().mean()
            tab = [[int(X.loc[y == 1, c].isna().sum()), int(X.loc[y == 1, c].notna().sum())],
                   [int(X.loc[y == 0, c].isna().sum()), int(X.loc[y == 0, c].notna().sum())]]
            miss[c] = {"n_missing": k, "frac": round(k / len(X), 4), "rate_y1": round(float(r1), 4),
                       "rate_y0": round(float(r0), 4), "fisher_p": float(fisher_exact(tab)[1])}
    out["missing_by_column"] = miss
    nmiss = X.isna().sum(axis=1)
    out["auroc_n_missing_vs_label"] = float(roc_auc_score(y, nmiss)) if nmiss.nunique() > 1 else None
    # duplicates after cleaning
    out["feature_duplicates_after_cleaning"] = int(X.duplicated().sum())
    g = X.assign(_y=y).groupby(list(X.columns), dropna=False)["_y"].nunique()
    out["feature_duplicate_groups_with_conflicting_labels"] = int((g > 1).sum())
    # univariate AUROC (median-imputed; descriptive leakage screen)
    uni = {}
    for c in X.columns:
        v = X[c].fillna(X[c].median())
        if v.nunique() > 1:
            a = roc_auc_score(y, v)
            uni[c] = round(float(max(a, 1 - a)), 4)
    out["univariate_auroc_top5"] = dict(sorted(uni.items(), key=lambda t: -t[1])[:5])
    out["univariate_auroc_gt_0.95"] = [c for c, a in uni.items() if a > 0.95]
    # near-constant features
    out["near_constant_features(top_value_share>0.97)"] = {
        c: round(float(X[c].value_counts(normalize=True, dropna=False).iloc[0]), 4) for c in X.columns
        if X[c].value_counts(normalize=True, dropna=False).iloc[0] > 0.97}
    # collinearity
    corr = X.corr(method="spearman").abs()
    pairs = [(a, b, round(float(corr.loc[a, b]), 4)) for i, a in enumerate(X.columns) for b in X.columns[i + 1:]
             if corr.loc[a, b] > 0.95]
    out["spearman_gt_0.95_pairs"] = pairs
    return out


def ilpd_provenance() -> dict:
    raw = pd.read_csv(ROOT / "data" / "raw" / "IndianLiverPatientDataset(ILPD).csv")
    with zipfile.ZipFile(EXT / "DS-01_ILPD_UCI" / "ilpd_indian_liver_patient_dataset.zip") as z:
        uci = pd.read_csv(io.BytesIO(z.read("Indian Liver Patient Dataset (ILPD).csv")), header=None,
                          names=list(raw.columns))  # file UCI gốc (zip) không có dòng header
    same_shape = raw.shape == uci.shape
    equal = bool(same_shape and (list(raw.columns) == list(uci.columns)) and
                 raw.astype(str).reset_index(drop=True).equals(uci.astype(str).reset_index(drop=True)))
    diff_cells = None
    if same_shape and not equal:
        num = raw.select_dtypes("number").columns
        diff_cells = int((~np.isclose(raw[num].values, uci[num].values, equal_nan=True)).sum()) + int(
            (raw["Gender"] != uci["Gender"]).sum())
    return {"repo_shape": list(raw.shape), "uci_zip_shape": list(uci.shape), "uci_zip_has_header": False,
            "identical_values_after_header_rename": equal, "n_differing_cells": diff_cells}


if __name__ == "__main__":
    res = {"datasets": {ds: audit_one(ds) for ds in DATASETS}, "ilpd_repo_vs_uci": ilpd_provenance()}
    p = Path(__file__).with_name("audit_stats.json")
    p.write_text(json.dumps(res, indent=1, ensure_ascii=False, default=str))
    for ds, r in res["datasets"].items():
        print(ds, r["n"], r["d"], r["n_pos"], r["feature_types"], "dupX", r["feature_duplicates_after_cleaning"],
              "conflict", r["feature_duplicate_groups_with_conflicting_labels"], "uni>0.95", r["univariate_auroc_gt_0.95"],
              "aucNmiss", r["auroc_n_missing_vs_label"])
    print(res["ilpd_repo_vs_uci"])
