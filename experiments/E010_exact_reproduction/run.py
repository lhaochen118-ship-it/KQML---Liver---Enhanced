"""E010 - P2.1 exact reproduction of KQML-Liver (both notebook versions).

v2026_kaggle  : original/notebooks/kqml-liver.ipynb            (psi=0.502, epochs=223)
v_git_history : original/notebooks/1-82-80_from_git_history.ipynb (psi=0.5,  epochs=200)
Everything else is identical (verified by code diff). Expected (notebook outputs):
  v2026_kaggle : TP81 FN0 TN10 FP20, AUROC 0.6996, Brier 0.1534
  v_git_history: TP81 FN0 TN10 FP20, AUROC 0.6959, Brier 0.1536
"""
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from src.kqml.data import load_ilpd, original_split, xy  # noqa: E402
from src.kqml.features import FeaturePipeline  # noqa: E402
from src.kqml.metrics import all_metrics  # noqa: E402
from src.kqml.models import HybridModel, count_params  # noqa: E402
from src.kqml.train import ens_weights, predict, seed_everything, train_model  # noqa: E402

VARIANTS = {"v2026_kaggle": {"psi": 0.502, "epochs": 223}, "v_git_history": {"psi": 0.5, "epochs": 200}}
EXPECTED = {"v2026_kaggle": {"tp": 81, "fn": 0, "tn": 10, "fp": 20, "auroc": 0.6996, "brier": 0.1534},
            "v_git_history": {"tp": 81, "fn": 0, "tn": 10, "fp": 20, "auroc": 0.6959, "brier": 0.1536}}


def run(variant: str, seed: int = 42, kan_fast: bool = False, pqc_backend: str = "pennylane") -> dict:
    cfg = VARIANTS[variant]
    seed_everything(seed)
    df = load_ilpd(drop_18=True, dedup=True)
    tr, va, te = original_split(df, random_state=42)
    (Xtr, ytr), (Xva, yva), (Xte, yte) = xy(tr), xy(va), xy(te)
    fp = FeaturePipeline(mode="proj", transform="xcosx", psi=cfg["psi"]).fit(Xtr, ytr)
    T = lambda X: fp.transform_torch(X)  # noqa: E731
    Y = lambda y: torch.tensor(y.values, dtype=torch.float32).unsqueeze(1)  # noqa: E731
    X_tr, X_va, X_te = T(Xtr), T(Xva), T(Xte)
    model = HybridModel(X_tr.shape[1], latent_dim=1, backbone="kan", head="pqc", seed=seed, kan_fast=kan_fast,
                        pqc_backend=pqc_backend)
    cw = ens_weights(ytr.values)
    t0 = time.time()
    model, hist = train_model(model, X_tr, Y(ytr), X_va, Y(yva), epochs=cfg["epochs"], class_weights=cw,
                              weighting="batch_mean_bug")
    m = all_metrics(yte.values, predict(model, X_te))
    return {"variant": variant, "seed": seed, "shapes": [list(X_tr.shape), list(X_va.shape), list(X_te.shape)],
            "class_weights": cw, "n_params": count_params(model), "train_seconds": time.time() - t0,
            "val_loss_min_epoch": int(np.argmin(hist["val_loss"]) + 1), "val_loss_min": min(hist["val_loss"]),
            "val_loss_last": hist["val_loss"][-1], "train_loss_first5": hist["train_loss"][:5],
            "val_loss_first5": hist["val_loss"][:5], "test": m, "expected": EXPECTED[variant]}


if __name__ == "__main__":
    # modes: (none) exact original stack | fast: kan_fast | fastsim: kan_fast + pure-torch PQC simulator
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    out = {v: run(v, kan_fast=mode in ("fast", "fastsim"), pqc_backend="torch" if mode == "fastsim" else "pennylane")
           for v in VARIANTS}
    Path(__file__).with_name(f"results_{mode}.json" if mode else "results.json").write_text(json.dumps(out, indent=2, default=float))
    for v, r in out.items():
        t = r["test"]
        print(v, {k: round(t[k], 4) for k in ["auroc", "accuracy", "recall", "specificity", "brier"]},
              {k: t[k] for k in ["tp", "fn", "tn", "fp"]}, "expected", r["expected"],
              "| train_s=%.0f" % r["train_seconds"], "| first5 train", [round(x, 4) for x in r["train_loss_first5"]])
