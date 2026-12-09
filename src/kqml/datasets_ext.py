"""Loaders for the external datasets audited in E020 (data/external/, UCI, downloaded 2026-12-09).

Target definitions are the documented ones of E020 (datasets/DATASET_REGISTRY.md §P4.1). Returns raw features
(numeric coerced, categorical as strings) + binary y; all preprocessing must be fit inside training folds.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from .data import load_ilpd, xy

ROOT = Path(__file__).resolve().parents[2]
EXT = ROOT / "data/external"


def _read(folder: str) -> pd.DataFrame:
    return pd.read_csv(EXT / folder / "data.csv", na_values=["?", "\t?", "NaN"], skipinitialspace=True)


def _clean(X: pd.DataFrame) -> pd.DataFrame:
    X = X.drop(columns=[c for c in X.columns if c.lower() == "id"])
    for c in X.columns:
        if X[c].dtype == object:
            conv = pd.to_numeric(X[c].astype(str).str.strip().str.replace("\t", ""), errors="coerce")
            if X[c].notna().sum() > 0 and conv.notna().sum() >= 0.9 * X[c].notna().sum():
                X[c] = conv
            else:
                X[c] = X[c].astype(str).str.strip().str.replace("\t", "").replace({"nan": np.nan})
    return X


def load_dataset(name: str) -> tuple[pd.DataFrame, pd.Series]:
    if name in ("ilpd_drop18", "ilpd_keep18"):
        X, y = xy(load_ilpd(drop_18=(name == "ilpd_drop18"), dedup=True))
        return X, y
    if name == "hcv":
        d = _read("uci_571_hcv")
        d = d[d["Category"] != "0s=suspect Blood Donor"]
        return _clean(d.drop(columns=["Category"])), (~d["Category"].str.startswith("0")).astype(int)
    if name == "hepatitis":
        d = _read("uci_46_hepatitis")
        return _clean(d.drop(columns=["Class"])), (d["Class"] == 1).astype(int)
    if name == "cirrhosis_stage4":
        d = _read("uci_878_cirrhosis").dropna(subset=["Stage"])
        return _clean(d.drop(columns=["N_Days", "Status", "Stage"])), (d["Stage"] == 4).astype(int)
    if name == "ckd":
        d = _read("uci_336_ckd")
        c = d["class"].astype(str).str.strip().str.replace("\t", "")
        return _clean(d.drop(columns=["class"])), (c == "ckd").astype(int)
    if name == "heart":
        d = _read("uci_45_heart")
        return _clean(d.drop(columns=["num"])), (d["num"] > 0).astype(int)
    if name == "wdbc":
        d = _read("uci_17_wdbc")
        ycol = "Diagnosis" if "Diagnosis" in d else d.columns[-1]
        return _clean(d.drop(columns=[ycol])), (d[ycol] == "M").astype(int)
    raise KeyError(name)


DATASETS = ["ilpd_drop18", "ilpd_keep18", "hcv", "hepatitis", "cirrhosis_stage4", "heart", "wdbc", "ckd"]
