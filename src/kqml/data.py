"""ILPD loading and the original KQML-Liver splitting protocol."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[2]
ILPD_PATH = ROOT / "data" / "raw" / "IndianLiverPatientDataset(ILPD).csv"
TARGET = "Sickness"

# Row indices removed in the original notebook (cell 11). Kept per decision D-009
# (project owner: removal recommended by a prior Q1 paper; reference pending, Q-07).
DROP_IDX_18 = [134, 102, 496, 367, 33, 34, 474, 417, 493, 105, 106, 413, 414, 145, 36, 532, 182, 411]


def load_ilpd(drop_18: bool = True, dedup: bool = True, path: Path = ILPD_PATH) -> pd.DataFrame:
    """Load ILPD exactly as the original notebook: Male->0, Female->1, label 2->0 (1 = liver patient)."""
    df = pd.read_csv(path)
    df["Gender"] = df["Gender"].map({"Male": 0, "Female": 1})
    df[TARGET] = df[TARGET].replace(2, 0)
    if drop_18:
        df = df.drop([i for i in DROP_IDX_18 if i in df.index], errors="ignore")
    if dedup:
        df = df.drop_duplicates()
    return df.reset_index(drop=True)


def xy(df: pd.DataFrame):
    return df.drop(TARGET, axis=1), df[TARGET].astype(int)


def original_split(df: pd.DataFrame, random_state: int = 42, test_size: float = 0.2, val_frac_of_train: float = 0.5):
    """Original protocol: stratified 80/20 train/test, then train split 50/50 into train/val."""
    train_df, test_df = train_test_split(df, test_size=test_size, stratify=df[TARGET], random_state=random_state)
    tr_df, val_df = train_test_split(train_df, test_size=val_frac_of_train, stratify=train_df[TARGET],
                                     random_state=random_state)
    return tr_df, val_df, test_df
