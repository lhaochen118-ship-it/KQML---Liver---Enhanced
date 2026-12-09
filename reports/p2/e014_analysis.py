"""E014 analysis: AUROC vs link degree r for PQC links (r = L + 1) and classical Fourier links (degree r),
with the identity link (KAN-only, C02, 'r = 0') and the original (C00: PQC r = 14; C01: Fourier r = 14).
Paired contrasts vs C02 at the same checkpoint state (corrected resampled t). Output: reports/p2/e014_tables.md
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aggregate_p2 import CORR, ROOT  # noqa: E402

LADDER = {  # name -> (family, r)
    "C02_kan_only": ("identity", 0),
    "C11_fourier_r1": ("fourier", 1), "C12_fourier_r2": ("fourier", 2), "C13_fourier_r4": ("fourier", 4),
    "C14_fourier_r8": ("fourier", 8), "C01_kan_fourier14": ("fourier", 14),
    "C15_pqc_L1_r2": ("pqc", 2), "C16_pqc_L3_r4": ("pqc", 4), "C17_pqc_L7_r8": ("pqc", 8),
    "C00_original": ("pqc", 14),
}
DIRS = [ROOT / "experiments/E011_E012_cv_sensitivity_ablation/runs", ROOT / "experiments/E014_link_degree_ladder/runs"]


def load():
    rows = []
    for d in DIRS:
        for f in d.glob("*.jsonl"):
            name = f.name.split(".")[0]
            if name not in LADDER:
                continue
            for line in open(f):
                r = json.loads(line)
                if r["branch"] != "drop18":
                    continue
                for st in ("last", "best_val"):
                    rows.append({"model": name, "family": LADDER[name][0], "r": LADDER[name][1], "rep": r["rep"],
                                 "fold": r["fold"], "state": st, "auroc": r[st]["thr_val_youden"]["auroc"],
                                 "brier": r[st]["thr_val_youden"]["brier"], "best_epoch": r.get("best_epoch")})
    return pd.DataFrame(rows).drop_duplicates(["model", "rep", "fold", "state"])


def ci(x):
    x = np.asarray(x, float)
    se = np.sqrt(CORR * x.var(ddof=1))
    t = stats.t.ppf(0.975, len(x) - 1)
    return x.mean(), x.mean() - t * se, x.mean() + t * se


def main():
    df = load()
    md = ["# E014 — AUROC theo bậc link r (drop18, 5×5 CV, ngưỡng Youden val; tự sinh, không sửa tay)\n",
          "| Family | r | Model | n | AUROC last [95% CI] | AUROC best_val [95% CI] | Δ vs identity (last) [95% CI] | "
          "Δ vs identity (best_val) [95% CI] | median best epoch |", "|---|---|---|---|---|---|---|---|---|"]
    ref = {st: df[(df.model == "C02_kan_only") & (df.state == st)].set_index(["rep", "fold"]).auroc
           for st in ("last", "best_val")}
    for name, (fam, r) in sorted(LADDER.items(), key=lambda kv: (kv[1][0] != "identity", kv[1][0], kv[1][1])):
        cells = []
        n = 0
        for st in ("last", "best_val"):
            d = df[(df.model == name) & (df.state == st)]
            n = len(d)
            if n < 2:
                cells.append("—")
                continue
            m, lo, hi = ci(d.auroc)
            cells.append(f"{m:.3f} [{lo:.3f}, {hi:.3f}]")
        deltas = []
        for st in ("last", "best_val"):
            a = df[(df.model == name) & (df.state == st)].set_index(["rep", "fold"]).auroc
            dd = (a - ref[st].reindex(a.index)).dropna()
            if name == "C02_kan_only" or len(dd) < 2:
                deltas.append("—")
                continue
            m, lo, hi = ci(dd)
            deltas.append(f"{m:+.3f} [{lo:+.3f}, {hi:+.3f}]")
        be = df[(df.model == name) & (df.state == "last")].best_epoch.median()
        md.append(f"| {fam} | {r} | {name} | {n} | {cells[0]} | {cells[1]} | {deltas[0]} | {deltas[1]} | {be:.0f} |")
    # trend test: Spearman of per-fold AUROC(last) on r within each family (descriptive)
    md.append("\nXu hướng (mô tả): Spearman ρ giữa r và AUROC(last) theo từng fold, gộp các family có link tuần hoàn:")
    for fam in ("fourier", "pqc"):
        d = df[(df.family.isin([fam, "identity"])) & (df.state == "last")]
        if d.r.nunique() > 2:
            rho, p = stats.spearmanr(d.r, d.auroc)
            md.append(f"- {fam} (+identity r=0): ρ = {rho:+.3f}, p = {p:.3g}, n = {len(d)} (fold không độc lập → p chỉ mô tả)")
    (Path(__file__).with_name("e014_tables.md")).write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
