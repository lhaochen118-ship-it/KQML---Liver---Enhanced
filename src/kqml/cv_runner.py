"""Repeated stratified CV runner for KQML-Liver variants (P2.2 sensitivity, P2.3 ablation).

Protocol (provisional, pre-G1):
  outer: RepeatedStratifiedKFold(5 folds x R repeats) on the chosen data branch;
  inner: the outer-train part is split train/val (stratified, frac `val_frac`, default 0.5 as the original);
  all preprocessing fit on inner-train only; the outer test fold is used ONLY for final evaluation.
  Each training run records two states: 'last' (fixed epochs, original) and 'best_val' (min val loss);
  two thresholds: 0.5 (original) and Youden on the inner validation set.
Results are appended as JSON lines (resumable: completed (config, branch, repeat, fold) keys are skipped).
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
import torch
from sklearn.model_selection import RepeatedStratifiedKFold, train_test_split

from .data import load_ilpd, xy
from .features import FeaturePipeline
from .metrics import all_metrics, youden_threshold
from .models import HybridModel, count_params
from .train import ens_weights, predict, seed_everything, train_model

DEFAULT = dict(backbone="kan", head="pqc", latent_dim=1, feat_mode="proj", feat_transform="xcosx", psi=0.502,
               epochs=223, weighting="batch_mean_bug", n_qaoa_layers=13, n_basic_layers=2, fourier_degree=14,
               val_frac=0.5, lr=1e-3, kan_fast=True, pqc_backend="torch")


def fold_indices(y, n_repeats=5, seed=2026):
    rskf = RepeatedStratifiedKFold(n_splits=5, n_repeats=n_repeats, random_state=seed)
    return [(i // 5, i % 5, tr, te) for i, (tr, te) in enumerate(rskf.split(np.zeros(len(y)), y))]


def run_one(cfg: dict, branch: str, rep: int, fold: int, tr_idx, te_idx, seed: int) -> dict:
    torch.set_num_threads(1)
    c = {**DEFAULT, **cfg}
    df = load_ilpd(drop_18=(branch == "drop18"), dedup=True)
    outer_tr, te = df.iloc[tr_idx], df.iloc[te_idx]
    in_tr, in_va = train_test_split(outer_tr, test_size=c["val_frac"], stratify=outer_tr["Sickness"],
                                    random_state=seed)
    (Xtr, ytr), (Xva, yva), (Xte, yte) = xy(in_tr), xy(in_va), xy(te)
    seed_everything(seed)
    fp = FeaturePipeline(mode=c["feat_mode"], transform=c["feat_transform"], psi=c["psi"]).fit(Xtr, ytr)
    Y = lambda y: torch.tensor(y.values, dtype=torch.float32).unsqueeze(1)  # noqa: E731
    X_tr, X_va, X_te = fp.transform_torch(Xtr), fp.transform_torch(Xva), fp.transform_torch(Xte)
    model = HybridModel(X_tr.shape[1], latent_dim=c["latent_dim"], backbone=c["backbone"], head=c["head"],
                        seed=seed, n_qaoa_layers=c["n_qaoa_layers"], n_basic_layers=c["n_basic_layers"],
                        fourier_degree=c["fourier_degree"], kan_fast=c["kan_fast"],
                        pqc_backend=c["pqc_backend"])
    t0 = time.time()
    # train with best-state tracking but without stopping, so both 'last' and 'best_val' are available
    model, hist = train_model(model, X_tr, Y(ytr), X_va, Y(yva), epochs=c["epochs"], lr=c["lr"],
                              class_weights=ens_weights(ytr.values), weighting=c["weighting"],
                              early_stopping="val_loss", patience=10 ** 9, return_last=True)
    out = {"branch": branch, "rep": rep, "fold": fold, "seed": seed, "n_params": count_params(model),
           "train_seconds": time.time() - t0, "best_epoch": hist.get("best_epoch")}
    for state in ("last", "best_val"):
        model.load_state_dict(hist["states"][state])
        p_va, p_te = predict(model, X_va), predict(model, X_te)
        thr = youden_threshold(yva.values, p_va)
        out[state] = {"thr0.5": all_metrics(yte.values, p_te, 0.5), "thr_val_youden": all_metrics(yte.values, p_te, thr)}
    return out


def run_config(name: str, cfg: dict, branches=("drop18",), n_repeats=5, out_dir: Path = Path("."), n_jobs=4,
               shard: tuple[int, int] = (0, 1)):
    """shard=(i, N): run only jobs j with j % N == i (deterministic job order), so N machines can split a config;
    outputs are per-shard files `<name>.shard{i}of{N}.jsonl` (merge = concatenate)."""
    from concurrent.futures import ProcessPoolExecutor, as_completed
    out_path = out_dir / (f"{name}.jsonl" if shard[1] == 1 else f"{name}.shard{shard[0]}of{shard[1]}.jsonl")
    done = set()
    if out_path.exists():
        for line in out_path.read_text().splitlines():
            r = json.loads(line)
            done.add((r["branch"], r["rep"], r["fold"]))
    jobs = []
    for br in branches:
        y = load_ilpd(drop_18=(br == "drop18"))["Sickness"].values
        for rep, fold, tr, te in fold_indices(y, n_repeats):
            jobs.append((br, rep, fold, tr, te, 1000 * rep + fold))
    jobs = [j for k, j in enumerate(jobs) if k % shard[1] == shard[0] and (j[0], j[1], j[2]) not in done]
    with ProcessPoolExecutor(max_workers=n_jobs) as ex, open(out_path, "a") as f:
        futs = [ex.submit(run_one, cfg, br, rep, fold, tr, te, s) for br, rep, fold, tr, te, s in jobs]
        for fu in as_completed(futs):
            r = fu.result()
            r["config"] = name
            r["cfg"] = {**DEFAULT, **cfg}
            f.write(json.dumps(r, default=float) + "\n")
            f.flush()
    return out_path

