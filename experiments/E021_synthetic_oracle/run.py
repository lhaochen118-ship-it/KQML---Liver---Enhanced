"""E021 - P4.5 synthetic benchmark validation (G1 criterion F4).

(a) unit tests of benchmarks/synthetic (pytest subprocess);
(b) ORACLE check: model-agnostic interaction estimators applied to the TRUE noise-free link function
    (black box) on each family x 5 seeds, reference rows = the task's own complete sample (n rows);
    F4 passes for a family when mean recall@|E| of the primary estimator (superset TII vs the 2-section
    graph) >= 0.9; secondary estimators reported without gating;
(c) EBM sanity: additive EBM vs pairwise EBM on 4 families x 5 seeds (test AUROC on a fresh 5000-row
    sample from the same structure), + EBM pair-importance recovery and spurious-interaction share.
Run from repo root:  .venv/bin/python experiments/E021_synthetic_oracle/run.py
"""
import json
import os
import platform
import subprocess
import sys
import time
import warnings
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CFG = json.loads((HERE / "config.json").read_text())
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, str(CFG["threads"]))
sys.path.insert(0, str(ROOT))
warnings.filterwarnings("ignore")

import numpy as np  # noqa: E402

from benchmarks.synthetic import metrics as M  # noqa: E402
from benchmarks.synthetic.families import FAMILIES, list_families, make_task  # noqa: E402

LOG = open(HERE / "run.log", "w")


def log(msg):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    LOG.write(line + "\n")
    LOG.flush()


def summ(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return None
    a = np.asarray(xs, float)
    return {"mean": float(a.mean()), "sd": float(a.std(ddof=1)) if len(a) > 1 else 0.0,
            "min": float(a.min()), "max": float(a.max()), "n": int(len(a))}


# ------------------------------------------------------------------------------------- (a) tests
def run_tests():
    t0 = time.time()
    p = subprocess.run([sys.executable] + CFG["unit_tests"]["cmd"], cwd=ROOT, capture_output=True, text=True)
    tail = [ln for ln in p.stdout.strip().splitlines() if ln.strip()][-1:]
    res = {"cmd": "python " + " ".join(CFG["unit_tests"]["cmd"]), "returncode": p.returncode,
           "summary": tail[0] if tail else "", "seconds": round(time.time() - t0, 1)}
    log(f"(a) unit tests: rc={p.returncode} {res['summary']}")
    if p.returncode != 0:
        log(p.stdout[-4000:])
    return res


# ------------------------------------------------------------------------------------ (b) oracle
def oracle_one(fam, seed, oc):
    task = make_task(fam, seed=seed)
    g = task.gt
    Xr = task.X_full
    out = {"seed": seed, "d": g.d, "n_ref": len(Xr), "n_edges_superset": len(g.edges_superset),
           "n_edges_pure": len(g.edges_pure), "n_hyperedges": len(g.hyperedges),
           "bayes_auroc": g.info.get("bayes_auroc"),
           "main_effect_projection_auroc": g.info.get("main_effect_projection_auroc")}
    trip = "all" if g.hyperedges else None
    fa = M.fanova_mc(g.f, Xr, n_mc=oc["n_mc"], seed=oc["mc_seed"] + seed, triples=trip)
    sup_true = g.pair_strength("superset")
    out["nonadditive_share_est"] = fa.nonadditive_share()
    out["nonadditive_share_true"] = 1.0 - g.share_by_order().get(1, 0.0)
    out["n_evals_mc"] = fa.n_evals
    if g.edges_superset:
        out["tii"] = M.edge_recovery(fa.tii_pair, g.edges_superset, g.d, sup_true)
        import itertools
        cands = list(itertools.combinations(range(g.d), 2))
        out["tii_share_error"] = M.share_error(fa.shares("superset"), sup_true, cands)
        # evaluation-noise variant (noisy black box, e.g. finite-shot estimates)
        sd = oc["eval_noise_frac"] * float(np.std(g.f(Xr)))
        fn = M.fanova_mc(M.with_eval_noise(g.f, sd, seed=seed), Xr, n_mc=oc["n_mc"], seed=oc["mc_seed"] + seed,
                         signed=False)
        out["tii_evalnoise"] = M.edge_recovery(fn.tii_pair, g.edges_superset, g.d, sup_true)
        if g.spec["task"] == "classification":
            fp = M.fanova_mc(g.proba, Xr, n_mc=oc["n_mc"], seed=oc["mc_seed"] + seed, signed=False)
            out["tii_probability_scale"] = M.edge_recovery(fp.tii_pair, g.edges_superset, g.d, sup_true)
        # synergy sign agreement on pure pairs with a clear sign (|rho_syn| > 0.2)
        syn = g.info["pair_synergy"]
        agree = [np.sign(fa.signed_pair[tuple(map(int, k.split("-")))][1]) == np.sign(v["rho_syn"])
                 for k, v in syn.items() if abs(v["rho_syn"]) > 0.2]
        out["synergy_sign_agreement"] = float(np.mean(agree)) if agree else None
    else:
        out["tii_max_share"] = max(fa.shares("superset").values()) if fa.tii_pair else 0.0
        if g.spec["task"] == "classification":
            fp = M.fanova_mc(g.proba, Xr, n_mc=oc["n_mc"], seed=oc["mc_seed"] + seed, signed=False)
            out["probability_scale_nonadditive_share"] = fp.nonadditive_share()
            out["probability_scale_tii_max_share"] = max(fp.shares("superset").values())
    if g.edges_pure:
        out["pure"] = M.edge_recovery(fa.pure_pair, g.edges_pure, g.d, g.pair_strength("pure"))
    t0 = time.time()
    hs = M.h_statistic(g.f, Xr, n=oc["h_n"], seed=oc["mc_seed"] + seed)
    out["h_seconds"] = round(time.time() - t0, 2)
    if g.edges_pure:
        out["h_unnorm"] = M.edge_recovery(hs["H2_unnorm"], g.edges_pure, g.d, g.pair_strength("pure"))
        out["h_norm"] = M.edge_recovery(hs["H2"], g.edges_pure, g.d, g.pair_strength("pure"))
    else:
        v2 = float(np.var(g.f(Xr)))
        out["h_unnorm_max_share"] = max(hs["H2_unnorm"].values()) / v2 if v2 > 0 else 0.0
    if g.hyperedges:
        out["tii_triple"] = M.triple_recovery(fa.tii_triple, g.hyperedges, g.d, g.triple_strength())
    return out


def run_oracle():
    oc = CFG["oracle"]
    fams = sorted(FAMILIES) if oc["families"] == "all" else oc["families"]
    res = {}
    for fam in fams:
        t0 = time.time()
        rows = [oracle_one(fam, s, oc) for s in oc["seeds"]]
        agg = {}
        for key in ("tii", "pure", "h_unnorm", "h_norm", "tii_evalnoise", "tii_probability_scale", "tii_triple"):
            if key in rows[0]:
                agg[key] = {m: summ([r[key][m] for r in rows]) for m in ("recall", "precision", "f1", "auroc", "ap",
                                                                          "spearman_true", "spearman_all")}
        agg["nonadditive_share_est"] = summ([r["nonadditive_share_est"] for r in rows])
        agg["nonadditive_share_true"] = rows[0]["nonadditive_share_true"]
        if "tii_share_error" in rows[0]:
            agg["tii_share_mae"] = summ([r["tii_share_error"]["mae"] for r in rows])
        for k in ("synergy_sign_agreement", "tii_max_share", "probability_scale_nonadditive_share",
                  "probability_scale_tii_max_share", "h_unnorm_max_share"):
            if k in rows[0]:
                agg[k] = summ([r[k] for r in rows])
        has_int = FAMILIES[fam].has_interactions
        if has_int:
            rec = agg["tii"]["recall"]
            f4 = {"applies": True, "mean_recall": rec["mean"], "min_recall": rec["min"],
                  "pass": bool(rec["mean"] >= oc["recall_threshold"])}
        else:
            f4 = {"applies": False, "note": "no interactions; reported spurious-interaction checks instead"}
        res[fam] = {"F4": f4, "aggregate": agg, "per_seed": rows}
        msg = f"(b) {fam:22s} "
        if has_int:
            msg += f"TII recall mean={rec['mean']:.3f} min={rec['min']:.3f} pass={f4['pass']}"
            for k in ("pure", "h_unnorm", "tii_evalnoise", "tii_probability_scale", "tii_triple"):
                if k in agg:
                    msg += f" | {k} R={agg[k]['recall']['mean']:.3f}"
        else:
            msg += (f"(additive) TII max share={agg['tii_max_share']['max']:.2e}, prob-scale nonadditive="
                    f"{agg.get('probability_scale_nonadditive_share', {}).get('mean', float('nan')):.4f}")
        log(msg + f" [{time.time() - t0:.1f}s]")
    applicable = [f for f in res if res[f]["F4"]["applies"]]
    verdict = {"families_checked": applicable,
               "families_failed": [f for f in applicable if not res[f]["F4"]["pass"]],
               "all_pass": all(res[f]["F4"]["pass"] for f in applicable)}
    log(f"(b) F4 oracle verdict: {verdict}")
    return res, verdict


# -------------------------------------------------------------------------------- (c) EBM sanity
def run_ebm():
    from interpret.glassbox import ExplainableBoostingClassifier as EBC
    from sklearn.metrics import roc_auc_score
    ec = CFG["ebm_sanity"]
    out = {}
    for fam in ec["families"]:
        rows = []
        for seed in ec["seeds"]:
            task = make_task(fam, seed=seed)
            g = task.gt
            te = task.sample(ec["n_test"], data_seed=ec["test_data_seed_offset"] + seed)
            row = {"seed": seed, "bayes_auroc": g.info["bayes_auroc"],
                   "main_effect_projection_auroc": g.info["main_effect_projection_auroc"],
                   "n_train": len(task.y), "prevalence_train": float(task.y.mean())}
            for name, mp in ec["models"].items():
                t0 = time.time()
                m = EBC(random_state=seed, **ec["common"], **mp).fit(task.X, task.y)
                fit_s = time.time() - t0
                auc = float(roc_auc_score(te.y, m.predict_proba(te.X)[:, 1]))
                fa = M.fanova_mc(m.decision_function, task.X_full, n_mc=ec["tii_n_mc"], seed=seed, signed=False)
                r = {"test_auroc": auc, "fit_seconds": round(fit_s, 1),
                     "nonadditive_share": fa.nonadditive_share()}
                if mp["interactions"] > 0:
                    imp = M.ebm_pair_importance(m)
                    r["n_pair_terms"] = len(imp)
                    if g.edges_pure:
                        r["pair_importance_recovery"] = M.edge_recovery(imp, g.edges_pure, g.d, g.pair_strength("pure"))
                        r["tii_recovery"] = M.edge_recovery(fa.tii_pair, g.edges_superset, g.d,
                                                            g.pair_strength("superset"))
                    elif g.edges_superset:
                        r["tii_recovery"] = M.edge_recovery(fa.tii_pair, g.edges_superset, g.d,
                                                            g.pair_strength("superset"))
                row[name] = r
            row["delta_pair_minus_add"] = row["ebm_pairwise"]["test_auroc"] - row["ebm_additive"]["test_auroc"]
            rows.append(row)
            log(f"(c) {fam:20s} seed={seed} bayes={row['bayes_auroc']:.3f} add={row['ebm_additive']['test_auroc']:.3f} "
                f"pair={row['ebm_pairwise']['test_auroc']:.3f} d={row['delta_pair_minus_add']:+.3f} "
                f"[fit {row['ebm_additive']['fit_seconds']}+{row['ebm_pairwise']['fit_seconds']}s]")
        deltas = np.array([r["delta_pair_minus_add"] for r in rows])
        agg = {"bayes_auroc": summ([r["bayes_auroc"] for r in rows]),
               "ebm_additive_auroc": summ([r["ebm_additive"]["test_auroc"] for r in rows]),
               "ebm_pairwise_auroc": summ([r["ebm_pairwise"]["test_auroc"] for r in rows]),
               "delta_pair_minus_add": summ(list(deltas)),
               "n_seeds_pair_better": int((deltas > 0).sum()),
               "n_seeds_add_better_or_equal": int((deltas <= 0).sum()),
               "ebm_pairwise_nonadditive_share": summ([r["ebm_pairwise"]["nonadditive_share"] for r in rows]),
               "ebm_additive_nonadditive_share": summ([r["ebm_additive"]["nonadditive_share"] for r in rows])}
        if len(deltas) > 1:
            from scipy import stats
            agg["paired_t_p"] = float(stats.ttest_1samp(deltas, 0.0).pvalue)
            agg["wilcoxon_p"] = float(stats.wilcoxon(deltas).pvalue) if np.any(deltas != 0) else None
        for key in ("pair_importance_recovery", "tii_recovery"):
            vals = [r["ebm_pairwise"].get(key) for r in rows if r["ebm_pairwise"].get(key)]
            if vals:
                agg["ebm_pairwise_" + key] = {m: summ([v[m] for v in vals]) for m in ("recall", "f1", "auroc")}
        out[fam] = {"aggregate": agg, "per_seed": rows}
        log(f"(c) {fam}: add={agg['ebm_additive_auroc']['mean']:.3f} pair={agg['ebm_pairwise_auroc']['mean']:.3f} "
            f"delta={agg['delta_pair_minus_add']['mean']:+.4f}±{agg['delta_pair_minus_add']['sd']:.4f} "
            f"pair>add in {agg['n_seeds_pair_better']}/{len(rows)} seeds")
    return out


def main():
    import interpret
    import scipy
    import sklearn
    t_start = time.time()
    log(f"E021 start; python {platform.python_version()} numpy {np.__version__} scipy {scipy.__version__} "
        f"sklearn {sklearn.__version__} interpret {interpret.__version__}; threads={os.environ['OMP_NUM_THREADS']}")
    results = {"experiment": "E021_synthetic_oracle", "config": CFG,
               "env": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__,
                       "sklearn": sklearn.__version__, "interpret": interpret.__version__,
                       "platform": platform.platform()},
               "families": list_families()}
    results["unit_tests"] = run_tests()
    results["task_summaries"] = {}
    for fam in sorted(FAMILIES):
        g = make_task(fam, seed=0).gt
        results["task_summaries"][fam] = {
            "d": g.d, "n": int(g.spec["n"]), "n_relevant": len(g.relevant),
            "share_by_order": {str(k): v for k, v in sorted(g.share_by_order().items())},
            "n_edges_pure": len(g.edges_pure), "n_edges_superset": len(g.edges_superset),
            "n_hyperedges": len(g.hyperedges), "bayes_auroc": g.info.get("bayes_auroc"),
            "main_effect_projection_auroc": g.info.get("main_effect_projection_auroc"),
            "prevalence_observed": g.info.get("prevalence_observed"),
            "max_additive_r2_joint": max([t.get("additive_r2_joint", 0.0)
                                          for t in g.info["joint_diagnostics"].get("terms", [])] or [0.0])}
    results["oracle"], results["F4_oracle_verdict"] = run_oracle()
    results["ebm_sanity"] = run_ebm()
    results["F4"] = {"unit_tests_pass": results["unit_tests"]["returncode"] == 0,
                     "oracle_all_pass": results["F4_oracle_verdict"]["all_pass"]}
    results["F4"]["pass"] = results["F4"]["unit_tests_pass"] and results["F4"]["oracle_all_pass"]
    results["wall_seconds"] = round(time.time() - t_start, 1)
    (HERE / "results.json").write_text(json.dumps(results, indent=1, default=lambda o: o.tolist()
                                                  if isinstance(o, np.ndarray) else float(o)))
    log(f"F4 overall: {results['F4']}; wall {results['wall_seconds']} s")


if __name__ == "__main__":
    main()
