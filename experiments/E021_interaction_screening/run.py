"""E021 — P4.2 interaction screening per dataset (H-S06: interaction signal in public liver data is weak).

Per outer fold (RepeatedStratifiedKFold 5x5, seed 2026): fit EBM main-effects-only (interactions=0) and EBM with
up to 10 pairwise terms (FAST selection inside the training fold), same seed; record test AUROC of both, the
selected pairs and the share of total term importance carried by pairs. Paired dAUROC (corrected resampled t)
is the 'interaction gain' used to rank datasets by interaction richness. Nothing here selects a final model.
Usage: python run.py <dataset> [n_jobs]      (datasets: src/kqml/datasets_ext.py DATASETS)  — resume-safe.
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


def job(args):
    name, rep, fold, tr, te = args
    from interpret.glassbox import ExplainableBoostingClassifier
    from sklearn.metrics import roc_auc_score
    from src.kqml.datasets_ext import load_dataset
    X, y = load_dataset(name)
    Xtr, Xte, ytr, yte = X.iloc[tr], X.iloc[te], y.iloc[tr].values, y.iloc[te].values
    seed = 1000 * rep + fold
    out = {"dataset": name, "rep": rep, "fold": fold, "seed": seed, "n_train": len(tr), "n_test": len(te)}
    t0 = time.time()
    for tag, k in (("main", 0), ("pair10", 10)):
        m = ExplainableBoostingClassifier(interactions=k, random_state=seed, n_jobs=1).fit(Xtr, ytr)
        out[f"auroc_{tag}"] = float(roc_auc_score(yte, m.predict_proba(Xte)[:, 1]))
        if k:
            imp = m.term_importances()
            names = m.term_names_
            pairs = [(n, float(v)) for n, v in zip(names, imp) if " & " in n]
            out["pairs"] = pairs
            out["pair_importance_share"] = float(sum(v for _, v in pairs) / max(1e-12, sum(imp)))
    out["seconds"] = time.time() - t0
    return out


if __name__ == "__main__":
    from src.kqml.cv_runner import fold_indices
    from src.kqml.datasets_ext import load_dataset
    name = sys.argv[1]
    n_jobs = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    outdir = Path(__file__).parent / "runs"
    outdir.mkdir(exist_ok=True)
    out = outdir / f"{name}.jsonl"
    done = {(r["rep"], r["fold"]) for r in map(json.loads, out.read_text().splitlines())} if out.exists() else set()
    _, y = load_dataset(name)
    jobs = [(name, rep, fold, tr, te) for rep, fold, tr, te in fold_indices(y.values, 5) if (rep, fold) not in done]
    with ProcessPoolExecutor(n_jobs) as ex, open(out, "a") as f:
        for r in ex.map(job, jobs):
            f.write(json.dumps(r) + "\n")
            f.flush()
    _ = np
