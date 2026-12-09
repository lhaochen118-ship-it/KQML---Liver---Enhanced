"""Aggregate E045 (+ E046 cone twin if present) -> summary.md. Decision rule (pre-declared, manifest/X-4):
PQC_learned − max(twin_learned, ebm_learned) per (family, n), paired over 10 seeds; Holm over all (family, n) cells;
alpha signal requires mean >= delta_S = 0.01 and p_Holm < 0.05. Also reported vs the best classical bar incl. HGB."""
import collections
import glob
import json
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
A, G = collections.defaultdict(dict), {}
for f in glob.glob(str(HERE / "runs" / "*.jsonl")):
    for l in open(f):
        r = json.loads(l); k = (r["family"], r["n"], r["seed"]); A[k][r["model"]] = r["test_auroc"]; G[k] = r["graph"]
cone = HERE.parent / "E046_cone_twin" / "results.jsonl"
if cone.exists():
    for l in open(cone):
        r = json.loads(l); A[(r["family"], r["n"], r["seed"])]["twin_cone"] = r["test_auroc"]
M = ["pqc_learned", "pqc_oracle", "twin_learned", "twin_cone", "twin_oracle", "ebm_learned", "ebm_oracle", "ebm_auto", "hgb", "lr"]
cells, rows = sorted({k[:2] for k in A}), []
for fn in cells:
    ks = [k for k in A if k[:2] == fn]
    g = lambda m: np.array([A[k].get(m, np.nan) for k in ks])
    d = g("pqc_learned") - np.maximum(g("twin_learned"), g("ebm_learned"))
    best = np.nanmax(np.stack([g(m) for m in ["twin_learned", "twin_cone", "ebm_learned", "ebm_auto", "hgb", "lr"]]), 0)
    d2 = g("pqc_learned") - best
    rec = [G[k]["recall"] for k in ks if G[k]["recall"] is not None]
    rows.append(dict(fn=fn, k=len(ks), means={m: np.nanmean(g(m)) for m in M}, d=d.mean(), dpos=int((d > 0).sum()),
                     p=stats.ttest_1samp(d, 0).pvalue, d2=d2.mean(), d2pos=int((d2 > 0).sum()),
                     p2=stats.ttest_1samp(d2, 0).pvalue, rec=np.mean(rec) if rec else np.nan,
                     kk=np.mean([G[k]["k"] for k in ks])))


def holm(ps):
    ps = np.asarray(ps); o = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0
    for i, j in enumerate(o):
        run = max(run, (m - i) * ps[j]); adj[j] = min(1, run)
    return adj


for key, pk in (("ph", "p"), ("ph2", "p2")):
    for r, a in zip(rows, holm([r[pk] for r in rows])):
        r[key] = a
L = ["# E045 summary (tự sinh bởi `aggregate.py`; thăm dò, synthetic, seed 0–9)", "",
     "Test AUROC trung bình 10 seed. `twin_cone` = E046 (twin trên reachable support của đồ thị học được, nếu đã chạy).", "",
     "| family | n | " + " | ".join(M) + " | recall đồ thị | k |", "|---|---|" + "---|" * (len(M) + 2)]
for r in rows:
    L.append(f"| {r['fn'][0]} | {r['fn'][1]} | " + " | ".join(f"{r['means'][m]:.3f}" for m in M) + f" | {r['rec']:.2f} | {r['kk']:.1f} |")
L += ["", "## Quy tắc quyết định (khai báo trước): PQC_learned − max(twin_learned, ebm_learned); Holm qua mọi ô",
      "", "| family | n | mean Δ | +/10 | p | p_Holm | Δ vs bar cổ điển tốt nhất (twin/cone/EBM/HGB/LR) | +/10 | p_Holm |", "|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    L.append(f"| {r['fn'][0]} | {r['fn'][1]} | {r['d']:+.3f} | {r['dpos']} | {r['p']:.2g} | {r['ph']:.2g} | {r['d2']:+.3f} | {r['d2pos']} | {r['ph2']:.2g} |")
hit = [r for r in rows if r["d"] >= 0.01 and r["ph"] < 0.05]
L += ["", f"Ô đạt tín hiệu α theo quy tắc (Δ ≥ 0.01 và p_Holm < 0.05): {[(r['fn'][0], r['fn'][1]) for r in hit] or 'không có'}"]
(HERE / "summary.md").write_text("\n".join(L) + "\n")
print("\n".join(L[-1:]))
