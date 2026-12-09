"""E021 analysis — interaction gain per dataset (EBM pair10 − main, paired over 25 outer folds) + top-pair stability.
Writes reports/p4/e021_tables.md. Descriptive screening for P4.3 (no model selection on test folds)."""
import json
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]
RUNS = ROOT / "experiments/E021_interaction_screening/runs"


def corrected_t(d, n_tr_over_n_te=4.0):
    d = np.asarray(d, float)
    k = len(d)
    v = d.var(ddof=1)
    se = np.sqrt((1 / k + 1 / n_tr_over_n_te) * v) if v > 0 else 0.0
    m = d.mean()
    if se == 0:
        return m, (m, m), 1.0 if m == 0 else 0.0
    t = m / se
    p = 2 * stats.t.sf(abs(t), k - 1)
    h = stats.t.ppf(0.975, k - 1) * se
    return m, (m - h, m + h), p


rows = []
for f in sorted(RUNS.glob("*.jsonl")):
    recs = [json.loads(x) for x in f.read_text().splitlines()]
    df = pd.DataFrame(recs)
    if df.empty:
        continue
    m, ci, p = corrected_t(df.auroc_pair10 - df.auroc_main)
    cnt = Counter(n for r in recs for n, _ in r.get("pairs", []))
    top = cnt.most_common(3)
    rows.append({
        "dataset": f.stem, "folds": len(df),
        "auroc_main": df.auroc_main.mean(), "auroc_pair10": df.auroc_pair10.mean(),
        "gain": m, "ci_lo": ci[0], "ci_hi": ci[1], "p": p,
        "pair_share": df.pair_importance_share.mean(),
        "top_pairs": "; ".join(f"{n} ({c}/{len(df)})" for n, c in top),
    })
t = pd.DataFrame(rows).sort_values("gain", ascending=False)
lines = ["# E021 — interaction screening (tự sinh bởi `e021_analysis.py`)", "",
         "EBM interactions=0 vs interactions=10 (FAST trong train fold), cùng seed; ΔAUROC ghép cặp trên outer folds 5×5 "
         "(corrected resampled t). `pair share` = tỉ trọng term importance của các cặp trong mô hình pair10. "
         "Top pairs: số fold (trên tổng) mà cặp được FAST chọn. Mô tả/screening, không phải kiểm định xác nhận.", "",
         "| Dataset | folds | AUROC main | AUROC pair10 | ΔAUROC | 95% CI | p | pair share | top pairs (ổn định) |",
         "|---|---|---|---|---|---|---|---|---|"]
for r in t.itertuples():
    lines.append(f"| {r.dataset} | {r.folds} | {r.auroc_main:.3f} | {r.auroc_pair10:.3f} | {r.gain:+.4f} | "
                 f"[{r.ci_lo:+.4f}, {r.ci_hi:+.4f}] | {r.p:.3g} | {r.pair_share:.3f} | {r.top_pairs} |")
(ROOT / "reports/p4/e021_tables.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
