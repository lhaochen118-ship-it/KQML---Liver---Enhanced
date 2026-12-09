"""Audit DS-16..DS-20 (REPUTABLE_DATASET_REVIEW). Xuất `datasets/reputable_audit_stats.json`.

Bảo vệ confirmatory: với dataset trong `loaders.DESCRIPTIVE_ONLY` (DS-16 GBSG2, DS-20 Rotterdam) CHỈ tính thống kê
mô tả (n, d, prevalence, missing, trùng lặp, khoảng giá trị đơn biến) — không fit mô hình, không AUROC, không bất kỳ
liên hệ feature–nhãn nào. Sàng lọc ceiling (AUROC đơn biến, chỉ để phát hiện leakage/ceiling, không chọn feature)
chỉ chạy cho dataset development (DS-17, DS-18, DS-19).
Usage: .venv/bin/python -m datasets.audit_reputable   (từ gốc repo)
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from datasets.loaders import DESCRIPTIVE_ONLY, EXT, load

NEW = ["DS-16", "DS-17", "DS-18", "DS-19", "DS-20"]
OUT = Path(__file__).resolve().parent / "reputable_audit_stats.json"


def _auroc(x: np.ndarray, y: np.ndarray) -> float:
    """AUROC Mann–Whitney (ties = 0.5) — chỉ gọi cho dataset development."""
    r = pd.Series(x).rank().to_numpy()
    n1 = int(y.sum()); n0 = len(y) - n1
    return float((r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def describe(ds: str) -> dict:
    X, y, m = load(ds)
    cols = {}
    for c in X.columns:
        v = X[c]
        cols[c] = {"missing": int(v.isna().sum()), "n_unique": int(v.nunique()),
                   "min": float(v.min()), "median": float(v.median()), "max": float(v.max())}
    out = {k: m[k] for k in ("n", "d", "n_pos", "prevalence", "missing_cells", "rows_with_missing", "rows_removed",
                             "excluded_columns", "target_definition", "nominal", "ordinal", "binary", "continuous")}
    out["exact_duplicates_rows_X_y"] = int(X.assign(y=y).duplicated().sum())
    out["duplicate_rows_X_only"] = int(X.duplicated().sum())
    out["columns"] = cols
    out["descriptive_only"] = ds in DESCRIPTIVE_ONLY
    if ds not in DESCRIPTIVE_ONLY:  # development: ceiling/leakage screen
        yy = y.to_numpy()
        au = {}
        for c in X.columns:
            ok = X[c].notna().to_numpy()
            a = _auroc(X[c].to_numpy()[ok], yy[ok])
            au[c] = round(max(a, 1 - a), 4)
        out["univariate_auroc_oriented"] = au
        out["max_univariate_auroc"] = max(au.values())
        miss = X.isna().sum(axis=1).to_numpy()
        out["n_missing_per_row_auroc"] = round(max(_auroc(miss, yy), 1 - _auroc(miss, yy)), 4) if miss.any() else None
    return out


def gbsg_crosscheck() -> dict:
    """So sánh giá trị survival::gbsg với TH.data::GBSG2 (mô tả, không dùng nhãn theo feature)."""
    a = pd.read_csv(EXT / "DS-16_GBSG2" / "gbsg.csv")
    b = pd.read_csv(EXT / "DS-16_GBSG2" / "GBSG2_THdata.csv")
    ka = ["age", "size", "nodes", "pgr", "er", "rfstime", "status"]
    kb = ["age", "tsize", "pnodes", "progrec", "estrec", "time", "cens"]
    A = a[ka].sort_values(ka).to_numpy(); B = b[kb].sort_values(kb).to_numpy()
    meno = (a["meno"].map({0: "Pre", 1: "Post"}).sort_values().to_numpy() == b["menostat"].sort_values().to_numpy()).all()
    return {"n_survival_gbsg": len(a), "n_THdata_GBSG2": len(b), "numeric_columns_identical_after_sort": bool((A == B).all()),
            "meno_marginal_identical": bool(meno)}


if __name__ == "__main__":
    res = {ds: describe(ds) for ds in NEW}
    res["DS-16_crosscheck_THdata"] = gbsg_crosscheck()
    OUT.write_text(json.dumps(res, indent=1, ensure_ascii=False, default=str))
    for ds in NEW:
        r = res[ds]
        print(ds, f"n={r['n']} d={r['d']} pos={r['n_pos']} ({r['prevalence']:.3f}) miss_cells={r['missing_cells']} "
                  f"dupXy={r['exact_duplicates_rows_X_y']} dupX={r['duplicate_rows_X_only']}",
              "DESCRIPTIVE-ONLY" if r["descriptive_only"] else f"maxAUROC={r['max_univariate_auroc']} {r['univariate_auroc_oriented']} missAUROC={r['n_missing_per_row_auroc']}")
        print("   ", {c: (v["missing"], v["min"], v["median"], v["max"]) for c, v in r["columns"].items()})
    print(res["DS-16_crosscheck_THdata"])
