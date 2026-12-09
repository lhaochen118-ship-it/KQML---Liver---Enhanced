"""Aggregate E040: mean over seeds per (family, n, model); paired differences over seeds for key contrasts.
Exploratory (5 seeds): report effect sizes + sign counts + paired t (no multiplicity claims). Output: summary.md"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
CONTRASTS = [("pqc_matched", "pqc_mismatched"), ("pqc_matched", "pqc_none"), ("pqc_matched", "pqc_all2all"),
             ("pqc_matched", "ebm_matched"), ("ebm_matched", "ebm_mismatched"), ("pqc_none", "ebm_add")]


def load():
    rows = [json.loads(l) for f in sorted((HERE / "runs").glob("*.jsonl")) for l in f.read_text().splitlines()]
    df = pd.DataFrame(rows)
    df["rec_ap"] = df.recovery.map(lambda r: (r or {}).get("ap"))
    return df.drop_duplicates(["family", "n", "seed", "model"])


def main():
    df = load()
    lines = ["# E040 summary (tự sinh bởi `aggregate.py`; thăm dò, synthetic)", "",
             f"Số dòng: {len(df)}; unit (family, n, seed): {df.groupby(['family', 'n', 'seed']).ngroups}", "",
             "## Test AUROC trung bình qua seed", ""]
    piv = df.pivot_table(index=["family", "n"], columns="model", values="test_auroc", aggfunc="mean").round(3)
    cols = [c for c in ["lr", "ebm_add", "ebm_auto", "ebm_matched", "ebm_mismatched", "pqc_none", "pqc_matched",
                        "pqc_mismatched", "pqc_all2all"] if c in piv.columns]
    piv = piv[cols]
    lines += ["| family | n | " + " | ".join(cols) + " |", "|---|---|" + "---|" * len(cols)]
    for (f, n), r in piv.iterrows():
        best = r.max()
        lines.append(f"| {f} | {n} | " + " | ".join(("**%.3f**" if v == best else "%.3f") % v for v in r.values) + " |")
    lines += ["", "## Interaction recovery (AP vs đồ thị thật, thang logit) trung bình qua seed", ""]
    pr = df.pivot_table(index=["family", "n"], columns="model", values="rec_ap", aggfunc="mean").round(2)
    pr = pr[[c for c in cols if c in pr.columns]]
    lines += ["| family | n | " + " | ".join(pr.columns) + " |", "|---|---|" + "---|" * len(pr.columns)]
    for (f, n), r in pr.iterrows():
        lines.append(f"| {f} | {n} | " + " | ".join("-" if pd.isna(v) else f"{v:.2f}" for v in r.values) + " |")
    lines += ["", "## Contrast cặp qua seed (ΔAUROC = A − B; dấu dương / số seed; paired t, không hiệu chỉnh)", "",
              "| family | n | A − B | mean Δ | +/n | p |", "|---|---|---|---|---|---|"]
    out = []
    for (f, n), g in df.groupby(["family", "n"]):
        w = g.pivot(index="seed", columns="model", values="test_auroc")
        for a, b in CONTRASTS:
            if a in w and b in w:
                d = (w[a] - w[b]).dropna()
                if len(d) >= 2:
                    p = stats.ttest_1samp(d, 0).pvalue if d.std() > 0 else np.nan
                    out.append((f, n, f"{a} − {b}", d.mean(), int((d > 0).sum()), len(d), p))
                    lines.append(f"| {f} | {n} | {a} − {b} | {d.mean():+.3f} | {int((d > 0).sum())}/{len(d)} | {p:.3g} |")
    pd.DataFrame(out, columns=["family", "n", "contrast", "mean_delta", "n_pos", "n_seeds", "p"]).to_csv(HERE / "contrasts.csv", index=False)
    (HERE / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
