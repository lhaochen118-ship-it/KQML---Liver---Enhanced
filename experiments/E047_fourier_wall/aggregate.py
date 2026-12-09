"""Aggregate E047 (X-7) runs/*.jsonl -> summary.md. Pre-declared contrasts (README §Decision rules; X-7, H-P15..H-P17):
paired over seeds within a cell (family, n); p = two-sided paired t-test of Δ = 0 (as E045); Holm within each
hypothesis family of cells; delta_S = 0.01 (PREREGISTRATION §4); TOST ±delta_S (two one-sided t-tests, p = max).
  C15 (H-P15)  Δ = pqc_star − twin_full                          cells: product_k*         (Holm over its cells)
  C16 (H-P16)  Δ = pqc_star − max_R cp_rR (per-seed best bar)    cells: product_k*, highrank_k* (Holm; TOST per cell)
  CA  (X-7 α)  = C16 restricted to highrank_k* (Holm over highrank cells): Δ ≥ δ_S and p_Holm < 0.05 => narrow α candidate
  C10 (H-P10)  Δ = pqc_star − max(all classical: twin_full, twin_full_eq3, twin_add, cp_r*, hgb_matched, hgb, mlp)
  CADV         Δ = pqc_star − max(twin_add, twin_full) on additive_k* (adversarial control; expected Δ ≤ 0)
Secondary: twin_full_eq3 instead of twin_full in C15 (equal 3-config budget); cp_val (R chosen on val) in C16.
Descriptive (H-P16/H-P17): effective rank of the trained PQC interaction tensor vs ground truth.
"""
import collections
import glob
import json
import os
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
RUNS = Path(os.environ.get("KQML_RUNS_DIR", HERE / "runs"))
SUMMARY = HERE / "summary.md" if RUNS == HERE / "runs" else RUNS / "summary.md"
DS = 0.01
A, V, RK, NP = collections.defaultdict(dict), collections.defaultdict(dict), {}, collections.defaultdict(list)
for f in sorted(glob.glob(str(RUNS / "*.jsonl"))):
    for l in open(f):
        r = json.loads(l)
        u = (r["family"], r["n"], r["seed"])
        A[u][r["model"]] = r["test_auroc"]; V[u][r["model"]] = r.get("val_auroc")
        if "n_params" in r:
            NP[(r["family"], r["model"])].append(r["n_params"])
        if r["model"] == "pqc_star":
            RK[u] = (r["eff_rank"], r["eff_rank_gt"], r["gt"]["bayes_auroc"])
M = ["pqc_star", "twin_full", "twin_full_eq3", "twin_add", "cp_r1", "cp_r2", "cp_r4", "hgb_matched", "hgb", "mlp"]
CP = ["cp_r1", "cp_r2", "cp_r4"]
CLS = [m for m in M if m != "pqc_star"]
order = lambda fn: ({"product": 0, "highrank": 1, "additive": 2}[fn[0].rsplit("_k", 1)[0]], fn[0], fn[1])  # noqa: E731
cells = sorted({u[:2] for u in A}, key=order)


def units(fn):
    return [u for u in A if u[:2] == fn and all(m in A[u] for m in M)]


def g(us, m):
    return np.array([A[u][m] for u in us])


def bar(us, ms):
    return np.max(np.stack([g(us, m) for m in ms]), 0)


def cp_val(us):
    return np.array([A[u][max(CP, key=lambda m: V[u][m])] for u in us])


def ttest(dl):
    if len(dl) < 2 or np.allclose(dl, dl[0]):
        return 1.0
    return float(stats.ttest_1samp(dl, 0).pvalue)


def tost(dl):
    if len(dl) < 2:
        return 1.0
    lo = stats.ttest_1samp(dl, -DS, alternative="greater").pvalue
    hi = stats.ttest_1samp(dl, DS, alternative="less").pvalue
    return float(max(lo, hi))


def holm(ps):
    ps = np.asarray(ps, float); o = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0.0
    for i, j in enumerate(o):
        run = max(run, (m - i) * ps[j]); adj[j] = min(1.0, run)
    return adj


def contrast(cellset, fn_delta):
    rows = []
    for fn in cellset:
        us = units(fn)
        if not us:
            continue
        dl = fn_delta(us)
        rows.append(dict(fn=fn, s=len(us), d=float(dl.mean()), pos=int((dl > 0).sum()), p=ttest(dl), pt=tost(dl),
                         ci=(float(np.percentile(dl, 2.5)), float(np.percentile(dl, 97.5)))))
    for r, a in zip(rows, holm([r["p"] for r in rows]) if rows else []):
        r["ph"] = float(a)
    return rows


kind = lambda fn: fn[0].rsplit("_k", 1)[0]  # noqa: E731
kk = lambda fn: int(fn[0].rsplit("_k", 1)[1])  # noqa: E731
P, H, AD = [c for c in cells if kind(c) == "product"], [c for c in cells if kind(c) == "highrank"], \
    [c for c in cells if kind(c) == "additive"]
C15 = contrast(P, lambda us: g(us, "pqc_star") - g(us, "twin_full"))
C15b = contrast(P, lambda us: g(us, "pqc_star") - g(us, "twin_full_eq3"))
C16 = contrast(P + H, lambda us: g(us, "pqc_star") - bar(us, CP))
C16b = contrast(P + H, lambda us: g(us, "pqc_star") - cp_val(us))
CA = contrast(H, lambda us: g(us, "pqc_star") - bar(us, CP))
C10 = contrast(P + H, lambda us: g(us, "pqc_star") - bar(us, CLS))
CADV = contrast(AD, lambda us: g(us, "pqc_star") - bar(us, ["twin_add", "twin_full"]))

L = ["# E047 summary (tự sinh bởi `aggregate.py`; thăm dò, synthetic; X-7)", "",
     "Test AUROC trung bình qua seed (5000 dòng test mới/seed). Chỉ tính unit có đủ cả 10 mô hình.", "",
     "| family | n | #seed | Bayes | " + " | ".join(M) + " |", "|---|---|---|---|" + "---|" * len(M)]
for fn in cells:
    us = units(fn)
    if not us:
        continue
    bayes = np.mean([RK[u][2] for u in us if u in RK])
    L.append(f"| {fn[0]} | {fn[1]} | {len(us)} | {bayes:.3f} | " + " | ".join(f"{g(us, m).mean():.3f}" for m in M) + " |")

L += ["", "## Số tham số trung bình theo family (mô hình chính)", "",
      "| family | " + " | ".join(m for m in M if any(NP[(c[0], m)] for c in cells)) + " |"]
Mp = [m for m in M if any(NP[(c[0], m)] for c in cells)]
L.append("|---|" + "---|" * len(Mp))
for fam in sorted({c[0] for c in cells}, key=lambda f: order((f, 0))):
    L.append(f"| {fam} | " + " | ".join(f"{np.mean(NP[(fam, m)]):.0f}" if NP[(fam, m)] else "–" for m in Mp) + " |")


def table(title, rows, note=""):
    out = ["", f"## {title}", ""] + ([note, ""] if note else [])
    out += ["| family | n | #seed | mean Δ | +/#seed | 2.5–97.5% Δ | p | p_Holm | p_TOST(±δ_S) |", "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {r['fn'][0]} | {r['fn'][1]} | {r['s']} | {r['d']:+.3f} | {r['pos']}/{r['s']} | "
                   f"[{r['ci'][0]:+.3f}, {r['ci'][1]:+.3f}] | {r['p']:.2g} | {r['ph']:.2g} | {r['pt']:.2g} |")
    return out


L += table("C15 (H-P15): pqc_star − twin_full (product_k*)", C15)
L += table("C15b (phụ): pqc_star − twin_full_eq3 (ngân sách 3 cấu hình bằng PQC)", C15b)
L += table("C16 (H-P16): pqc_star − max_R cp_rR (R ∈ {1,2,4}; bar tốt nhất theo seed)", C16)
L += table("C16b (phụ): pqc_star − cp_val (R chọn trên val)", C16b)
L += table("CA (X-7 α): như C16, chỉ highrank_k* (Holm trong highrank)", CA)
L += table("C10 (H-P10): pqc_star − max(mọi mô hình cổ điển)", C10)
L += table("CADV (đối chứng adversarial additive): pqc_star − max(twin_add, twin_full)", CADV, "Kỳ vọng Δ ≤ 0.")

L += ["", "## Rank hiệu dụng của tensor tương tác (mô tả; H-P16/H-P17)", "",
      "Lưới 8^k điểm trên S (feature khác = 0), bỏ mean + main effect, ma trận hoá theo bipartition cân bằng nhất; "
      "rank99 = số giá trị suy biến đạt 99 % năng lượng; rank_entropy = exp(entropy phổ).", "",
      "| family | n | PQC rank99 | PQC rank_entropy | GT rank99 | GT rank_entropy |", "|---|---|---|---|---|---|"]
for fn in cells:
    us = [u for u in units(fn) if u in RK]
    if us:
        L.append(f"| {fn[0]} | {fn[1]} | {np.mean([RK[u][0]['rank99'] for u in us]):.1f} | "
                 f"{np.mean([RK[u][0]['rank_entropy'] for u in us]):.2f} | {np.mean([RK[u][1]['rank99'] for u in us]):.1f} | "
                 f"{np.mean([RK[u][1]['rank_entropy'] for u in us]):.2f} |")

# ---- decision rules (pre-declared, README)
sig = lambda r: r["d"] >= DS and r["ph"] < 0.05  # noqa: E731
w15 = [r["fn"] for r in C15 if sig(r) and kk(r["fn"]) >= 4]
nonin15 = bool(C15) and all(stats.ttest_1samp(g(units(r["fn"]), "twin_full") - g(units(r["fn"]), "pqc_star"), -DS,
                                             alternative="greater").pvalue < 0.05 for r in C15)
eq16 = bool(C16) and all(r["pt"] < 0.05 for r in C16)
rej16 = [r["fn"] for r in C16 if sig(r)]
alpha = [r["fn"] for r in CA if sig(r)]
p10 = [r["fn"] for r in C10 if sig(r)]
closes = [r["fn"] for r in C15 if sig(r) and any(q["fn"] == r["fn"] and (q["pt"] < 0.05 or q["d"] <= 0) for q in C16)]
L += ["", "## Quy tắc quyết định (khai báo trước, README §4)", "",
      f"- H-P15 xác nhận (PQC − twin_full ≥ δ_S, p_Holm < 0.05 ở k ≥ 4, ≥ 1 n): {w15 or 'không có ô'}",
      f"- H-P15 bác bỏ (twin_full non-inferior: twin_full ≥ PQC − δ_S, một phía p < 0.05 ở MỌI ô product): {nonin15}",
      f"- H-P16 xác nhận (TOST ±δ_S PQC vs best-CP ở MỌI ô product + highrank): {eq16}",
      f"- H-P16 bác bỏ (PQC − best-CP ≥ δ_S, p_Holm < 0.05 ở ≥ 1 ô): {rej16 or 'không có ô'}",
      f"- Cửa sổ đóng (PQC > twin_full có ý nghĩa nhưng ≈/≤ low-rank, cùng ô): {closes or 'không áp dụng'}",
      f"- Ứng viên α hẹp X-7 (highrank: PQC − best-CP ≥ δ_S, p_Holm < 0.05): {alpha or 'không có ô'}",
      f"- Tín hiệu H-P10 (PQC − max mọi cổ điển ≥ δ_S, p_Holm < 0.05): {p10 or 'không có ô'}",
      f"- Đối chứng additive: ô có PQC > bar additive/twin ≥ δ_S (p_Holm < 0.05) — cảnh báo nếu có: "
      f"{[r['fn'] for r in CADV if sig(r)] or 'không có'}",
      "", "Mọi kết quả là thăm dò (synthetic seed exploratory); claim 'lượng tử' còn cần H-P17 (entanglement) sai."]
SUMMARY.write_text("\n".join(L) + "\n")
print("\n".join(L[-10:]))
