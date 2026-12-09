"""E044 — X-3 "đóng RQ*-1q có kiểm soát" (H-P01, H-P03; + H-P02 trigger). Development/exploratory real data only.

One unit = (dataset, arm, n, outer repeat) = 5 outer folds x (3 stratified subsample seeds if n < full, else 1).
  outer   : RepeatedStratifiedKFold(5, 5, random_state=2026) on the full dataset (PREREG §3.1); repeat r = folds 5r..5r+4
  DS-18   : training pool = stratified subsample min(n_outer_train, 2000), seed 2026 + outer_fold_id (addendum A2);
            the outer test fold is always complete
  n-sweep : n in {50, 100, 200}: stratified subsample of size n from the training pool, random_state
            3000 + 100 * outer_fold_id + sub (sub = 0, 1, 2), identical for every arm (paired); n = full: whole pool
  inner   : StratifiedKFold(5, shuffle, random_state=2026 + outer_fold_id) on the (subsampled) training set only;
            every config of the arm is fitted on the 5 inner splits (early stopping on inner-val focal loss);
            config chosen by mean inner-val AUROC; threshold = argmax balanced accuracy (= Youden) on the pooled inner
            OOF predictions of the chosen config; refit on the whole training set for median(best inner epoch) epochs
  prep    : fit inside every training set: nominal -> mode impute + one-hot (train levels); other columns -> median
            (binary: mode) impute + missing indicator if train missing rate > 5% (PREREG §3.1); then the original
            KQML projection (src.kqml.features.FeaturePipeline: scaler + PCA7 + FA7 + LDA1, x*cos x, *0.502*pi)
  model   : fixed KQML KAN (heads.E044Model) + link arm; focal loss (alpha .3, gamma 1) + ENS weights exactly as
            src.kqml.train (batch_mean_bug); Adam lr 1e-3 for KAN + fc_out, batch 32, <= 223 epochs, patience 20
Output: runs/<dataset>_<arm>_n<n>_r<repeat>.jsonl, one row per (fold, sub); inner-fit cache in runs/cache/ (resume).
Usage : python run.py <dataset> <arm> <n|full> <repeat 0-4> [cpu]
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time
import warnings
from collections import deque
from concurrent.futures import FIRST_COMPLETED, Future, ProcessPoolExecutor, wait
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
warnings.filterwarnings("ignore")

ALLOWED = ("DS-01", "DS-08", "DS-17", "DS-18", "DS-19")  # exploratory + development (PREREG A2)
FORBIDDEN = ("DS-04", "DS-14", "DS-16", "DS-20", "DS-01-keep18")  # confirmatory locked / reserve / D-024
N_VALUES = ("50", "100", "200", "full")
CFG = {
    "version": "E044-v1",
    "outer": {"n_splits": 5, "n_repeats": 5, "random_state": 2026},
    "inner": {"n_splits": 5, "random_state_base": 2026},
    "n_subsamples": 3, "subsample_seed_base": 3000, "ds18_pool": 2000, "ds18_seed_base": 2026,
    "max_epochs": 223, "patience": 20, "batch_size": 32, "lr": 1e-3,
    "focal_alpha": 0.3, "focal_gamma": 1.0, "weighting": "batch_mean_bug",
    "missing_indicator_rate": 0.05,
    # Tuning budget (README "Ngân sách tuning"): K configs for EVERY link arm (pqc, fourier_*); kan_only has no link
    # hyperparameter (1 config). Link-parameter learning rate head_lr in log10 [-3, -1] for every link arm (both PQC
    # and FourierLink are head-lr sensitive, calibration 2026-12-09); Fourier arms cross it with the L2 strength lam
    # (log10 [-2, 0]; 1e-3 is a no-op, 10 collapses the link): pqc = K log-spaced head_lr; fourier = n_h x (K / n_h)
    # grid. K = 6 -> pqc {1e-3 .. 1e-1} x 6; fourier {1e-3, 1e-2, 1e-1} x {1e-2, 1}.
    "K": 6,
    "grids": {"head_lr_log10": [-3.0, -1.0], "lam_log10": [-2.0, 0.0], "fourier_n_head_lr": {"20": 4, "default": 3}},
}
CFG_HASH = hashlib.sha256(json.dumps(CFG, sort_keys=True).encode()).hexdigest()[:12]


def arm_configs(arm: str, K: int | None = None) -> list[dict]:
    K = K or CFG["K"]
    g = CFG["grids"]
    if arm == "pqc":
        return [{"head_lr": float(v), "lam": 0.0} for v in np.logspace(*g["head_lr_log10"], K)]
    if arm.startswith("fourier"):
        n_h = g["fourier_n_head_lr"].get(str(K), g["fourier_n_head_lr"]["default"])
        if K % n_h:
            raise ValueError(f"K={K} must be a multiple of {n_h} for the Fourier (head_lr x lam) grid")
        n_l = K // n_h
        lams = np.logspace(*g["lam_log10"], n_l) if n_l > 1 else [10 ** np.mean(g["lam_log10"])]
        return [{"head_lr": float(h), "lam": float(lam)} for h in np.logspace(*g["head_lr_log10"], n_h) for lam in lams]
    if arm == "kan_only":
        return [{"head_lr": CFG["lr"], "lam": 0.0}]  # no link hyperparameter
    raise ValueError(arm)


# --------------------------------------------------------------------------- data & preprocessing
_DATA: dict = {}


def get_data(ds: str):
    if ds not in _DATA:
        from datasets.loaders import load
        X, y, meta = load(ds)
        _DATA[ds] = (X, y.values.astype(int), meta)
    return _DATA[ds]


class Prep:
    """PREREG §3.1 imputation / indicators / one-hot, then the original KQML projection pipeline."""

    def fit(self, X, y, meta):
        from src.kqml.features import FeaturePipeline
        self.nom = [c for c in X.columns if c in meta["nominal"]]
        self.oth = [c for c in X.columns if c not in self.nom]
        self.fill, self.levels, self.ind = {}, {}, []
        for c in X.columns:
            s = X[c].dropna()
            if c in self.nom or c in meta["binary"]:
                self.fill[c] = float(s.mode().sort_values().iloc[0]) if len(s) else 0.0
            else:
                self.fill[c] = float(s.median()) if len(s) else 0.0
            if X[c].isna().mean() > CFG["missing_indicator_rate"]:
                self.ind.append(c)
        for c in self.nom:
            self.levels[c] = sorted(X[c].fillna(self.fill[c]).unique())
        A = self._design(X)
        self.fp = FeaturePipeline(mode="proj", transform="xcosx", psi=0.502).fit(A, y)
        return self

    def _design(self, X):
        cols = []
        Xf = X.fillna(self.fill)
        for c in self.oth:
            cols.append(Xf[c].values)
        for c in self.nom:
            for lv in self.levels[c]:
                cols.append((Xf[c].values == lv).astype(float))
        for c in self.ind:
            cols.append(X[c].isna().values.astype(float))
        return np.column_stack(cols).astype(float)

    def transform(self, X):
        return self.fp.transform_torch(self._design(X))


# --------------------------------------------------------------------------- one fit
def _metrics(y, p, thr):
    from sklearn.metrics import (average_precision_score, balanced_accuracy_score, brier_score_loss, log_loss,
                                 roc_auc_score)
    p = np.clip(np.asarray(p, float), 1e-7, 1 - 1e-7)
    out = {"auroc": float(roc_auc_score(y, p)), "brier": float(brier_score_loss(y, p)),
           "logloss": float(log_loss(y, p, labels=[0, 1])), "auprc": float(average_precision_score(y, p)),
           "bacc": float(balanced_accuracy_score(y, (p >= thr).astype(int))),
           "bacc_thr05": float(balanced_accuracy_score(y, (p >= 0.5).astype(int))), "threshold": float(thr)}
    # ECE, 15 equal-mass bins (PREREG §3.2 (4))
    order = np.argsort(p)
    e = 0.0
    for b in np.array_split(order, 15):
        if len(b):
            e += len(b) / len(p) * abs(p[b].mean() - y[b].mean())
    out["ece15"] = float(e)
    return out


def fit_task(task: dict) -> dict:
    """task: ds, arm, cfg, seed, tr (idx), va (idx|None), te (idx|None), epochs (int|None for early stopping)."""
    import torch
    from sklearn.metrics import roc_auc_score
    from torch.utils.data import DataLoader, TensorDataset

    from heads import E044Model, load_prior
    from src.kqml.train import BinaryFocalLoss, _batch_loss, ens_weights, seed_everything
    torch.set_num_threads(1)
    t0, c0 = time.time(), time.process_time()
    X, y, meta = get_data(task["ds"])
    tr, va, te = task["tr"], task.get("va"), task.get("te")
    prep = Prep().fit(X.iloc[tr], y[tr], meta)
    Xtr = prep.transform(X.iloc[tr])
    ytr = torch.tensor(y[tr], dtype=torch.float32).unsqueeze(1)
    arm, cfg, seed = task["arm"], task["cfg"], task["seed"]
    prior = load_prior() if arm in ("fourier_map", "fourier_mapshuf") else None
    model = E044Model(Xtr.shape[1], arm, seed, prior)
    seed_everything(seed)  # identical data order across arms
    groups = [{"params": model.other_parameters(), "lr": CFG["lr"]}]
    if model.head_parameters():
        groups.append({"params": model.head_parameters(), "lr": cfg["head_lr"]})
    opt = torch.optim.Adam(groups)
    crit = BinaryFocalLoss(alpha=CFG["focal_alpha"], gamma=CFG["focal_gamma"], reduction="mean")
    cw = ens_weights(y[tr])
    loader = DataLoader(TensorDataset(Xtr, ytr), batch_size=CFG["batch_size"], shuffle=True)
    if va is not None:
        Xva = prep.transform(X.iloc[va])
        yva_t = torch.tensor(y[va], dtype=torch.float32).unsqueeze(1)
    n_ep = task["epochs"] or CFG["max_epochs"]
    best, best_state, best_ep, bad, ep_done = np.inf, None, 0, 0, 0
    lam = cfg["lam"]
    for ep in range(n_ep):
        model.train()
        for xb, yb in loader:
            opt.zero_grad()
            loss = _batch_loss(crit, model(xb), yb, cw, CFG["weighting"])
            pen = model.penalty()
            if pen is not None and lam > 0:
                loss = loss + lam * pen
            loss.backward()
            opt.step()
        ep_done = ep + 1
        if task["epochs"] is None:  # early stopping on inner-val focal loss (unpenalised, unweighted: same argmin)
            model.eval()
            with torch.no_grad():
                vl = float(crit(model(Xva), yva_t))
            if vl < best - 1e-6:
                best, best_ep, bad = vl, ep + 1, 0
                best_state = {k: v.detach().clone() for k, v in model.state_dict().items()}
            else:
                bad += 1
                if bad >= CFG["patience"]:
                    break
    if best_state is not None:
        model.load_state_dict(best_state)
    model.eval()
    out = {"key": task["key"], "epochs_run": ep_done, "seconds": time.time() - t0,
           "cpu_seconds": time.process_time() - c0, "n_features": int(Xtr.shape[1])}
    with torch.no_grad():
        if va is not None:
            pva = model(Xva).numpy().ravel().astype(float)
            out.update(best_epoch=best_ep, val_idx=[int(i) for i in va], val_pred=[float(v) for v in pva],
                       val_auroc=float(roc_auc_score(y[va], pva)) if len(set(y[va])) == 2 else float("nan"),
                       val_loss=best)
        if te is not None:
            Xte = prep.transform(X.iloc[te])
            pte = model(Xte).numpy().ravel().astype(float)
            out["test_metrics"] = _metrics(y[te], pte, task["thr"])
            zte = model.latent(Xte).numpy().ravel()
            out["z_test"] = {"min": float(zte.min()), "max": float(zte.max()), "std": float(zte.std())}
            out["link_coef"] = model.effective_link_coeffs()
            out["fc_out"] = [float(model.fc_out.weight.item()), float(model.fc_out.bias.item())]
            out["n_params"] = int(sum(p.numel() for p in model.parameters() if p.requires_grad))
    return out


# --------------------------------------------------------------------------- unit orchestration
def outer_folds(y):
    from sklearn.model_selection import RepeatedStratifiedKFold
    o = CFG["outer"]
    rskf = RepeatedStratifiedKFold(n_splits=o["n_splits"], n_repeats=o["n_repeats"], random_state=o["random_state"])
    return [(i // 5, i % 5, tr, te) for i, (tr, te) in enumerate(rskf.split(np.zeros(len(y)), y))]


def training_set(ds, y, tr, ofid, n, sub):
    from sklearn.model_selection import train_test_split
    pool = np.asarray(tr)
    if ds == "DS-18" and len(pool) > CFG["ds18_pool"]:  # addendum A2
        pool, _ = train_test_split(pool, train_size=CFG["ds18_pool"], stratify=y[pool],
                                   random_state=CFG["ds18_seed_base"] + ofid)
    if n == "full":
        return np.sort(pool)
    n = int(n)
    if n >= len(pool):
        raise ValueError(f"n={n} >= training pool {len(pool)}")
    s, _ = train_test_split(pool, train_size=n, stratify=y[pool],
                            random_state=CFG["subsample_seed_base"] + 100 * ofid + sub)
    return np.sort(s)


def inner_splits(y, idx, ofid):
    from sklearn.model_selection import StratifiedKFold
    skf = StratifiedKFold(n_splits=CFG["inner"]["n_splits"], shuffle=True,
                          random_state=CFG["inner"]["random_state_base"] + ofid)
    return [(idx[a], idx[b]) for a, b in skf.split(np.zeros(len(idx)), y[idx])]


def youden_thr(yv, pv):
    from sklearn.metrics import roc_curve
    fpr, tpr, thr = roc_curve(yv, pv)
    t = float(thr[np.argmax(tpr - fpr)])
    return min(t, 1.0)  # roc_curve's first threshold is +inf-like


class _Serial:  # executor shim for cpu == 1 (same code path, easier debugging)
    def submit(self, fn, arg):
        f = Future()
        f.set_result(fn(arg))
        return f

    def shutdown(self, *a, **k):
        pass


def run_unit(ds: str, arm: str, n: str, rep: int, cpu: int = 1, out_dir: Path | None = None, K: int | None = None):
    from heads import ARMS
    if ds in FORBIDDEN or ds not in ALLOWED:
        raise SystemExit(f"{ds} not allowed in E044 (allowed: {ALLOWED}; confirmatory/reserve locked)")
    if arm not in ARMS or n not in N_VALUES or not 0 <= rep < CFG["outer"]["n_repeats"]:
        raise SystemExit(f"bad unit {ds} {arm} {n} {rep}")
    configs = arm_configs(arm, K)
    out_dir = Path(out_dir or os.environ.get("E044_RUNS_DIR", HERE / "runs"))
    (out_dir / "cache").mkdir(parents=True, exist_ok=True)
    unit = f"{ds}_{arm}_n{n}_r{rep}"
    out_path, cache_path = out_dir / f"{unit}.jsonl", out_dir / "cache" / f"{unit}.inner.jsonl"
    done = set()
    if out_path.exists():
        for line in out_path.read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                done.add((r["fold"], r["sub"]))
    cache = {}
    if cache_path.exists():
        for line in cache_path.read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                if r.get("cfg_hash") == CFG_HASH and r.get("n_configs") == len(configs):
                    cache[tuple(r["key"])] = r
    X, y, meta = get_data(ds)
    folds = [f for f in outer_folds(y) if f[0] == rep]
    subs = range(CFG["n_subsamples"]) if n != "full" else [0]
    plan = {}
    for _, fold, tr, te in folds:
        ofid = 5 * rep + fold
        for sub in subs:
            if (fold, sub) in done:
                continue
            idx = training_set(ds, y, tr, ofid, n, sub)
            plan[(fold, sub)] = dict(ofid=ofid, idx=idx, te=np.asarray(te), seed=1000 * rep + 10 * fold + sub,
                                     inner=inner_splits(y, idx, ofid), res={}, t0=time.time())
    print(f"[E044] {unit}: {len(plan)} (fold,sub) to run, {len(done)} done, K={len(configs)}, cpu={cpu}", flush=True)
    if not plan:
        return out_path
    ex = ProcessPoolExecutor(max_workers=cpu) if cpu > 1 else _Serial()
    pending: dict = {}

    def submit(task):
        pending[ex.submit(fit_task, task)] = task

    # inner tasks are submitted lazily (<= 2 * cpu in flight) so that a (fold, sub) refit starts as soon as its inner
    # fits are done and rows are written progressively (a job killed by timeout keeps its finished rows)
    todo = deque()
    for (fold, sub), p in plan.items():
        for ci, cfg in enumerate(configs):
            for j, (a, b) in enumerate(p["inner"]):
                key = (fold, sub, ci, j)
                if key in cache:
                    p["res"][key] = cache[key]
                    continue
                todo.append(dict(key=key, ds=ds, arm=arm, cfg=cfg, seed=p["seed"], tr=a, va=b, te=None, epochs=None))

    def fill():
        while todo and len(pending) < 2 * cpu:
            submit(todo.popleft())

    def maybe_refit(fold, sub):
        p = plan[(fold, sub)]
        if p.get("refit_submitted") or len(p["res"]) < len(configs) * len(p["inner"]):
            return
        summ = []
        for ci in range(len(configs)):
            rs = [p["res"][(fold, sub, ci, j)] for j in range(len(p["inner"]))]
            vi = np.concatenate([r["val_idx"] for r in rs])
            vp = np.concatenate([r["val_pred"] for r in rs])
            summ.append({"cfg": configs[ci], "mean_val_auroc": float(np.nanmean([r["val_auroc"] for r in rs])),
                         "oof_auroc": float(_metrics(y[vi], vp, 0.5)["auroc"]),
                         "mean_val_loss": float(np.mean([r["val_loss"] for r in rs])),
                         "best_epochs": [r["best_epoch"] for r in rs], "_vi": vi, "_vp": vp,
                         "seconds": float(sum(r["seconds"] for r in rs)),
                         "cpu_seconds": float(sum(r.get("cpu_seconds", float("nan")) for r in rs))})
        ci = int(np.nanargmax([s["mean_val_auroc"] for s in summ]))  # ties -> first (grid order)
        ch = summ[ci]
        thr = youden_thr(y[ch["_vi"]], ch["_vp"])
        ep = max(1, int(round(float(np.median(ch["best_epochs"])))))
        p.update(chosen=ci, thr=thr, refit_epochs=ep, summ=summ, refit_submitted=True)
        submit(dict(key=(fold, sub, "refit"), ds=ds, arm=arm, cfg=configs[ci], seed=p["seed"], tr=p["idx"], va=None,
                    te=p["te"], epochs=ep, thr=thr))

    for (fold, sub) in plan:
        maybe_refit(fold, sub)
    fill()
    with open(out_path, "a") as fo, open(cache_path, "a") as fc:
        while pending:
            fin, _ = wait(list(pending), return_when=FIRST_COMPLETED)
            for fu in fin:
                task = pending.pop(fu)
                r = fu.result()
                fold, sub = task["key"][0], task["key"][1]
                p = plan[(fold, sub)]
                if task["key"][2] != "refit":
                    r.update(cfg_hash=CFG_HASH, n_configs=len(configs), key=list(task["key"]))
                    fc.write(json.dumps(r) + "\n")
                    fc.flush()
                    p["res"][task["key"]] = r
                    maybe_refit(fold, sub)
                    fill()
                    continue
                row = {"dataset": ds, "arm": arm, "n": n, "rep": rep, "fold": fold, "sub": sub,
                       "outer_fold_id": p["ofid"], "seed": p["seed"], "n_train": int(len(p["idx"])),
                       "n_test": int(len(p["te"])), "n_pos_train": int(y[p["idx"]].sum()),
                       "K": len(configs), "configs": configs, "chosen": p["chosen"], "chosen_cfg": configs[p["chosen"]],
                       "inner": [{k: v for k, v in s.items() if not k.startswith("_")} for s in p["summ"]],
                       "threshold": p["thr"], "refit_epochs": p["refit_epochs"], **r["test_metrics"],
                       "z_test": r["z_test"], "link_coef": r["link_coef"], "fc_out": r["fc_out"],
                       "n_params": r["n_params"], "n_features": r["n_features"],
                       "refit_seconds": r["seconds"],
                       "fit_seconds": r["seconds"] + sum(s["seconds"] for s in p["summ"]),
                       "cpu_seconds": r.get("cpu_seconds", float("nan")) + sum(s["cpu_seconds"] for s in p["summ"]),
                       "wall_seconds": time.time() - p["t0"], "cfg_hash": CFG_HASH, "version": CFG["version"]}
                fo.write(json.dumps(row) + "\n")
                fo.flush()
                print(f"[E044] {unit} fold={fold} sub={sub} auroc={row['auroc']:.4f} chosen={p['chosen']} "
                      f"ep={p['refit_epochs']} cpu_s={row['cpu_seconds']:.1f}", flush=True)
                fill()
    ex.shutdown(wait=True)
    return out_path


if __name__ == "__main__":
    if len(sys.argv) < 5:
        raise SystemExit(__doc__)
    ds_, arm_, n_, rep_ = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    cpu_ = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    K_ = int(os.environ["E044_K"]) if os.environ.get("E044_K") else None  # smoke/debug only; recorded in rows
    t = time.time()
    run_unit(ds_, arm_, n_, rep_, cpu_, K=K_)
    print(f"[E044] done in {time.time() - t:.1f}s", flush=True)
