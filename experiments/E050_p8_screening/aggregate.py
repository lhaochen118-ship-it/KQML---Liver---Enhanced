"""E050 aggregation -> summary.md + summary.json. Implements methods/P8_METHOD_PORTFOLIO.md §5 (pre-declared).

Real data: per dataset, mean over 25 outer folds; paired Delta vs the strongest baseline (highest mean AUROC among
LR, EBM, HGB, KAN-only (E044, same outer folds)); Nadeau-Bengio var = s^2 (1/J + n_test/n_train), df = J - 1.
Synthetic: paired t over seeds per (family, n); Holm over family x n.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = HERE / "runs"
E044 = ROOT / "experiments" / "E044_rq1q_closure" / "runs"
CANDS = ["lcam", "aflr"]
BASES = ["lr", "ebm", "hgb", "kan_only"]
DEV = ["DS-08", "DS-17", "DS-18", "DS-19"]
DS = ["DS-01"] + DEV
DELTA_R, DELTA_S = 0.02, 0.01
METRICS = ["auroc", "brier", "logloss", "bacc", "ece15"]


def holm(ps):
    ps = np.asarray(ps, float)
    out = np.empty_like(ps)
    order = np.argsort(ps)
    run = 0.0
    for r, i in enumerate(order):
        run = max(run, min(1.0, (len(ps) - r) * ps[i]))
        out[i] = run
    return out


def nb(d, n_tr, n_te):
    d = np.asarray(d, float)
    J = len(d)
    var = d.var(ddof=1) * (1 / J + n_te / n_tr)
    se = np.sqrt(var) if var > 0 else 1e-12
    t = d.mean() / se
    p = 2 * stats.t.sf(abs(t), J - 1)
    q90, q95 = stats.t.ppf(0.95, J - 1), stats.t.ppf(0.975, J - 1)
    return dict(mean=float(d.mean()), p=float(p), ci90=[float(d.mean() - q90 * se), float(d.mean() + q90 * se)],
                ci95=[float(d.mean() - q95 * se), float(d.mean() + q95 * se)], J=J)


def load_real():
    R = defaultdict(dict)  # (ds, model) -> {ofid: row}
    for f in sorted(RUNS.glob("real_*.jsonl")):
        for l in f.read_text().splitlines():
            r = json.loads(l)
            R[(r["dataset"], r["model"])][r["outer_fold_id"]] = r
    for arm in ("kan_only", "pqc"):
        for ds in DS:
            for f in sorted(E044.glob(f"{ds}_{arm}_nfull_r*.jsonl")):
                for l in f.read_text().splitlines():
                    r = json.loads(l)
                    R[(ds, arm)][r["outer_fold_id"]] = r
    return R


def real_section(R, lines, out):
    lines += ["## 1. Dữ liệu thật (n = full, 25 outer fold; KAN-only và PQC từ E044 cùng fold)", "",
              "| dataset | model | folds | " + " | ".join(METRICS) + " |", "|---|---|---|" + "---|" * len(METRICS)]
    means = {}
    for ds in DS:
        for m in BASES + CANDS + ["pqc"]:
            rows = R.get((ds, m), {})
            if not rows:
                continue
            mv = {k: float(np.mean([r[k] for r in rows.values()])) for k in METRICS}
            means[(ds, m)] = (mv, len(rows))
            lines.append(f"| {ds} | {m} | {len(rows)} | " + " | ".join(f"{mv[k]:.3f}" for k in METRICS) + " |")
    lines += ["", "## 2. Ứng viên vs baseline mạnh nhất (AUROC; NB CI 90%; lợi thế phụ Brier/ECE: CI 95%, Holm)", "",
              "| dataset | baseline mạnh nhất | ứng viên | J | ΔAUROC | CI90 | non-inferior (CI90 > −δ_R) | Δ < −δ_R | ΔBrier | CI95 | p | ΔECE15 | CI95 | p |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    sec, comp = [], {}
    for ds in DS:
        avail = [b for b in BASES if (ds, b) in means and means[(ds, b)][1] == 25]
        if not avail:
            continue
        best = max(avail, key=lambda b: means[(ds, b)][0]["auroc"])
        for c in CANDS:
            rc, rb = R.get((ds, c), {}), R.get((ds, best), {})
            ids = sorted(set(rc) & set(rb))
            if len(ids) < 2:
                continue
            n_tr = np.mean([rc[i]["n_train"] for i in ids]); n_te = np.mean([rc[i]["n_test"] for i in ids])
            res = {k: nb([rc[i][k] - rb[i][k] for i in ids], n_tr, n_te) for k in ("auroc", "brier", "ece15")}
            comp[(ds, c)] = dict(best=best, complete=len(ids) == 25, **res)
            if ds in DEV:
                for k in ("brier", "ece15"):
                    sec.append(((ds, c, k), res[k]["p"], res[k]["mean"]))
    ph = dict(zip([s[0] for s in sec], holm([s[1] for s in sec]))) if sec else {}
    for (ds, c), v in comp.items():
        a, b, e = v["auroc"], v["brier"], v["ece15"]
        v["noninf"] = a["ci90"][0] > -DELTA_R
        v["worse"] = a["mean"] < -DELTA_R
        v["sec_adv"] = [k for k in ("brier", "ece15") if ds in DEV and v[k]["mean"] < 0 and ph.get((ds, c, k), 1) < 0.05]
        star = "" if v["complete"] else " *"
        lines.append(f"| {ds}{star} | {v['best']} | {c} | {a['J']} | {a['mean']:+.3f} | [{a['ci90'][0]:+.3f}, {a['ci90'][1]:+.3f}] | "
                     f"{'có' if v['noninf'] else 'không'} | {'có' if v['worse'] else 'không'} | {b['mean']:+.4f} | "
                     f"[{b['ci95'][0]:+.4f}, {b['ci95'][1]:+.4f}] | {ph.get((ds, c, 'brier'), float('nan')):.3f} | "
                     f"{e['mean']:+.4f} | [{e['ci95'][0]:+.4f}, {e['ci95'][1]:+.4f}] | {ph.get((ds, c, 'ece15'), float('nan')):.3f} |")
    lines += ["", "`p` = p_Holm qua 4 dataset development × 2 metric × 2 ứng viên; `*` = chưa đủ 25 fold. "
              "Δ < 0 ở Brier/ECE = ứng viên tốt hơn.", ""]
    out["real"] = {f"{k[0]}|{k[1]}": v for k, v in comp.items()}
    return comp


def load_syn():
    S = defaultdict(dict)
    for f in sorted(RUNS.glob("syn_*.jsonl")):
        for l in f.read_text().splitlines():
            r = json.loads(l)
            S[(r["family"], r["n"], r["model"])][r["seed"]] = r
    return S


def syn_section(S, lines, out):
    fams = sorted({k[0] for k in S}); ns = sorted({k[1] for k in S})
    models = ["lcam", "aflr", "ebm", "hgb", "lr"]
    lines += ["## 3. Synthetic (exploratory, seed 0–9; test AUROC trung bình; AP = recovery cặp)", "",
              "| family | n | " + " | ".join(models) + " | AP lcam | AP aflr |", "|---|---|" + "---|" * (len(models) + 2)]
    for fam in fams:
        for n in ns:
            cells = []
            for m in models:
                rows = S.get((fam, n, m), {})
                cells.append(f"{np.mean([r['test_auroc'] for r in rows.values()]):.3f}" if rows else "–")
            aps = []
            for m in ("lcam", "aflr"):
                v = [r["recovery_ap"] for r in S.get((fam, n, m), {}).values() if r.get("recovery_ap") is not None]
                aps.append(f"{np.mean(v):.2f}" if v else "–")
            lines.append(f"| {fam} | {n} | " + " | ".join(cells) + " | " + " | ".join(aps) + " |")
    lines += ["", "### 3.1 Lợi thế phụ (b): ứng viên − EBM (AUROC), (c): AP(aflr) − AP(lcam); paired t qua seed, Holm qua family × n", "",
              "| test | family | n | seeds | Δ | p | p_Holm | đạt |", "|---|---|---|---|---|---|---|---|"]
    res = {}
    for test in ("lcam−ebm", "aflr−ebm", "AP aflr−lcam"):
        cells = []
        for fam in fams:
            for n in ns:
                if test == "AP aflr−lcam":
                    A, B, key = S.get((fam, n, "aflr"), {}), S.get((fam, n, "lcam"), {}), "recovery_ap"
                else:
                    A, B, key = S.get((fam, n, test.split("−")[0]), {}), S.get((fam, n, "ebm"), {}), "test_auroc"
                ids = sorted(i for i in set(A) & set(B) if A[i].get(key) is not None and B[i].get(key) is not None)
                if len(ids) < 3:
                    continue
                d = np.array([A[i][key] - B[i][key] for i in ids])
                p = float(stats.ttest_1samp(d, 0).pvalue) if d.std() > 0 else 1.0
                cells.append([fam, n, len(ids), float(d.mean()), p])
        if not cells:
            continue
        for c, ph in zip(cells, holm([c[4] for c in cells])):
            thr = DELTA_S if test != "AP aflr−lcam" else 0.0
            ok = c[3] >= thr and c[3] > 0 and ph < 0.05
            res.setdefault(test, []).append(dict(family=c[0], n=c[1], seeds=c[2], delta=c[3], p=c[4], p_holm=float(ph), ok=ok))
            lines.append(f"| {test} | {c[0]} | {c[1]} | {c[2]} | {c[3]:+.3f} | {c[4]:.3g} | {ph:.3g} | {'**có**' if ok else ''} |")
    lines.append("")
    out["syn"] = res
    return res


def verdict(comp, synres, lines, out):
    lines += ["## 4. Quyết định sàng lọc (§5, khai báo trước)", ""]
    v_all = {}
    for c in CANDS:
        dev = [comp[(ds, c)] for ds in DEV if (ds, c) in comp]
        n_worse = sum(v["worse"] for v in dev)
        n_noninf = sum(v["noninf"] for v in dev)
        adv_a = [f"{ds}:{k}" for ds in DEV if (ds, c) in comp for k in comp[(ds, c)]["sec_adv"]]
        adv_b = [f"{r['family']} n={r['n']}" for r in synres.get(f"{c}−ebm", []) if r["ok"]]
        adv_c = [f"{r['family']} n={r['n']}" for r in synres.get("AP aflr−lcam", []) if r["ok"]] if c == "aflr" else []
        adv = bool(adv_a or adv_b or adv_c)
        complete = len(dev) == 4 and all(v["complete"] for v in dev)
        drop = n_worse >= 3 and not adv
        passed = (not drop) and n_noninf >= 2 and adv
        status = "LOẠI" if drop else "QUA" if passed else "không qua (không bị loại)"
        if not complete:
            status += " — tạm (chưa đủ dữ liệu)"
        v_all[c] = dict(n_dev=len(dev), n_worse=n_worse, n_noninf=n_noninf, adv_a=adv_a, adv_b=adv_b, adv_c=adv_c,
                        status=status)
        lines.append(f"- **{c}**: Δ < −δ_R trên {n_worse}/{len(dev)} dev; non-inferior {n_noninf}/{len(dev)}; "
                     f"lợi thế phụ (a) {adv_a or '–'}, (b) {adv_b or '–'}" + (f", (c) {adv_c or '–'}" if c == "aflr" else "")
                     + f" ⇒ **{status}**")
    out["verdict"] = v_all
    lines.append("")


def main():
    lines = ["# E050 — summary (tự sinh bởi `aggregate.py`; không sửa tay)", "",
             "Thăm dò/development (P8 screening). Không có dữ liệu confirmatory. Quy tắc: `methods/P8_METHOD_PORTFOLIO.md` §5.", ""]
    out = {}
    comp = real_section(load_real(), lines, out)
    synres = syn_section(load_syn(), lines, out)
    verdict(comp, synres, lines, out)
    (HERE / "summary.md").write_text("\n".join(lines) + "\n")
    (HERE / "summary.json").write_text(json.dumps(out, indent=1, default=float))
    print("\n".join(lines[-8:]))


if __name__ == "__main__":
    sys.exit(main())
