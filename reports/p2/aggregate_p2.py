"""P2 aggregation: E011/E012 (KQML configs) + E013 (strong baselines) on identical outer folds.

Statistics
- Per (model, branch, state, threshold): mean, SD over the 25 outer folds (5x5 RepeatedStratifiedKFold, seed 2026).
- 95% CI and paired comparisons use the Nadeau-Bengio corrected resampled t statistic
  (variance factor 1/J + n_test/n_train = 1/25 + 1/4), because folds of repeated CV overlap.
- Paired tests: every model vs reference (logreg for baselines-vs-KQML; C00_original for ablations), metric AUROC,
  Holm correction within each family. Only folds present for both models are paired.
Outputs: reports/p2/summary_long.csv, reports/p2/tables.md
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
E011 = ROOT / "experiments/E011_E012_cv_sensitivity_ablation/runs"
E013 = ROOT / "experiments/E013_strong_baselines/results.jsonl"
METRICS = ["auroc", "auprc", "balanced_accuracy", "mcc", "recall", "specificity", "accuracy", "f1", "brier", "ece"]
CORR = 1 / 25 + 1 / 4  # 1/J + n_test/n_train for 5-fold x 5 repeats


def load() -> pd.DataFrame:
    rows = []
    for f in sorted(E011.glob("*.jsonl")):
        for line in open(f):
            r = json.loads(line)
            for state in ("last", "best_val"):
                for thr in ("thr0.5", "thr_val_youden"):
                    rows.append({"family": "kqml", "model": f.name.split(".")[0], "branch": r["branch"], "rep": r["rep"],
                                 "fold": r["fold"], "state": state, "thr": thr, "seconds": r.get("train_seconds"),
                                 "best_epoch": r.get("best_epoch"), "n_params": r.get("n_params"),
                                 **{m: r[state][thr][m] for m in METRICS}})
    if E013.exists():
        for line in open(E013):
            r = json.loads(line)
            for thr in ("thr0.5", "thr_val_youden"):
                rows.append({"family": "baseline", "model": r["model"], "branch": r["branch"], "rep": r["rep"],
                             "fold": r["fold"], "state": "-", "thr": thr, "seconds": r.get("seconds"),
                             **{m: r[thr][m] for m in METRICS}})
    df = pd.DataFrame(rows)
    key = ["family", "model", "branch", "rep", "fold", "state", "thr"]
    n0 = len(df)
    df = df.drop_duplicates(key, keep="first")  # shard files / re-runs must never double count a fold
    if len(df) != n0:
        print(f"[aggregate] dropped {n0 - len(df)} duplicate rows", file=sys.stderr)
    return df


def ci(x: np.ndarray) -> tuple[float, float]:
    x = np.asarray(x, float)
    if len(x) < 2:
        return (np.nan, np.nan)
    se = np.sqrt(CORR * x.var(ddof=1))
    t = stats.t.ppf(0.975, len(x) - 1)
    return x.mean() - t * se, x.mean() + t * se


def corrected_paired(a: pd.Series, b: pd.Series) -> tuple[float, float, int]:
    d = (a - b).dropna()
    n = len(d)
    if n < 2 or d.var(ddof=1) == 0:
        return (d.mean() if n else np.nan, np.nan, n)
    t = d.mean() / np.sqrt(CORR * d.var(ddof=1))
    return d.mean(), 2 * stats.t.sf(abs(t), n - 1), n


def holm(p: list[float]) -> list[float]:
    p = np.asarray(p, float)
    order = np.argsort(np.where(np.isnan(p), np.inf, p))
    adj, run = np.full(len(p), np.nan), 0.0
    m = int(np.sum(~np.isnan(p)))
    for rank, i in enumerate(order):
        if np.isnan(p[i]):
            continue
        run = max(run, min(1.0, (m - rank) * p[i]))
        adj[i] = run
    return list(adj)


def summarize(df: pd.DataFrame) -> pd.DataFrame:
    g = df.groupby(["family", "model", "branch", "state", "thr"])
    rows = []
    for k, d in g:
        row = dict(zip(["family", "model", "branch", "state", "thr"], k), n_folds=len(d))
        for m in METRICS:
            row[m] = d[m].mean()
            row[m + "_sd"] = d[m].std(ddof=1)
            row[m + "_lo"], row[m + "_hi"] = ci(d[m].values)
        row["seconds"] = d["seconds"].mean()
        row["best_epoch_median"] = d["best_epoch"].median() if "best_epoch" in d else np.nan
        rows.append(row)
    return pd.DataFrame(rows)


def series(df, model, branch, state, thr, metric="auroc"):
    d = df[(df.model == model) & (df.branch == branch) & (df.state == state) & (df.thr == thr)]
    return d.set_index(["rep", "fold"])[metric]


def paired_table(df, refs: list[tuple[str, str]], ref: tuple[str, str], branch: str, thr="thr_val_youden",
                 metric="auroc") -> pd.DataFrame:
    """refs: list of (model, state). Compare each with ref (model, state)."""
    b = series(df, ref[0], branch, ref[1], thr, metric)
    rows = []
    for model, state in refs:
        if (model, state) == ref:
            continue
        a = series(df, model, branch, state, thr, metric)
        if a.empty or b.empty:
            continue
        diff, p, n = corrected_paired(a, b.reindex(a.index))
        rows.append({"model": model, "state": state, "vs": f"{ref[0]}[{ref[1]}]", "metric": metric,
                     "mean_diff": diff, "p_corrected_t": p, "n_pairs": n})
    t = pd.DataFrame(rows)
    if len(t):
        t["p_holm"] = holm(t["p_corrected_t"].tolist())
    return t


def fmt(r, m):
    return f"{r[m]:.3f} [{r[m + '_lo']:.3f}, {r[m + '_hi']:.3f}]"


def main():
    df = load()
    if df.empty:
        sys.exit("no results yet")
    s = summarize(df)
    s.to_csv(OUT / "summary_long.csv", index=False)
    md = ["# P2 tables (tự sinh bởi `aggregate_p2.py`; không sửa tay)\n",
          "Mean [95% CI corrected-resampled-t] trên outer folds (5×5, seed 2026). "
          "Ngưỡng: `thr_val_youden` = Youden J trên validation (KQML) / inner OOF (baselines).\n"]
    for branch in ["drop18", "keep18"]:
        sb = s[(s.branch == branch) & (s.thr == "thr_val_youden")]
        if sb.empty:
            continue
        md.append(f"\n## Nhánh `{branch}` — ngưỡng Youden (val)\n")
        md.append("| Họ | Model | State | n | AUROC | AUPRC | Bal.Acc | MCC | Sens | Spec | Brier | s/fold |")
        md.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
        for _, r in sb.sort_values("auroc", ascending=False).iterrows():
            md.append(f"| {r.family} | {r.model} | {r.state} | {r.n_folds} | {fmt(r, 'auroc')} | {r.auprc:.3f} | "
                      f"{fmt(r, 'balanced_accuracy')} | {r.mcc:.3f} | {r.recall:.3f} | {r.specificity:.3f} | "
                      f"{r.brier:.3f} | {r.seconds:.1f} |")
        sb5 = s[(s.branch == branch) & (s.thr == "thr0.5")]
        md.append(f"\n### Nhánh `{branch}` — ngưỡng 0.5 (như paper gốc)\n")
        md.append("| Họ | Model | State | Acc | Sens | Spec | Bal.Acc | F1 |")
        md.append("|---|---|---|---|---|---|---|---|")
        for _, r in sb5.sort_values("balanced_accuracy", ascending=False).iterrows():
            md.append(f"| {r.family} | {r.model} | {r.state} | {r.accuracy:.3f} | {r.recall:.3f} | "
                      f"{r.specificity:.3f} | {r.balanced_accuracy:.3f} | {r.f1:.3f} |")
        # comparisons
        kq = sorted(df[(df.family == "kqml") & (df.branch == branch)].model.unique())
        bl = sorted(df[(df.family == "baseline") & (df.branch == branch)].model.unique())
        cand = [(m, st) for m in kq for st in ("last", "best_val")] + [(m, "-") for m in bl]
        for ref in [("logreg", "-"), ("C00_original", "last"), ("C00_original", "best_val")]:
            if ref[0] not in kq + bl:
                continue
            # ablations are compared with the original at the SAME checkpoint state (last vs last, best vs best)
            fam = cand if ref[0] == "logreg" else [(m, ref[1]) for m in kq]
            t = paired_table(df, fam, ref, branch)
            if t.empty:
                continue
            t.to_csv(OUT / f"paired_{branch}_vs_{ref[0]}{'' if ref[1] in ('-', 'last') else '_' + ref[1]}.csv",
                     index=False)
            md.append(f"\n### Nhánh `{branch}` — so sánh cặp AUROC vs `{ref[0]}[{ref[1]}]` "
                      "(corrected resampled t, Holm trong họ)\n")
            md.append("| Model | State | ΔAUROC | p | p_Holm | n |")
            md.append("|---|---|---|---|---|---|")
            for _, r in t.sort_values("mean_diff", ascending=False).iterrows():
                md.append(f"| {r.model} | {r.state} | {r.mean_diff:+.3f} | {r.p_corrected_t:.3g} | "
                          f"{r.p_holm:.3g} | {r.n_pairs} |")
    (OUT / "tables.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
