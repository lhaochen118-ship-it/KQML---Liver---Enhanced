"""P2.3 ablation contrasts at the SAME checkpoint state: config vs C00_original, per branch x state.
AUROC, Youden threshold irrelevant (AUROC is threshold-free). Nadeau-Bengio corrected paired t (two-sided),
Holm within (branch, state); TOST equivalence margin +-0.05 AUROC via 90% corrected CI.
Output: reports/p2/paired_same_state_vs_C00.csv + .md"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, str(Path(__file__).parent))
import aggregate_p2 as A  # noqa: E402

MARGIN = 0.05


def holm(p):
    p = np.asarray(p, float); o = np.argsort(p); m = len(p); adj = np.empty(m); run = 0
    for i, k in enumerate(o):
        run = max(run, (m - i) * p[k]); adj[k] = min(1, run)
    return adj


def main():
    df = A.load(); df = df[(df.family == "kqml") & (df.thr == "thr_val_youden")]
    rows = []
    for (b, st), g in df.groupby(["branch", "state"]):
        ref = g[g.model == "C00_original"].set_index(["rep", "fold"]).auroc
        for m in sorted(set(g.model) - {"C00_original"}):
            d = (g[g.model == m].set_index(["rep", "fold"]).auroc - ref).dropna()
            n = len(d); mu = d.mean(); se = np.sqrt(A.CORR * d.var(ddof=1))
            p = 2 * stats.t.sf(abs(mu / se), n - 1); tc = stats.t.ppf(0.95, n - 1)
            rows.append(dict(branch=b, state=st, model=m, n=n, delta_auroc=mu, p=p, ci90_lo=mu - tc * se,
                             ci90_hi=mu + tc * se, equivalent_pm005=bool(mu - tc * se > -MARGIN and mu + tc * se < MARGIN)))
    r = pd.DataFrame(rows)
    r["p_holm"] = r.groupby(["branch", "state"]).p.transform(lambda s: holm(s.values))
    out = Path(__file__).parent
    r.to_csv(out / "paired_same_state_vs_C00.csv", index=False)
    lines = ["# Ablation vs C00_original cùng state (tự sinh bởi `contrasts_same_state.py`)", "",
             "ΔAUROC = config − C00 trên cùng fold; corrected resampled t; Holm trong (branch, state); "
             f"TOST equivalence ±{MARGIN} (90% CI).", "",
             "| Branch | State | Model | n | ΔAUROC | 90% CI | p | p_Holm | Tương đương ±0.05 |", "|---|---|---|---|---|---|---|---|---|"]
    for x in r.sort_values(["branch", "state", "delta_auroc"], ascending=[True, True, False]).itertuples():
        lines.append(f"| {x.branch} | {x.state} | {x.model} | {x.n} | {x.delta_auroc:+.3f} | [{x.ci90_lo:+.3f}, {x.ci90_hi:+.3f}] | "
                     f"{x.p:.3g} | {x.p_holm:.3g} | {'có' if x.equivalent_pm005 else 'không'} |")
    (out / "paired_same_state_vs_C00.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
