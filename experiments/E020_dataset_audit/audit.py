"""E020 — P4.1 automated audit of candidate tabular biomedical datasets (UCI, downloaded 2026-12-09).

For each dataset: provenance (UCI id, URL, sha256), a documented binary target definition (or exclusion reason),
n, d, feature types, class balance, missingness, exact duplicates (ID columns removed), and a *headroom* probe:
logistic regression (median-impute + one-hot + scale, class_weight=balanced) 5x2 repeated stratified CV AUROC.
The probe only characterises datasets (ceiling/difficulty); it selects no model and touches no confirmatory data
(partitions are decided later in P4.3).
Also compares the official UCI ILPD file with the repo copy data/raw/... (provenance of the original work).
Run: .venv/bin/python experiments/E020_dataset_audit/audit.py
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import RepeatedStratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parents[2]
EXT = ROOT / "data/external"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# id, folder, target builder -> (X, y) or None + note
def t_ilpd(df):
    return df.drop(columns=["Selector"]), (df["Selector"] == 1).astype(int), "1 = liver patient (Selector==1)"


def t_hcv(df):
    d = df[df["Category"] != "0s=suspect Blood Donor"]
    return (d.drop(columns=["ID", "Category"]), (~d["Category"].str.startswith("0")).astype(int),
            "1 = hepatitis/fibrosis/cirrhosis, 0 = blood donor; '0s=suspect Blood Donor' (7) excluded")


def t_hep(df):
    return df.drop(columns=["Class"]), (df["Class"] == 1).astype(int), "1 = DIE, 0 = LIVE"


def t_cirr(df):
    d = df.dropna(subset=["Stage"])
    return (d.drop(columns=["ID", "N_Days", "Status", "Stage"]), (d["Stage"] == 4).astype(int),
            "1 = histologic stage 4 vs 1-3 (diagnostic proxy); Status/N_Days are censored survival -> NOT used as a "
            "binary label (censoring); rows with missing Stage dropped")


def t_ckd(df):
    c = df["class"].astype(str).str.strip().str.replace("\t", "")
    return df.drop(columns=["class"]), (c == "ckd").astype(int), "1 = ckd"


def t_heart(df):
    return df.drop(columns=["num"]), (df["num"] > 0).astype(int), "1 = num > 0 (Cleveland)"


def t_wdbc(df):
    ycol = "Diagnosis" if "Diagnosis" in df else df.columns[-1]
    return df.drop(columns=["ID", ycol]), (df[ycol] == "M").astype(int), "1 = malignant"


SPECS = [
    ("DS-01", 225, "uci_225_ilpd", "ILPD (official UCI file)", t_ilpd),
    ("DS-02", 571, "uci_571_hcv", "HCV data", t_hcv),
    ("DS-03", 46, "uci_46_hepatitis", "Hepatitis", t_hep),
    ("DS-04", 878, "uci_878_cirrhosis", "Cirrhosis (Mayo PBC)", t_cirr),
    ("DS-05", 60, "uci_60_bupa", "BUPA Liver Disorders", None),
    ("DS-07a", 336, "uci_336_ckd", "Chronic Kidney Disease", t_ckd),
    ("DS-07b", 45, "uci_45_heart", "Heart Disease (Cleveland)", t_heart),
    ("DS-07c", 17, "uci_17_wdbc", "Breast Cancer Wisconsin (Diagnostic)", t_wdbc),
]


def probe(X: pd.DataFrame, y: pd.Series) -> dict:
    num = [c for c in X.columns if pd.api.types.is_numeric_dtype(X[c])]
    cat = [c for c in X.columns if c not in num]
    pre = ColumnTransformer([
        ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), num),
        ("cat", make_pipeline(SimpleImputer(strategy="most_frequent"), OneHotEncoder(handle_unknown="ignore")), cat)])
    pipe = Pipeline([("pre", pre), ("lr", LogisticRegression(max_iter=5000, class_weight="balanced"))])
    cv = RepeatedStratifiedKFold(n_splits=5, n_repeats=2, random_state=2026)
    s = cross_val_score(pipe, X, y, cv=cv, scoring="roc_auc", n_jobs=1)
    return {"lr_auroc_mean": float(s.mean()), "lr_auroc_sd": float(s.std(ddof=1)), "n_folds": len(s)}


def main():
    out = {}
    for did, uid, folder, name, tgt in SPECS:
        f = EXT / folder / "data.csv"
        raw = pd.read_csv(f, na_values=["?", "\t?", "NaN"], skipinitialspace=True)
        rec = {"name": name, "uci_id": uid, "file": str(f.relative_to(ROOT)), "sha256": sha(f),
               "url": f"https://archive.ics.uci.edu/static/public/{uid}/data.csv", "downloaded": "2026-12-09",
               "rows": int(len(raw)), "cols": int(raw.shape[1])}
        if tgt is None:
            rec["status"] = "excluded as classification task"
            rec["reason"] = ("'selector' is not a disease label: it is a train/test split variable added by later "
                             "users; only 'drinks' is a defined outcome (McDermott & Forsyth 2016, [UNVERIFIED] "
                             "until P3 verification of L-024)")
            out[did] = rec
            continue
        X, y, note = tgt(raw)
        idc = [c for c in X.columns if c.lower() == "id"]
        X = X.drop(columns=idc)
        for c in X.columns:  # coerce numeric-looking object columns (e.g. CKD '\t43')
            if X[c].dtype == object:
                conv = pd.to_numeric(X[c].astype(str).str.strip().str.replace("\t", ""), errors="coerce")
                if conv.notna().sum() >= 0.9 * X[c].notna().sum() and X[c].notna().sum() > 0:
                    X[c] = conv
                else:
                    X[c] = X[c].astype(str).str.strip().str.replace("\t", "").replace({"nan": np.nan})
        full = pd.concat([X, y.rename("_y")], axis=1)
        num = [c for c in X.columns if pd.api.types.is_numeric_dtype(X[c])]
        rec.update(target=note, n=int(len(X)), d=int(X.shape[1]), n_numeric=len(num), n_categorical=X.shape[1] - len(num),
                   n_pos=int(y.sum()), pos_rate=float(y.mean()),
                   missing_cell_frac=float(X.isna().mean().mean()),
                   rows_with_missing=int(X.isna().any(axis=1).sum()),
                   max_col_missing={k: round(float(v), 3) for k, v in X.isna().mean().nlargest(3).items()},
                   exact_duplicate_rows=int(full.duplicated().sum()),
                   duplicate_features_conflicting_label=int(X.duplicated(keep=False).sum()
                                                            - full.duplicated(keep=False).sum()),
                   samples_per_feature=round(len(X) / X.shape[1], 1))
        rec["probe"] = probe(X, y)
        rec["status"] = "audited"
        out[did] = rec
    # provenance check: official ILPD vs repo copy
    off = pd.read_csv(EXT / "uci_225_ilpd/data.csv")
    rep = pd.read_csv(ROOT / "data/raw/IndianLiverPatientDataset(ILPD).csv")
    off.columns = rep.columns
    same_shape = off.shape == rep.shape
    diff_cells = int(((off != rep) & ~(off.isna() & rep.isna())).sum().sum()) if same_shape else None
    out["ILPD_provenance"] = {
        "repo_sha256": sha(ROOT / "data/raw/IndianLiverPatientDataset(ILPD).csv"),
        "official_sha256": sha(EXT / "uci_225_ilpd/data.csv"), "same_shape": same_shape,
        "differing_cells": diff_cells,
        "missing_repo": int(rep.isna().sum().sum()), "missing_official": int(off.isna().sum().sum()),
        "differing_columns": ({c: int(((off[c] != rep[c]) & ~(off[c].isna() & rep[c].isna())).sum())
                               for c in rep.columns if ((off[c] != rep[c]) & ~(off[c].isna() & rep[c].isna())).any()}
                              if same_shape else None)}
    Path(__file__).with_name("results.json").write_text(json.dumps(out, indent=1))
    for k, v in out.items():
        if k == "ILPD_provenance":
            print(k, v)
        elif v["status"] == "audited":
            print(f"{k:7s} {v['name'][:32]:32s} n={v['n']:4d} d={v['d']:2d} pos={v['pos_rate']:.2f} "
                  f"miss={v['missing_cell_frac']:.3f} dup={v['exact_duplicate_rows']:2d} "
                  f"conflict={v['duplicate_features_conflicting_label']} LR-AUROC={v['probe']['lr_auroc_mean']:.3f}")
        else:
            print(k, v["name"], v["status"])


if __name__ == "__main__":
    main()
