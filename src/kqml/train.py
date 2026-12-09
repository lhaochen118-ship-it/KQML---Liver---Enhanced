"""Training loop of KQML-Liver (cells 28, 34, 38-41) with controlled deviations for ablation."""
from __future__ import annotations

import copy
import random
import time

import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset


def seed_everything(seed: int):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False


class BinaryFocalLoss(nn.Module):
    """Verbatim from the notebook. NOTE: reduction='mean' returns a scalar, so the per-sample class
    weights in the original loop only rescale each batch by the mean weight of that batch."""

    def __init__(self, alpha=0.3, gamma=1.0, reduction="mean", eps=1e-7):
        super().__init__()
        self.alpha, self.gamma, self.reduction, self.eps = alpha, gamma, reduction, eps

    def forward(self, y_pred, y_true):
        y_true = y_true.float()
        y_pred = torch.clamp(y_pred, self.eps, 1.0 - self.eps)
        pos = -self.alpha * (1 - y_pred) ** self.gamma * y_true * torch.log(y_pred)
        neg = -(1 - self.alpha) * y_pred ** self.gamma * (1 - y_true) * torch.log(1 - y_pred)
        loss = pos + neg
        if self.reduction == "mean":
            return loss.mean()
        if self.reduction == "none":
            return loss
        return loss.sum()


def ens_weights(y: np.ndarray, beta=0.99, gamma=4.5, alpha_smooth=1.0) -> dict:
    """Cell 34: effective number of samples + power scaling + smoothing + unit-mean normalisation."""
    def en(n):
        return (1 - beta) / (1 - beta ** n)
    w0, w1 = en((y == 0).sum()) ** gamma, en((y == 1).sum()) ** gamma
    w0, w1 = 1 + alpha_smooth * (w0 - 1), 1 + alpha_smooth * (w1 - 1)
    m = (w0 + w1) / 2
    return {0: float(w0 / m), 1: float(w1 / m)}


def _batch_loss(criterion, out, y, cw, weighting):
    if weighting == "batch_mean_bug":  # original behaviour
        raw = criterion(out, y)
        bw = torch.tensor([cw[int(v.item())] for v in y], dtype=torch.float32)
        return (raw * bw.unsqueeze(1)).mean()
    if weighting == "per_sample":  # what the notebook comment intended
        raw = criterion(out, y) if criterion.reduction == "none" else None
        bw = torch.tensor([cw[int(v.item())] for v in y], dtype=torch.float32).unsqueeze(1)
        return (raw * bw).mean()
    return criterion(out, y)  # 'none'


def train_model(model, X_tr, y_tr, X_val, y_val, epochs=223, lr=1e-3, batch_size=32, focal_alpha=0.3,
                focal_gamma=1.0, weighting="batch_mean_bug", class_weights=None, early_stopping=None,
                patience=30, verbose=False, return_last=False):
    """Returns (model, history). early_stopping: None (original: fixed epochs, last state) or 'val_loss'
    (restore best validation-loss state; patience in epochs)."""
    reduction = "none" if weighting == "per_sample" else "mean"
    criterion = BinaryFocalLoss(alpha=focal_alpha, gamma=focal_gamma, reduction=reduction)
    cw = class_weights or {0: 1.0, 1: 1.0}
    opt = torch.optim.Adam(model.parameters(), lr=lr)
    loader = DataLoader(TensorDataset(X_tr, y_tr), batch_size=batch_size, shuffle=True)
    val_loader = DataLoader(TensorDataset(X_val, y_val), batch_size=batch_size, shuffle=False)
    hist = {"train_loss": [], "val_loss": [], "epoch_time": []}
    best, best_state, best_ep, bad = np.inf, None, -1, 0
    for ep in range(epochs):
        t0 = time.time()
        model.train()
        tl = 0.0
        for x, y in loader:
            opt.zero_grad()
            loss = _batch_loss(criterion, model(x), y, cw, weighting)
            loss.backward()
            opt.step()
            tl += loss.item() * x.size(0)
        model.eval()
        vl = 0.0
        with torch.no_grad():
            for x, y in val_loader:
                vl += _batch_loss(criterion, model(x), y, cw, weighting).item() * x.size(0)
        tl /= len(loader.dataset)
        vl /= len(val_loader.dataset)
        hist["train_loss"].append(tl)
        hist["val_loss"].append(vl)
        hist["epoch_time"].append(time.time() - t0)
        if verbose:
            print(f"Epoch {ep + 1}: train_loss={tl:.4f}, val_loss={vl:.4f}")
        if early_stopping == "val_loss":
            if vl < best - 1e-6:
                best, best_state, best_ep, bad = vl, copy.deepcopy(model.state_dict()), ep, 0
            else:
                bad += 1
                if bad >= patience:
                    break
    if early_stopping == "val_loss" and best_state is not None:
        hist["best_epoch"] = best_ep + 1
        if return_last:  # keep both states; caller chooses
            hist["states"] = {"last": copy.deepcopy(model.state_dict()), "best_val": best_state}
        model.load_state_dict(best_state)
    return model, hist


@torch.no_grad()
def predict(model, X) -> np.ndarray:
    model.eval()
    return model(X).numpy().ravel()
