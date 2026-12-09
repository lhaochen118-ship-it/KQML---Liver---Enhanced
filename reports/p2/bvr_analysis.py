"""P2.5 analysis for the Baseline Verification Report (reads the same JSONL as aggregate_p2.py).

Outputs reports/p2/bvr_tables.md and reports/p2/bvr_*.csv:
  A. Component contrasts vs the original (C00) at the SAME checkpoint state and branch: mean ΔAUROC, 95% CI and
     90% CI (corrected resampled t, Nadeau–Bengio), p. The 90% CI against margins ±0.02 / ±0.05 AUROC is a TOST-style
     equivalence reading; the margins were NOT pre-registered (post hoc, descriptive only).
  B. Protocol choices for C00 (drop18): checkpoint (best_val − last) and threshold (Youden − 0.5) effects, paired.
  C. Corrected Table 1: paper-reported (single split, thr 0.5) vs exact reproduction (E010) vs 5×5 CV estimates.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aggregate_p2 import CORR, ROOT, load, series  # noqa: E402

OUT = Path(__file__).resolve().parent


def paired_ci(a: pd.Series, b: pd.Series):
    d = (a - b.reindex(a.index)).dropna()
    n = len(d)
    if n < 2:
        return dict(n=n, diff=np.nan)
    se = np.sqrt(CORR * d.var(ddof=1))
    t95, t90 = stats.t.ppf(0.975, n - 1), stats.t.ppf(0.95, n - 1)
    p = 2 * stats.t.sf(abs(d.mean() / se), n - 1) if se > 0 else np.nan
    return dict(n=n, diff=d.mean(), lo95=d.mean() - t95 * se, hi95=d.mean() + t95 * se,
                lo90=d.mean() - t90 * se, hi90=d.mean() + t90 * se, p=p)


def equiv(r, m):
    return "yes" if (r["lo90"] > -m and r["hi90"] < m) else "no"


def section_a(df):
    rows = []
    kq = sorted(df[df.family == "kqml"].model.unique())
    for branch in ("drop18", "keep18"):
        for state in ("last", "best_val"):
            ref = series(df, "C00_original", branch, state, "thr_val_youden")
            if ref.empty:
                continue
            for m in kq:
                if m == "C00_original":
                    continue
                a = series(df, m, branch, state, "thr_val_youden")
                if a.empty:
                    continue
                r = paired_ci(a, ref)
                rows.append({"branch": branch, "state": state, "model": m, **r,
                             "equiv_0.02": equiv(r, 0.02), "equiv_0.05": equiv(r, 0.05)})
    return pd.DataFrame(rows)


def section_b(df):
    rows = []
    for branch in ("drop18", "keep18"):
        for metric in ("auroc", "balanced_accuracy", "recall", "specificity", "brier"):
            a = series(df, "C00_original", branch, "best_val", "thr_val_youden", metric)
            b = series(df, "C00_original", branch, "last", "thr_val_youden", metric)
            if not a.empty:
                rows.append({"branch": branch, "factor": "checkpoint best_val − last (Youden)", "metric": metric,
                             **paired_ci(a, b)})
            for state in ("last", "best_val"):
                a = series(df, "C00_original", branch, state, "thr_val_youden", metric)
                b = series(df, "C00_original", branch, state, "thr0.5", metric)
                if not a.empty and metric not in ("auroc", "brier"):
                    rows.append({"branch": branch, "factor": f"threshold Youden − 0.5 ({state})", "metric": metric,
                                 **paired_ci(a, b)})
    return pd.DataFrame(rows)


def mean_ci(x):
    x = np.asarray(x, float)
    se = np.sqrt(CORR * x.var(ddof=1))
    t = stats.t.ppf(0.975, len(x) - 1)
    return f"{x.mean():.3f} [{x.mean() - t * se:.3f}, {x.mean() + t * se:.3f}]"


def section_c(df):
    e010 = json.loads((ROOT / "experiments/E010_exact_reproduction/results.json").read_text())["v2026_kaggle"]["test"]
    lines = ["| Nguồn | Protocol | n test | AUROC | Acc | Sens | Spec | Bal.Acc |", "|---|---|---|---|---|---|---|---|",
             "| Paper/README gốc | 1 split (seed 42), ngưỡng 0.5, loại 18 dòng | 111 | không báo cáo | 0.820 | 1.000 | "
             "không báo cáo | không báo cáo |",
             f"| Tái lập chính xác (E010) | như trên | 111 | {e010['auroc']:.3f} | {e010['accuracy']:.3f} | "
             f"{e010['recall']:.3f} | {e010['specificity']:.3f} | {e010['balanced_accuracy']:.3f} |"]
    specs = [("C00_original", "last", "thr0.5", "KQML-Liver, protocol gốc (epoch cố định, ngưỡng 0.5)"),
             ("C00_original", "best_val", "thr_val_youden", "KQML-Liver, checkpoint theo val + ngưỡng Youden(val)"),
             ("C02_kan_only", "best_val", "thr_val_youden", "KAN-only (bỏ PQC), cùng protocol sửa"),
             ("logreg", "-", "thr_val_youden", "Logistic regression (nested CV)"),
             ("svm_rbf", "-", "thr_val_youden", "SVM-RBF (nested CV)"),
             ("ebm", "-", "thr_val_youden", "EBM (nested CV)")]
    for branch in ("drop18", "keep18"):
        for model, state, thr, label in specs:
            d = df[(df.model == model) & (df.branch == branch) & (df.state == state) & (df.thr == thr)]
            if len(d) < 2:
                continue
            lines.append(f"| {label} [{branch}] | 5×5 CV seed 2026, n={len(d)} folds | ~{111 if branch == 'drop18' else 114} | {mean_ci(d.auroc)} | "
                         f"{d.accuracy.mean():.3f} | {d.recall.mean():.3f} | {d.specificity.mean():.3f} | "
                         f"{mean_ci(d.balanced_accuracy)} |")
    return lines


def main():
    df = load()
    a, b = section_a(df), section_b(df)
    a.to_csv(OUT / "bvr_component_contrasts.csv", index=False)
    b.to_csv(OUT / "bvr_protocol_effects.csv", index=False)
    md = ["# P2.5 BVR tables (tự sinh bởi `bvr_analysis.py`; không sửa tay)\n",
          "CI: corrected resampled t (Nadeau–Bengio, hệ số 1/25 + 1/4) trên 25 outer folds ghép cặp. "
          "Equivalence: 90% CI nằm trong ±margin (margin **post hoc**, chỉ mô tả).\n",
          "\n## A. Thành phần vs C00 (cùng branch, cùng checkpoint state; ngưỡng Youden val) — ΔAUROC\n",
          "| Branch | State | Model | n | ΔAUROC | 95% CI | 90% CI | p | ≡ ±0.02 | ≡ ±0.05 |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in a.iterrows():
        md.append(f"| {r.branch} | {r.state} | {r.model} | {r.n} | {r['diff']:+.3f} | [{r.lo95:+.3f}, {r.hi95:+.3f}] | "
                  f"[{r.lo90:+.3f}, {r.hi90:+.3f}] | {r.p:.3g} | {r['equiv_0.02']} | {r['equiv_0.05']} |")
    md += ["\n## B. Lựa chọn protocol của C00 (ghép cặp)\n", "| Branch | Yếu tố | Metric | n | Δ | 95% CI | p |",
           "|---|---|---|---|---|---|---|"]
    for _, r in b.iterrows():
        md.append(f"| {r.branch} | {r.factor} | {r.metric} | {r.n} | {r['diff']:+.3f} | [{r.lo95:+.3f}, {r.hi95:+.3f}] | "
                  f"{r.p:.3g} |")
    md += ["\n## C. Table 1 đã hiệu chỉnh (KQML-Liver vs tham chiếu)\n", *section_c(df)]
    (OUT / "bvr_tables.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
