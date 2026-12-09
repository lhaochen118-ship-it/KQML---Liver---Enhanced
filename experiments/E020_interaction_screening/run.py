"""E020 — P4.2 interaction screening per dataset (H-S06).

Protocol (xem README.md và config.json; cố định TRƯỚC khi chạy):
  * Outer CV: RepeatedStratifiedKFold(5 folds × n_repeats, random_state=2026) trên y của từng dataset
    (n_repeats = 3 sau khi đo tốc độ; ngoại lệ DS-07/DS-10 = 1 — xem config.json).
  * Preprocessing fit CHỈ trong train fold: impute median (continuous/ordinal) / most_frequent (binary/nominal),
    KHÔNG thêm missing-indicator (tránh khai thác missingness mang thông tin nhãn, vd. HCV-ALP, CKD).
  * Mô hình (siêu tham số cố định, không tuning, không chọn gì trên test fold):
      EBM_main  = ExplainableBoostingClassifier(interactions=0)
      EBM_pair  = ExplainableBoostingClassifier(interactions=10)   (cùng random_state → main stage giống hệt)
      LR        = one-hot(nominal) + StandardScaler + LogisticRegression(L2, C=1)
      HGB_add   = HistGradientBoostingClassifier(interaction_cst="no_interactions")  (GBDT cộng tính)
      HGB_full  = HistGradientBoostingClassifier() (cùng siêu tham số, không ràng buộc interaction)
  * Contrast chính: ΔAUROC = EBM_pair − EBM_main; phụ: HGB_full − HGB_add, HGB_full − LR, EBM_main − LR;
    Δlog-loss (main − pair; dương = pair tốt hơn). Corrected resampled t-test (Nadeau & Bengio 2003):
    var_corr = (1/J + n_test/n_train)·s², J = 25, df = 24.
  * Mô tả (full-data fit, KHÔNG dùng cho suy luận/selection): EBM_pair term importance (top pairs, pair share);
    Friedman H² (Friedman & Popescu 2008) cho top-5 cặp EBM trên HGB_full fit toàn bộ dữ liệu (logit,
    subsample ≤ 300 dòng); tần suất mỗi cặp được EBM chọn qua 25 fold.
Usage: .venv/bin/python experiments/E020_interaction_screening/run.py [n_workers=2] [--summarize-only]
"""
from __future__ import annotations

import json
import os
import sys
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
warnings.filterwarnings("ignore")
CFG = json.loads((HERE / "config.json").read_text())


def fold_indices(y, n_repeats=None):
    from sklearn.model_selection import RepeatedStratifiedKFold
    rskf = RepeatedStratifiedKFold(n_splits=CFG["n_splits"], n_repeats=n_repeats or CFG["n_repeats"],
                                   random_state=CFG["seed"])
    return [(i // CFG["n_splits"], i % CFG["n_splits"], tr, te) for i, (tr, te) in enumerate(rskf.split(np.zeros(len(y)), y))]


def impute_fit(X, meta):
    """Fit imputation values on the TRAIN part only."""
    vals = {}
    for c in X.columns:
        s = X[c].dropna()
        if c in meta["binary"] or c in meta["nominal"]:
            vals[c] = float(s.mode().sort_values().iloc[0])
        else:
            vals[c] = float(s.median())
    return vals


def models(meta, cols, seed):
    from interpret.glassbox import ExplainableBoostingClassifier
    from sklearn.compose import ColumnTransformer
    from sklearn.ensemble import HistGradientBoostingClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import Pipeline
    from sklearn.preprocessing import OneHotEncoder, StandardScaler
    ft = ["nominal" if c in meta["nominal"] else "continuous" for c in cols]
    e = CFG["ebm"]
    nom = [c for c in cols if c in meta["nominal"]]
    oth = [c for c in cols if c not in nom]
    ct = ColumnTransformer([("num", StandardScaler(), oth)] +
                           ([("nom", OneHotEncoder(handle_unknown="ignore"), nom)] if nom else []))
    h = CFG["hgb"]
    cat_mask = [c in meta["nominal"] for c in cols]
    mk_hgb = lambda cst: HistGradientBoostingClassifier(  # noqa: E731
        learning_rate=h["learning_rate"], max_iter=h["max_iter"], max_leaf_nodes=h["max_leaf_nodes"],
        min_samples_leaf=h["min_samples_leaf"], l2_regularization=h["l2_regularization"],
        early_stopping=True, validation_fraction=h["validation_fraction"], n_iter_no_change=h["n_iter_no_change"],
        categorical_features=cat_mask if any(cat_mask) else None, interaction_cst=cst, random_state=seed)
    return {
        "EBM_main": ExplainableBoostingClassifier(interactions=0, outer_bags=e["outer_bags"], random_state=seed,
                                                  n_jobs=1, feature_types=ft),
        "EBM_pair": ExplainableBoostingClassifier(interactions=e["interactions"], outer_bags=e["outer_bags"],
                                                  random_state=seed, n_jobs=1, feature_types=ft),
        "LR": Pipeline([("ct", ct), ("clf", LogisticRegression(C=CFG["lr_C"], max_iter=5000))]),
        "HGB_add": mk_hgb("no_interactions"),
        "HGB_full": mk_hgb(None),
    }


def job(args):
    ds, rep, fold, tr, te = args
    from sklearn.metrics import brier_score_loss, log_loss, roc_auc_score
    from datasets.loaders import load
    X, y, meta = load(ds)
    Xtr, Xte, ytr, yte = X.iloc[tr], X.iloc[te], y.iloc[tr].values, y.iloc[te].values
    vals = impute_fit(Xtr, meta)
    Xtr, Xte = Xtr.fillna(vals), Xte.fillna(vals)
    seed = 1000 * rep + fold
    out = {"ds": ds, "rep": rep, "fold": fold, "seed": seed, "n_train": len(tr), "n_test": len(te), "metrics": {},
           "seconds": {}}
    for name, mdl in models(meta, list(X.columns), seed).items():
        t0 = time.time()
        mdl.fit(Xtr, ytr)
        p = np.clip(mdl.predict_proba(Xte)[:, 1], 1e-6, 1 - 1e-6)
        out["seconds"][name] = round(time.time() - t0, 2)
        out["metrics"][name] = {"auroc": roc_auc_score(yte, p), "logloss": log_loss(yte, p, labels=[0, 1]),
                                "brier": brier_score_loss(yte, p)}
        if name == "EBM_pair":
            out["ebm_pairs"] = [n for n in mdl.term_names_ if " & " in n]
        if name == "EBM_main":
            ebm_main_scores = [np.asarray(s) for s in mdl.term_scores_]
        if name == "EBM_pair":
            out["ebm_main_stage_identical"] = bool(all(
                np.allclose(ebm_main_scores[i], mdl.term_scores_[i]) for i in range(X.shape[1])))
    return out


# ------------------------------------------------------------------ statistics
def nb_test(d, n_train, n_test):
    """Corrected resampled t-test (Nadeau & Bengio 2003). Returns mean, se, 95% CI, two-sided p."""
    from scipy import stats
    d = np.asarray(d, float)
    J = len(d)
    var = d.var(ddof=1) * (1.0 / J + n_test / n_train)
    se = float(np.sqrt(var))
    m = float(d.mean())
    tq = stats.t.ppf(0.975, J - 1)
    t = m / se if se > 0 else np.inf * np.sign(m)
    p = float(2 * stats.t.sf(abs(t), J - 1)) if se > 0 else 0.0
    return {"mean": m, "se": se, "ci95": [m - tq * se, m + tq * se], "t": float(t), "p": p, "J": J, "df": J - 1}


def h2_stat(model, X, j, k, n_max, rng):
    """Friedman H^2_jk on the logit scale using the sample itself as the PD grid."""
    idx = rng.choice(len(X), size=min(n_max, len(X)), replace=False)
    Xs = X.iloc[idx].reset_index(drop=True)
    n = len(Xs)
    f = (lambda A: model.decision_function(A))
    big = Xs.loc[np.tile(np.arange(n), n)].reset_index(drop=True)  # row r = sample (r % n)
    rep_i = np.repeat(np.arange(n), n)  # grid point i for block i

    def pd_for(cols):
        B = big.copy()
        for c in cols:
            B[c] = Xs[c].values[rep_i]
        v = f(B).reshape(n, n).mean(axis=1)
        return v - v.mean()
    pjk, pj, pk = pd_for([j, k]), pd_for([j]), pd_for([k])
    den = float((pjk ** 2).sum())
    return float(((pjk - pj - pk) ** 2).sum() / den) if den > 0 else float("nan")


def full_data_descriptive(ds):
    from interpret.glassbox import ExplainableBoostingClassifier
    from sklearn.ensemble import HistGradientBoostingClassifier  # noqa: F401
    from datasets.loaders import load
    X, y, meta = load(ds)
    Xf = X.fillna(impute_fit(X, meta))
    seed = CFG["seed"]
    m = models(meta, list(X.columns), seed)
    ebm: ExplainableBoostingClassifier = m["EBM_pair"].fit(Xf, y.values)
    imp = dict(zip(ebm.term_names_, map(float, ebm.term_importances())))
    pair_imp = {k: v for k, v in imp.items() if " & " in k}
    main_imp = {k: v for k, v in imp.items() if " & " not in k}
    top_pairs = sorted(pair_imp.items(), key=lambda t: -t[1])[:5]
    hgb = m["HGB_full"].fit(Xf, y.values)
    rng = np.random.default_rng(seed)
    hs = {}
    for name, _ in top_pairs:
        a, b = name.split(" & ")
        hs[name] = h2_stat(hgb, Xf, a, b, CFG["h_stat_max_rows"], rng)
    return {"ebm_term_importance_top_mains": dict(sorted(main_imp.items(), key=lambda t: -t[1])[:5]),
            "ebm_top_pairs": dict(top_pairs),
            "ebm_pair_share_of_total_importance": float(sum(pair_imp.values()) / sum(imp.values())),
            "ebm_max_pair_over_max_main": float(max(pair_imp.values(), default=0) / max(main_imp.values())),
            "hgb_full_n_iter": int(hgb.n_iter_),
            "friedman_H2_top_ebm_pairs_on_hgb_full": hs}


def n_rep(ds):
    return CFG.get("n_repeats_override", {}).get(ds) or CFG["n_repeats"]


def summarize(rows, restrict=True):
    """restrict=True: chỉ dùng rep < n_rep(ds) (protocol chính, đồng nhất giữa dataset)."""
    from collections import Counter, defaultdict
    by = defaultdict(list)
    for r in rows:
        if not restrict or r["rep"] < n_rep(r["ds"]):
            by[r["ds"]].append(r)
    contrasts = {"EBM_pair-EBM_main": ("EBM_pair", "EBM_main"), "HGB_full-HGB_add": ("HGB_full", "HGB_add"),
                 "HGB_full-LR": ("HGB_full", "LR"), "EBM_main-LR": ("EBM_main", "LR"),
                 "EBM_pair-HGB_full": ("EBM_pair", "HGB_full")}
    res = {}
    for ds, rs in by.items():
        rs = sorted(rs, key=lambda r: (r["rep"], r["fold"]))
        ntr, nte = float(np.mean([r["n_train"] for r in rs])), float(np.mean([r["n_test"] for r in rs]))
        d = {"n_folds": len(rs), "mean": {}, "contrasts_auroc": {}, "contrasts_logloss_gain": {}}
        for mname in rs[0]["metrics"]:
            d["mean"][mname] = {k: float(np.mean([r["metrics"][mname][k] for r in rs])) for k in ("auroc", "logloss", "brier")}
        for cname, (a, b) in contrasts.items():
            da = [r["metrics"][a]["auroc"] - r["metrics"][b]["auroc"] for r in rs]
            dl = [r["metrics"][b]["logloss"] - r["metrics"][a]["logloss"] for r in rs]  # >0: a better
            d["contrasts_auroc"][cname] = nb_test(da, ntr, nte)
            d["contrasts_logloss_gain"][cname] = nb_test(dl, ntr, nte)
        cnt = Counter(p for r in rs for p in r.get("ebm_pairs", []))
        d["ebm_pair_selection_frequency_top10"] = {k: v / len(rs) for k, v in cnt.most_common(10)}
        d["ebm_main_stage_identical_all_folds"] = all(r.get("ebm_main_stage_identical", False) for r in rs)
        d["seconds_mean"] = {k: float(np.mean([r["seconds"][k] for r in rs])) for k in rs[0]["seconds"]}
        res[ds] = d
    return res


def verdict(d, sesoi):
    ebm = d["contrasts_auroc"]["EBM_pair-EBM_main"]
    ebm_ll = d["contrasts_logloss_gain"]["EBM_pair-EBM_main"]
    hgb = d["contrasts_auroc"]["HGB_full-HGB_add"]
    hgb_ll = d["contrasts_logloss_gain"]["HGB_full-HGB_add"]
    if d["mean"]["EBM_main"]["auroc"] >= CFG["ceiling_auroc"]:
        return "ceiling (EBM_main AUROC ≥ %.2f; Δ không thông tin)" % CFG["ceiling_auroc"]
    ebm_pos = ebm["ci95"][0] > 0 or ebm_ll["ci95"][0] > 0
    hgb_pos = hgb["ci95"][0] > 0 or hgb_ll["ci95"][0] > 0
    if ebm_pos and hgb_pos:
        return "interaction evidence (cả EBM và HGB)"
    if ebm_pos or hgb_pos:
        return "weak/partial evidence (" + ("EBM" if ebm_pos else "HGB") + " only)"
    if ebm["ci95"][1] < sesoi and hgb["ci95"][1] < sesoi:
        return "additive-consistent (CI trên của cả hai Δ < %.3f)" % sesoi
    return "inconclusive (CI rộng)"


def rank_intervals(summary, key="EBM_pair-EBM_main", n_sim=20000, seed=2026):
    from scipy import stats
    rng = np.random.default_rng(seed)
    dss = list(summary)
    draws = np.column_stack([
        summary[ds]["contrasts_auroc"][key]["mean"] + summary[ds]["contrasts_auroc"][key]["se"] *
        stats.t.rvs(summary[ds]["contrasts_auroc"][key]["df"], size=n_sim, random_state=rng) for ds in dss])
    ranks = (-draws).argsort(axis=1).argsort(axis=1) + 1  # 1 = largest Δ
    return {ds: {"median_rank": float(np.median(ranks[:, i])), "rank_90pct": [float(np.percentile(ranks[:, i], 5)),
                                                                               float(np.percentile(ranks[:, i], 95))]}
            for i, ds in enumerate(dss)}


if __name__ == "__main__":
    from datasets.loaders import load
    n_workers = int(next((a for a in sys.argv[1:] if a.isdigit()), CFG["n_workers"]))
    out = HERE / "results_folds.jsonl"
    rows = [json.loads(l) for l in out.read_text().splitlines()] if out.exists() else []
    done = {(r["ds"], r["rep"], r["fold"]) for r in rows}
    if "--summarize-only" not in sys.argv:
        jobs = []
        for ds in CFG["datasets"]:
            _, y, _ = load(ds)
            for rep, fold, tr, te in fold_indices(y.values, n_rep(ds)):
                if (ds, rep, fold) not in done:
                    jobs.append((ds, rep, fold, tr, te))
        print(f"[{time.strftime('%H:%M:%S')}] {len(jobs)} fold-jobs, {n_workers} workers", flush=True)
        t0 = time.time()
        with ProcessPoolExecutor(n_workers) as ex, open(out, "a") as f:
            for i, r in enumerate(ex.map(job, jobs, chunksize=1)):
                f.write(json.dumps(r, default=float) + "\n")
                f.flush()
                rows.append(r)
                if (i + 1) % 25 == 0 or i + 1 == len(jobs):
                    print(f"[{time.strftime('%H:%M:%S')}] {i + 1}/{len(jobs)} done ({r['ds']}); "
                          f"elapsed {time.time() - t0:.0f}s; last EBM_pair {r['seconds']['EBM_pair']}s", flush=True)
    summary = summarize(rows)
    extra = summarize(rows, restrict=False)
    for ds in summary:  # dataset có nhiều fold hơn protocol chính (chạy trước khi giảm repeats)
        if extra[ds]["n_folds"] > summary[ds]["n_folds"]:
            summary[ds]["sensitivity_all_folds"] = {k: extra[ds][k] for k in ("n_folds", "mean", "contrasts_auroc",
                                                                                "contrasts_logloss_gain")}
    print(f"[{time.strftime('%H:%M:%S')}] full-data descriptive fits", flush=True)
    for ds in summary:
        summary[ds]["full_data_descriptive"] = full_data_descriptive(ds)
        summary[ds]["verdict"] = verdict(summary[ds], CFG["sesoi_auroc"])
    ri = rank_intervals(summary)
    for ds in summary:
        summary[ds]["rank_EBM_delta_auroc"] = ri[ds]
    res = {"experiment": "E020_interaction_screening", "config": CFG, "datasets": summary}
    try:
        import interpret
        import sklearn
        res["versions"] = {"interpret": interpret.__version__, "sklearn": sklearn.__version__, "numpy": np.__version__,
                           "python": sys.version.split()[0]}
    except Exception:  # pragma: no cover
        pass
    (HERE / "results.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=float))
    print(f"[{time.strftime('%H:%M:%S')}] wrote results.json", flush=True)
    for ds, d in sorted(summary.items(), key=lambda t: -t[1]["contrasts_auroc"]["EBM_pair-EBM_main"]["mean"]):
        c = d["contrasts_auroc"]["EBM_pair-EBM_main"]
        h = d["contrasts_auroc"]["HGB_full-HGB_add"]
        print(f"{ds:14s} EBMmain {d['mean']['EBM_main']['auroc']:.3f} Δebm {c['mean']:+.4f} "
              f"[{c['ci95'][0]:+.4f},{c['ci95'][1]:+.4f}] Δhgb {h['mean']:+.4f} [{h['ci95'][0]:+.4f},{h['ci95'][1]:+.4f}] "
              f"share {d['full_data_descriptive']['ebm_pair_share_of_total_importance']:.3f} | {d['verdict']}")
