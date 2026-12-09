"""E044 — aggregate runs/*.jsonl into paired contrasts per (dataset, n) and write summary.md.

Per (dataset, n, arm, outer fold): average the 3 subsample seeds first (n < full), then paired Δ over the outer folds
(J = 25 when complete). Δ = A − B (positive = A better in AUROC).
Statistics (PREREG §4.1, §4.3, §4.4):
  * Nadeau–Bengio corrected resampled t: var = s² (1/J + n_test/n_train), df = J − 1.
    Primary n_train = training size actually used (n, or the full training pool); sensitivity: n_train = outer-train
    pool size (smaller correction, because subsampled training sets of different folds overlap less) — reported as
    `ci90_pool`.
  * 95% CI (two-sided) and 90% CI; TOST at δ_R = 0.02 (equivalent ⇔ 90% CI ⊂ (−δ, δ) ⇔ p_TOST < 0.05).
  * Minimum-effect test |Δ| > δ: p_gt = P-value of H0 Δ ≤ δ, p_lt = of H0 Δ ≥ −δ; p_beyond = min(1, 2 min(p_gt, p_lt)).
  * Holm (p0 two-sided Δ = 0, p_beyond, p_TOST) within FAMILY = hypothesis × dataset (task spec); the PREREG §4.4
    variant hypothesis × data zone (exploratory DS-01 | development DS-08/17/18/19) is reported as `*_holm_zone`.
Usage: python aggregate.py [runs_dir] [--out summary.md]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DELTA_R = 0.02
ALPHA = 0.05
N_ORDER = ["50", "100", "200", "full"]
ZONE = {"DS-01": "exploratory", "DS-08": "development", "DS-17": "development", "DS-18": "development",
        "DS-19": "development"}
# (A, B, family). Family = hypothesis whose decision rule uses the contrast.
CONTRASTS = [
    ("pqc", "fourier_full", "H-P01"),
    ("pqc", "fourier_parity", "H-P01"),
    ("fourier_parity", "fourier_full", "H-P01"),
    ("pqc", "fourier_map", "H-P03"),
    ("fourier_map", "fourier_full", "H-P03"),
    ("fourier_map", "fourier_mapshuf", "H-P03"),
    ("pqc", "kan_only", "control"),
]
METRICS = ["auroc", "brier", "logloss", "bacc", "auprc", "ece15"]


def load_rows(runs_dir: Path) -> list[dict]:
    rows = []
    for f in sorted(runs_dir.glob("*.jsonl")):
        for line in f.read_text().splitlines():
            if line.strip():
                rows.append(json.loads(line))
    return rows


def fold_table(rows):
    """{(ds, n, arm): {ofid: {metric: mean over subs, 'n_train', 'n_test', 'n_subs'}}}"""
    acc: dict = {}
    for r in rows:
        k = (r["dataset"], r["n"], r["arm"])
        acc.setdefault(k, {}).setdefault(r["outer_fold_id"], []).append(r)
    out = {}
    for k, folds in acc.items():
        out[k] = {}
        for ofid, rs in folds.items():
            d = {m: float(np.mean([x[m] for x in rs])) for m in METRICS}
            d.update(n_train=float(np.mean([x["n_train"] for x in rs])), n_test=float(np.mean([x["n_test"] for x in rs])),
                     n_subs=len(rs), chosen=[x["chosen"] for x in rs], refit_epochs=[x["refit_epochs"] for x in rs],
                     fit_seconds=float(np.sum([x.get("cpu_seconds", x["fit_seconds"]) for x in rs])))
            out[k][ofid] = d
    return out


def nb_stats(d, n_train, n_test, delta=DELTA_R):
    from scipy import stats
    d = np.asarray(d, float)
    J = len(d)
    m = float(d.mean())
    s2 = float(d.var(ddof=1)) if J > 1 else float("nan")
    se = float(np.sqrt(s2 * (1.0 / J + n_test / n_train))) if J > 1 else float("nan")
    df = J - 1
    res = {"J": J, "mean": m, "se": se}
    if not (se > 0):
        return {**res, "p0": float("nan"), "ci95": [m, m], "ci90": [m, m], "p_tost": float("nan"),
                "p_gt": float("nan"), "p_lt": float("nan"), "p_beyond": float("nan")}
    t95, t90 = stats.t.ppf(0.975, df), stats.t.ppf(0.95, df)
    p0 = float(2 * stats.t.sf(abs(m / se), df))
    p_lo = float(stats.t.sf((m + delta) / se, df))  # H0: Δ <= −δ
    p_hi = float(stats.t.cdf((m - delta) / se, df))  # H0: Δ >= +δ
    p_gt = float(stats.t.sf((m - delta) / se, df))   # H0: Δ <= +δ  (A better by more than δ)
    p_lt = float(stats.t.cdf((m + delta) / se, df))  # H0: Δ >= −δ  (A worse by more than δ)
    return {**res, "p0": p0, "ci95": [m - t95 * se, m + t95 * se], "ci90": [m - t90 * se, m + t90 * se],
            "p_tost": max(p_lo, p_hi), "p_gt": p_gt, "p_lt": p_lt, "p_beyond": min(1.0, 2 * min(p_gt, p_lt))}


def holm(ps):
    ps = np.asarray(ps, float)
    out = np.full(len(ps), np.nan)
    ok = np.where(~np.isnan(ps))[0]
    order = ok[np.argsort(ps[ok])]
    m, run = len(order), 0.0
    for i, j in enumerate(order):
        run = max(run, (m - i) * ps[j])
        out[j] = min(1.0, run)
    return out


def contrasts(ft):
    res = []
    for (ds, n, _arm) in sorted({(k[0], k[1], None) for k in ft}):
        for a, b, fam in CONTRASTS:
            A, B = ft.get((ds, n, a)), ft.get((ds, n, b))
            if not A or not B:
                continue
            common = sorted(set(A) & set(B))
            if len(common) < 3:
                continue
            d = [A[f]["auroc"] - B[f]["auroc"] for f in common]
            n_tr = float(np.mean([A[f]["n_train"] for f in common]))
            n_te = float(np.mean([A[f]["n_test"] for f in common]))
            s = nb_stats(d, n_tr, n_te)
            pool = ft.get((ds, "full", a)) or ft.get((ds, "full", b))
            n_pool = float(np.mean([v["n_train"] for v in pool.values()])) if pool else n_tr
            s_pool = nb_stats(d, n_pool, n_te)
            subs_ok = all(A[f]["n_subs"] == B[f]["n_subs"] for f in common)
            res.append({"dataset": ds, "zone": ZONE.get(ds, "?"), "n": n, "A": a, "B": b, "family": fam,
                        "n_train": n_tr, "n_test": n_te, "n_pool": n_pool, **s, "ci90_pool": s_pool["ci90"],
                        "p_tost_pool": s_pool["p_tost"], "subs_paired": subs_ok,
                        "complete": len(common) == 25})
    for scope, key in (("dataset", "dataset"), ("zone", "zone")):
        groups: dict = {}
        for i, r in enumerate(res):
            groups.setdefault((r[key], r["family"]), []).append(i)
        for idx in groups.values():
            for p in ("p0", "p_beyond", "p_tost"):
                h = holm([res[i][p] for i in idx])
                for i, v in zip(idx, h):
                    res[i][f"{p}_holm" + ("" if scope == "dataset" else "_zone")] = float(v)
    for r in res:
        r["verdict"] = verdict(r)
    return res


def verdict(r):
    lo, hi = r["ci90"]
    if np.isnan(r["se"]):
        return "n/a"
    if -DELTA_R < lo and hi < DELTA_R:
        return "TƯƠNG ĐƯƠNG (90% CI ⊂ ±δ_R)"
    if r["p_beyond_holm"] < ALPHA:
        return ("A > B hơn δ_R" if r["mean"] > 0 else "A < B hơn δ_R") + " (p_Holm < 0.05)"
    if (hi - lo) / 2 >= DELTA_R:
        return "không kết luận (CI 90% rộng hơn margin)"
    return "không tương đương, không khác > δ_R"


def decisions(res, datasets):
    """X-3 / H-P01 / H-P02-trigger / H-P03 decision lines (rules copied from README §Decision rules)."""
    lines = []
    by = {(r["dataset"], r["A"], r["B"], r["n"]): r for r in res}

    def cells(ds, a, b):
        return [by[(ds, a, b, n)] for n in N_ORDER if (ds, a, b, n) in by]

    h01_ok = {}
    for ds in datasets:
        cs = [c for a, b in (("pqc", "fourier_full"), ("pqc", "fourier_parity"), ("fourier_parity", "fourier_full"))
              for c in cells(ds, a, b)]
        if not cs:
            continue
        rej = [c for c in cs if c["p_beyond_holm"] < ALPHA]
        narrow = [c for c in cs if (c["ci90"][1] - c["ci90"][0]) / 2 < DELTA_R]
        eq_all_narrow = bool(narrow) and all(c["verdict"].startswith("TƯƠNG ĐƯƠNG") for c in narrow)
        wide = sorted({c["n"] for c in cs if c not in narrow}, key=N_ORDER.index)
        complete = all(c["complete"] for c in cs)
        if rej:
            v = "BÁC BỎ (|Δ| > δ_R, p_Holm < 0.05 ở " + ", ".join(f"{c['A']}−{c['B']} n={c['n']}" for c in rej) + ")"
        elif eq_all_narrow:
            v = "tương đương ở mọi n có CI đủ hẹp" + (f"; không kết luận ở n ∈ {{{', '.join(wide)}}}" if wide else "")
        elif not narrow:
            v = "không kết luận (không n nào có nửa độ rộng CI 90% < δ_R)"
        else:
            v = "chưa đạt (có n với CI đủ hẹp nhưng 90% CI vượt ±δ_R)"
        h01_ok[ds] = (not rej) and eq_all_narrow
        lines.append(f"- H-P01 [{ds}]: {v}{'' if complete else ' — CHƯA ĐỦ 25 fold'}")
    dev_ok = any(h01_ok.get(d) for d in datasets if ZONE.get(d) == "development")
    if "DS-01" in h01_ok:
        closed = h01_ok["DS-01"] and dev_ok
        lines.append(f"- **X-3 / RQ\\*-1q**: {'ĐÓNG (H-P01 đạt trên ILPD và ≥ 1 development dataset)' if closed else 'chưa đóng theo quy tắc (cần H-P01 đạt trên ILPD **và** ≥ 1 development dataset)'}")
    trig = [r for r in res if r["A"] == "pqc" and r["B"] == "fourier_full" and r["n"] in ("50", "100")
            and r["mean"] > 0 and r["p_gt"] is not None and r["p_beyond_holm"] < ALPHA]
    lines.append("- **Trigger H-P02** (PQC − Full > δ_R ở n ≤ 100, p_Holm < 0.05): "
                 + ("CÓ — " + ", ".join(f"{r['dataset']} n={r['n']} Δ={r['mean']:+.3f}" for r in trig)
                    + " ⇒ mở H-P02 (iteration 2: Random14/Deg7, tanh-bound) và đọc arm MAP (H-P03)" if trig else "không"))
    for ds in datasets:
        cs = cells(ds, "pqc", "fourier_map")
        if not cs:
            continue
        rej = [c for c in cs if c["mean"] > 0 and c["p_beyond_holm"] < ALPHA]
        eq = all(c["verdict"].startswith("TƯƠNG ĐƯƠNG") for c in cs)
        v = ("BÁC BỎ (PQC − MAP > δ_R ở n = " + ", ".join(c["n"] for c in rej) + ")") if rej else \
            ("xác nhận (TOST ở mọi n)" if eq and len(cs) == len(N_ORDER) else "chưa xác nhận (không TOST ở mọi n)")
        shuf = cells(ds, "fourier_map", "fourier_mapshuf")
        lines.append(f"- H-P03 [{ds}]: {v}" + ("" if shuf else "; control Σ xáo trộn chưa chạy"))
    return lines


def fmt_ci(ci):
    return f"[{ci[0]:+.3f}, {ci[1]:+.3f}]"


def write_summary(rows, res, ft, out: Path):
    datasets = sorted({r["dataset"] for r in rows})
    arms = sorted({r["arm"] for r in rows})
    L = ["# E044 — summary (tự sinh bởi `aggregate.py`; không sửa tay)", "",
         f"- Rows: {len(rows)} (một dòng = một (fold, subsample)); datasets: {', '.join(datasets)}; arms: {', '.join(arms)}.",
         f"- δ_R = {DELTA_R}; Δ = A − B (AUROC; dương = A tốt hơn); Nadeau–Bengio, J = số outer fold ghép cặp (đủ = 25);"
         " subsample seeds được lấy trung bình trong fold trước. Holm trong họ = hypothesis × dataset (`p_Holm`);"
         " biến thể PREREG §4.4 hypothesis × vùng dữ liệu: cột `p_Holm(zone)`.",
         "- Trạng thái: **thăm dò/development** — DS-01 là exploratory; DS-08/17/18/19 là development. Không có dữ liệu confirmatory.",
         "", "## 1. Quyết định (quy tắc trong README §Decision rules)", ""]
    L += decisions(res, datasets)
    L += ["", "## 2. Mean theo arm (trung bình qua fold; subsample đã lấy trung bình trong fold)", "",
          "| dataset | n | arm | folds | AUROC | Brier | log-loss | BA@thr_inner | chosen cfg (mode) | refit ep (median) | CPU-s/fold |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for ds in datasets:
        for n in N_ORDER:
            for arm in arms:
                F = ft.get((ds, n, arm))
                if not F:
                    continue
                v = list(F.values())
                ch = [c for x in v for c in x["chosen"]]
                mode = max(set(ch), key=ch.count) if ch else "-"
                ep = float(np.median([e for x in v for e in x["refit_epochs"]]))
                L.append(f"| {ds} | {n} | {arm} | {len(v)} | {np.mean([x['auroc'] for x in v]):.3f} | "
                         f"{np.mean([x['brier'] for x in v]):.3f} | {np.mean([x['logloss'] for x in v]):.3f} | "
                         f"{np.mean([x['bacc'] for x in v]):.3f} | {mode} | {ep:.0f} | "
                         f"{np.mean([x['fit_seconds'] for x in v]):.0f} |")
    L += ["", "## 3. Contrast ghép cặp (AUROC)", "",
          "| dataset | n | A − B | họ | J | Δ | CI95 | CI90 | CI90 (NB n_pool) | p | p_Holm | p_TOST | p_TOST,Holm | p(|Δ|>δ),Holm | p_Holm(zone) | kết luận |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(res, key=lambda r: (r["dataset"], [c[:2] for c in CONTRASTS].index((r["A"], r["B"])),
                                        N_ORDER.index(r["n"]))):
        L.append(f"| {r['dataset']} | {r['n']} | {r['A']} − {r['B']} | {r['family']} | {r['J']}{'' if r['complete'] else '*'} | "
                 f"{r['mean']:+.3f} | {fmt_ci(r['ci95'])} | {fmt_ci(r['ci90'])} | {fmt_ci(r['ci90_pool'])} | "
                 f"{r['p0']:.3f} | {r['p0_holm']:.3f} | {r['p_tost']:.3f} | {r['p_tost_holm']:.3f} | "
                 f"{r['p_beyond_holm']:.3f} | {r['p0_holm_zone']:.3f} | {r['verdict']} |")
    L += ["", "`*` = chưa đủ 25 fold (kết quả tạm, không dùng cho quyết định).",
          "CI90 (NB n_pool): sensitivity với n_train = kích thước training pool đầy đủ (hiệu chỉnh NB nhỏ hơn).", ""]
    out.write_text("\n".join(L) + "\n")
    (out.parent / (out.stem + "_contrasts.json")).write_text(json.dumps(res, indent=1))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    runs_dir = Path(args[0]) if args else HERE / "runs"
    out = HERE / "summary.md"
    if "--out" in sys.argv:
        out = Path(sys.argv[sys.argv.index("--out") + 1])
    rows = load_rows(runs_dir)
    if not rows:
        raise SystemExit(f"no rows in {runs_dir}")
    ft = fold_table(rows)
    res = contrasts(ft)
    write_summary(rows, res, ft, out)
    print(f"wrote {out} ({len(rows)} rows, {len(res)} contrasts)")


if __name__ == "__main__":
    main()
