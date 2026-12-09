"""X-2 second reader: adversarial stress test of Conj T* (converse of Thm T) + Thm T + degree attainment + mean term.

In scope of the review s.3 statement ("IN"): every Rot slot an independent full-SU(2) rotation, Clifford two-qubit
gates, RX encoding, Pauli-string observable, uniform measure; W_0 present, or absent with the end condition
{I,Z}^m.  Out of scope ("OUT"): tied parameters (across qubits / layers / globally), restricted rotation families
(RY, RX, RZ·RY), missing Rot slots, fixed Hadamard slots, KQML-like layouts.  OUT blocks probe whether the scope
assumptions are really needed; a mismatch there is NOT a counterexample to the stated theorem.

Decision logic (no float thresholds):
  * term S certified NONZERO  <=>  some c_w with supp w = S is nonzero mod p at a rational parameter point
    (rigorous; see sr_engine docstring).  Generic support lower bound = union over parameter points.
  * term S predicted ZERO by the coarse-path criterion is a certified structural zero by Thm T (proved); the numerics
    only check consistency (a certified nonzero outside the prediction would refute Thm T or reveal a bug).
  * predicted-nonzero but zero mod p at both points -> escalation: 3 more (prime, point) pairs.  Still zero at all 5
    -> reported as a genuine generic zero (probability of a false zero per coefficient <= deg/p ~ 1e-7 per point).
  * float64 FFT-ANOVA at the same normalised point is recorded to quantify the 1e-22 threshold rule of E030/review.
Run: .venv/bin/python theory/review/second_reader/sr_tstar.py [--quick]   (2 worker processes)
Outputs: tstar_results.jsonl (one line per configuration), tstar_summary.log
"""
import itertools
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sr_engine as E  # noqa: E402
from sr_engine import rlib  # noqa: E402

ALLG = sorted(E.GATES)
MASTER_SEED = 91209


# ----------------------------------------------------------------------------- graph families
def named_graphs():
    G = {}
    for n in range(4, 8):
        G[f"ring{n}"] = [(i, (i + 1) % n) for i in range(n)]
        G[f"wheel{n}"] = [(0, i) for i in range(1, n)] + [(i, i % (n - 1) + 1) for i in range(1, n)]
        G[f"star{n}"] = [(0, i) for i in range(1, n)]
        G[f"path{n}"] = [(i, i + 1) for i in range(n - 1)]
    for n in range(4, 7):
        G[f"K{n}"] = [(a, b) for a in range(n) for b in range(a + 1, n)]
    for k in range(2, 6):    # K_{2,k}: side A = {0, 1}
        G[f"K2_{k}"] = [(a, 2 + b) for a in range(2) for b in range(k)]
    G["K3_3"] = [(a, 3 + b) for a in range(3) for b in range(3)]
    G["K3_4"] = [(a, 3 + b) for a in range(3) for b in range(4)]
    G["prism6"] = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]
    G["octahedron6"] = [(a, b) for a in range(6) for b in range(a + 1, 6) if b - a != 3]
    G["C6_13"] = [(i, (i + 1) % 6) for i in range(6)] + [(i, i + 3) for i in range(3)]
    G["C7_12"] = [(i, (i + 1) % 7) for i in range(7)] + [(i, (i + 2) % 7) for i in range(7)]
    G["ladder2x3"] = [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)]
    G["ladder2x4"] = [(0, 1), (1, 2), (2, 3), (4, 5), (5, 6), (6, 7), (0, 4), (1, 5), (2, 6), (3, 7)]
    G["cube8"] = [(a, b) for a in range(8) for b in range(a + 1, 8) if bin(a ^ b).count("1") == 1]
    G["diamond4"] = [(0, 1), (1, 2), (2, 3), (3, 0), (1, 3)]
    G["bowtie5"] = [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)]
    G["house5"] = [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)]
    G["ring4_pendant"] = [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4)]
    return G


def nverts(edges):
    return 1 + max(max(e) for e in edges) if edges else 1


def er_graph(rng, m, p):
    return [(a, b) for a in range(m) for b in range(a + 1, m) if rng.random() < p]


def p2_graph(rng):
    """Graphs around the GF(2) obstruction of Prop P2 / Cor P2': N(0) = {1..k}, q = k+1, extra vertices."""
    k = int(rng.integers(2, 5))
    kind = str(rng.choice(["indep_even_closed", "indep_odd_closed", "dep_closed", "partial", "indep_even_closed"]))
    if kind == "indep_even_closed" and k % 2:
        k = 2 if k == 3 else 4
    if kind == "indep_odd_closed" and k % 2 == 0:
        k = 3
    N0 = list(range(1, k + 1)); q = k + 1
    E_ = [(0, v) for v in N0]
    if kind == "partial":
        sub = [v for v in N0 if rng.random() < 0.6] or [N0[0]]
        E_ += [(v, q) for v in sub]
    else:
        E_ += [(v, q) for v in N0]
    if kind == "dep_closed":
        a, b = rng.choice(N0, 2, replace=False)
        E_.append((int(min(a, b)), int(max(a, b))))
    m = q + 1
    extra = int(rng.integers(0, max(1, 8 - m)))
    for t in range(extra):
        v = m; m += 1
        nb = rng.choice(list(range(1, v)), size=int(rng.integers(1, 3)), replace=False)
        E_ += [(int(u), v) for u in nb if int(u) != 0]
        if not any(v in e for e in E_):
            E_.append((q, v))
    return f"P2:{kind}:k{k}", sorted(set(E_)), m


def orient(rng, edges, mode, kinds, levels=None):
    out = []
    for a, b in edges:
        k = str(rng.choice(kinds))
        if mode == "random":
            a, b = (a, b) if rng.random() < .5 else (b, a)
        elif mode == "outward" and levels is not None:
            a, b = (a, b) if levels.get(a, 99) <= levels.get(b, 99) else (b, a)
        elif mode == "inward" and levels is not None:
            a, b = (a, b) if levels.get(a, 99) >= levels.get(b, 99) else (b, a)
        out.append((k, int(a), int(b)))
    return out


def layers_from_graph(rng, edges, L, kinds, mode="random", order="random", per_layer_graph=False, m=None):
    lev = rlib.bfs_dist(m, edges, 0) if m else None
    layers = []
    for l in range(L):
        e = list(edges)
        if per_layer_graph:
            e = [x for x in e if rng.random() < 0.75] or e[:1]
        if order == "random":
            rng.shuffle(e)
        elif order == "reversed":
            e = e[::-1]
        md = mode if mode != "alternate" else ("outward" if l % 2 == 0 else "inward")
        layers.append(orient(rng, e, md, kinds, lev))
    return layers


def size_ok(m, L):
    N = 2 * L + 1
    return N ** m * (1 << m) <= 1.1e7


def pick_L(rng, m, Ls=(1, 2, 3, 4)):
    ok = [L for L in Ls if size_ok(m, L)] or [1]
    w = np.array([0.35 if (2 * L + 1) ** m * (1 << m) > 3e6 else 1.0 for L in ok]); w /= w.sum()
    return int(rng.choice(ok, p=w))


def rand_obs(rng, m):
    kind = int(rng.integers(0, 5))
    if kind == 0:
        return {0: str(rng.choice(["X", "Y"]))}
    w = int(rng.integers(1, min(m, 3) + 1)) if kind < 4 else m
    qs = rng.choice(m, size=w, replace=False)
    return {int(q): str(rng.choice(["X", "Y", "Z"])) for q in qs}


# ----------------------------------------------------------------------------- configuration list
def make_configs(quick=False):
    rng = np.random.default_rng(MASTER_SEED)
    NG = named_graphs()
    cfgs = []

    def add(block, scope, name, m, layers, obs=None, readout=None, w0=None, family="full", tying="indep", special=None):
        cfgs.append(dict(cid=len(cfgs), block=block, scope=scope, graph=name, m=int(m), L=len(layers),
                         layers=[[list(g) for g in lay] for lay in layers],
                         obs={str(k): v for k, v in (obs or {0: "Z"}).items()},
                         readout=bool(rng.random() < .6) if readout is None else readout,
                         w0=bool(rng.random() < .6) if w0 is None else w0,
                         family=family, tying=tying, special=special or [], seed=int(rng.integers(1 << 31))))

    scale = 0.08 if quick else 1.0
    n = lambda k: max(2, int(round(k * scale)))
    # B1 P2-adversarial (CZ, mostly L=2 readout)
    for _ in range(n(220)):
        name, edges, m = p2_graph(rng)
        L = 2 if rng.random() < .6 else pick_L(rng, m, (2, 3))
        if not size_ok(m, L):
            L = 2
        if not size_ok(m, L):
            continue
        kinds = ["cz"] if rng.random() < .75 else ["cz", "cnot", "cy"]
        add("B1_P2adv", "IN", name, m, layers_from_graph(rng, edges, L, kinds, m=m),
            readout=bool(rng.random() < .8))
    # B2 symmetric graphs (frame/automorphism symmetries), several gate patterns
    names = list(NG)
    for _ in range(n(260)):
        name = str(rng.choice(names)); edges = NG[name]; m = nverts(edges)
        L = pick_L(rng, m)
        if not size_ok(m, L):
            continue
        pat = str(rng.choice(["cz", "cnot_out", "cnot_in", "cnot_alt", "uniform_other", "mixed"]))
        if pat == "cz":
            lay = layers_from_graph(rng, edges, L, ["cz"], order=str(rng.choice(["random", "canonical"])), m=m)
        elif pat.startswith("cnot"):
            mode = {"cnot_out": "outward", "cnot_in": "inward", "cnot_alt": "alternate"}[pat]
            lay = layers_from_graph(rng, edges, L, ["cnot"], mode=mode, order=str(rng.choice(["canonical", "random"])), m=m)
        elif pat == "uniform_other":
            g = str(rng.choice(ALLG))
            lay = layers_from_graph(rng, edges, L, [g], mode="outward", order="canonical", m=m)
        else:
            lay = layers_from_graph(rng, edges, L, ALLG, m=m)
        add("B2_symmetric", "IN", f"{name}:{pat}", m, lay)
    # B3 CNOT orientation adversarial
    for _ in range(n(200)):
        m = int(rng.integers(3, 8)); L = pick_L(rng, m)
        sty = str(rng.choice(["er_random", "basic_ring", "strong_ranges", "reversed_chain", "dcnot", "repeat_pair"]))
        if sty == "er_random":
            edges = er_graph(rng, m, float(rng.uniform(.3, .7))) or [(0, 1)]
            lay = layers_from_graph(rng, edges, L, ["cnot"], per_layer_graph=bool(rng.random() < .5), m=m)
        elif sty == "basic_ring":
            lay = [[("cnot", i, (i + 1) % m) for i in range(m)] for _ in range(L)]
        elif sty == "strong_ranges":
            lay = [[("cnot", i, (i + (l % (m - 1)) + 1) % m) for i in range(m)] for l in range(L)]
        elif sty == "reversed_chain":
            lay = [[("cnot", i + 1, i) for i in range(m - 1)][::(-1) ** l] for l in range(L)]
        elif sty == "dcnot":
            edges = er_graph(rng, m, .5) or [(0, 1)]
            lay = layers_from_graph(rng, edges, L, ["dcnot", "cnot"], m=m)
        else:   # gates repeated on the same edge (CNOT·CNOT = I) mixed with single ones
            edges = er_graph(rng, m, .5) or [(0, 1)]
            lay = []
            for _l in range(L):
                g = []
                for a, b in edges:
                    a, b = (a, b) if rng.random() < .5 else (b, a)
                    g.append(("cnot", a, b))
                    if rng.random() < .4:
                        g.append(("cnot", a, b))
                rng.shuffle(g); lay.append(g)
        add("B3_cnot", "IN", sty, m, lay)
    # B4 mixed Clifford gate sets (incl. non-monomial Hadamard-dressed gates), per-layer graphs
    for _ in range(n(220)):
        m = int(rng.integers(2, 8)); L = pick_L(rng, m)
        edges = er_graph(rng, m, float(rng.uniform(.25, .8))) or [(0, min(1, m - 1))]
        if m == 1:
            continue
        lay = layers_from_graph(rng, edges, L, ALLG, per_layer_graph=bool(rng.random() < .5), m=m)
        add("B4_mixed", "IN", "er", m, lay)
    # B5 observables (non-Z, multi-qubit, weight m) + mean term
    for _ in range(n(150)):
        m = int(rng.integers(2, 7)); L = pick_L(rng, m)
        edges = er_graph(rng, m, .5) or [(0, 1)]
        kinds = [["cz"], ["cnot"], ALLG][int(rng.integers(0, 3))]
        add("B5_observables", "IN", "er", m, layers_from_graph(rng, edges, L, kinds, m=m), obs=rand_obs(rng, m))
    # B6 degenerate structures
    for _ in range(n(100)):
        m = int(rng.integers(2, 7)); L = pick_L(rng, m)
        sty = str(rng.choice(["empty_layers", "swap_only", "disconnected", "single_edge_deep", "iswap_only", "cz_twice"]))
        if sty == "empty_layers":
            edges = er_graph(rng, m, .5) or [(0, 1)]
            lay = [layers_from_graph(rng, edges, 1, ALLG, m=m)[0] if rng.random() < .5 else [] for _ in range(L)]
        elif sty == "swap_only":
            edges = er_graph(rng, m, .5) or [(0, 1)]
            lay = layers_from_graph(rng, edges, L, ["swap"], m=m)
        elif sty == "disconnected":
            h = max(1, m // 2)
            edges = [(a, b) for a in range(h) for b in range(a + 1, h) if rng.random() < .7] + \
                    [(a, b) for a in range(h, m) for b in range(a + 1, m) if rng.random() < .7]
            lay = layers_from_graph(rng, edges or [(0, 1)], L, ["cz", "cnot", "iswap"], m=m)
        elif sty == "single_edge_deep":
            m = min(m, 4); L = pick_L(rng, m, (3, 4))
            lay = [[(str(rng.choice(ALLG)), 0, 1)] for _ in range(L)]
        elif sty == "iswap_only":
            edges = er_graph(rng, m, .6) or [(0, 1)]
            lay = layers_from_graph(rng, edges, L, ["iswap", "iswapdg"], m=m)
        else:
            edges = er_graph(rng, m, .6) or [(0, 1)]
            lay = [[x for e in layers_from_graph(rng, edges, 1, ["cz", "cnot"], m=m)[0] for x in (e, e)] for _ in range(L)]
        add("B6_degenerate", "IN", sty, m, lay)

    # ---------------- OUT of scope blocks
    def generic_layers(m, L):
        r = rng.random()
        if r < .35:
            name, edges, mm = p2_graph(rng)
            return name, mm, layers_from_graph(rng, edges, L, ["cz"], m=mm)
        if r < .6:
            name = str(rng.choice([k for k in NG if nverts(NG[k]) <= 6]))
            return name, nverts(NG[name]), layers_from_graph(rng, NG[name], L, ["cz"] if rng.random() < .5 else ["cnot"], m=nverts(NG[name]))
        edges = er_graph(rng, m, .5) or [(0, 1)]
        return "er", m, layers_from_graph(rng, edges, L, ALLG, m=m)

    out_specs = [("O1_tie_qubits", "full", "tie_qubits"), ("O2_tie_layers", "full", "tie_layers"),
                 ("O3_tie_all", "full", "tie_all"), ("O4_ry_only", "ry", "indep"), ("O5_rx_only", "rx", "indep"),
                 ("O6_rzry", "rzry", "indep")]
    for block, fam, tie in out_specs:
        for _ in range(n(50)):
            m0 = int(rng.integers(3, 7)); L = 2 if rng.random() < .6 else 3
            name, m, lay = generic_layers(m0, L)
            if not size_ok(m, L):
                lay = lay[:2]
            if not size_ok(m, len(lay)):
                continue
            add(block, "OUT", name, m, lay, family=fam, tying=tie)
    for block, val in (("O7_missing_rot", "id"), ("O8_fixed_H", "H")):
        for _ in range(n(50)):
            m0 = int(rng.integers(3, 7)); L = 2 if rng.random() < .6 else 3
            name, m, lay = generic_layers(m0, L)
            if not size_ok(m, len(lay)):
                lay = lay[:2]
            if not size_ok(m, len(lay)):
                continue
            ro, w0 = bool(rng.random() < .6), bool(rng.random() < .6)
            slots = ([("w0", q) for q in range(m)] if w0 else []) + [("w", l, q) for l in range(len(lay)) for q in range(m)] + \
                    ([("r", q) for q in range(m)] if ro else [])
            sp = [[list(s), val] for s in slots if rng.random() < .3]
            add(block, "OUT", name, m, lay, readout=ro, w0=w0, special=sp)
    for _ in range(n(50)):   # KQML-like layouts
        m = int(rng.integers(3, 7)); L = pick_L(rng, m, (1, 2, 3))
        if rng.random() < .5:   # QAOAEmbedding-like: RX(x), ZZ(pi/2) ring (Clifford stand-in), RY local fields
            lay = [[("zz90", i, (i + 1) % m) for i in range(m)] for _ in range(L)]
            add("O9_kqml_like", "OUT", "qaoa_ring_ry", m, lay, readout=False, w0=False, family="ry")
        else:                   # BasicEntanglerLayers-like: RX(x), trainable RX, CNOT ring
            lay = [[("cnot", i, (i + 1) % m) for i in range(m)] for _ in range(L)]
            add("O9_kqml_like", "OUT", "basic_ring_rx", m, lay, readout=False, w0=False, family="rx")
    return cfgs


# ----------------------------------------------------------------------------- worker
def build(cfg, seed):
    m, L = cfg["m"], cfg["L"]
    layers = [[tuple(g) for g in lay] for lay in cfg["layers"]]
    obs = {int(k): v for k, v in cfg["obs"].items()}
    base = E.keyfun_for(cfg["tying"])
    special = {tuple(s): v for s, v in cfg["special"]}
    def kf(s):
        v = special.get(tuple(s))
        if v == "id":
            return None
        if v == "H":
            return ("H",)
        return base(s)
    rng = np.random.default_rng(seed)
    params = {}
    for k in E.all_keys(m, L, cfg["readout"], cfg["w0"], kf):
        params[k] = "H" if k == ("H",) else E.rand_quat(rng, cfg["family"])
    return m, layers, obs, kf, params


def run(cfg):
    t0 = time.time()
    m, L = cfg["m"], cfg["L"]
    _, layers, obs, _, _ = build(cfg, cfg["seed"])
    ro, w0 = cfg["readout"], cfg["w0"]
    pred, pred_mean, _ = E.path_terms_and_mean(m, layers, obs, ro, w0)
    naive = rlib.path_terms(m, rlib.path_signatures(m, layers, obs, ro, True)) if not w0 else None
    pmax = [E.path_max_count(m, layers, obs, ro, w0, q) for q in range(m)]
    runs = []
    def one(i):
        mm, lay, ob, kf, params = build(cfg, cfg["seed"] + 7919 * i)
        terms, mean, deg = E.exact_terms_modp(mm, lay, ob, ro, w0, kf, params, E.PRIMES[i % len(E.PRIMES)])
        runs.append(dict(terms=terms, mean=mean, deg=deg))
        return kf, params
    kfA, paramsA = one(0)
    one(1)
    pred_set = set(pred)
    def union():
        U = set().union(*[r["terms"] for r in runs]); M = any(r["mean"] for r in runs)
        D = [max(r["deg"][q] for r in runs) for q in range(m)]
        return U, M, D
    U, M, D = union()
    escalated = False
    if U != pred_set or M != pred_mean or runs[0]["terms"] != runs[1]["terms"]:
        escalated = True
        for i in range(2, 5):
            one(i)
        U, M, D = union()
    # float at point A
    var, tot, mean2 = E.float_anova(m, layers, obs, ro, w0, kfA, paramsA)
    rel = {S: (v / tot if tot > 0 else 0.0) for S, v in var.items()}
    exA = runs[0]["terms"]
    # relative variances are meaningless when f is (numerically) constant: tot ~ 1e-32 is round-off
    zeros_rel = [rel[S] for S in rel if S not in exA] if tot > 1e-28 else []
    nz_rel = [rel[S] for S in rel if S in exA] if tot > 1e-28 else []
    thr = {S for S, v in rel.items() if tot > 1e-28 and v > 1e-22}
    # degree attainment: exact max |w_q| (union) vs path max n_q (only meaningful where q is a feature)
    deg_ok = all((D[q] == pmax[q]) if D[q] >= 0 else True for q in range(m))
    return dict(cfg, pred=sorted(pred_set), pred_mean=pred_mean, naive=sorted(naive) if naive is not None else None,
                exact_A=sorted(exA), exact_B=sorted(runs[1]["terms"]), exact_union=sorted(U), mean_union=M,
                n_points=len(runs), escalated=escalated,
                thmT_ok=U <= pred_set and (pred_mean or not M),
                tstar_ok=(U == pred_set and M == pred_mean),
                naive_ok=(set(naive) == U) if naive is not None else None,
                features_ok=rlib.features(U) == rlib.features(pred_set),
                deg_exact=D, deg_path=pmax, deg_ok=deg_ok,
                float_tot=tot, float_mean2_rel=(mean2 / tot if tot > 0 else None),
                float_max_rel_exact_zero=max(zeros_rel, default=0.0), float_min_rel_exact_nonzero=min(nz_rel, default=None),
                thr_matches_exact=(thr == exA), thr_false_zero=sorted(exA - thr), thr_false_nonzero=sorted(thr - exA),
                float_rel={",".join(map(str, S)): float(f"{v:.3e}") for S, v in rel.items() if v > 1e-40 or S in exA},
                seconds=round(time.time() - t0, 2))


def summarize(res, path):
    lines = []
    tot_in = [r for r in res if r["scope"] == "IN"]
    lines.append(f"configurations: {len(res)}  (IN scope {len(tot_in)}, OUT of scope {len(res) - len(tot_in)})")
    blocks = sorted({r["block"] for r in res})
    lines.append(f"{'block':18s} {'n':>5s} {'ThmT':>5s} {'T*':>5s} {'feat':>5s} {'deg':>5s} {'esc':>4s} {'thr=ex':>6s} "
                 f"{'noW0':>5s} {'naive':>5s}  maxrel(ex.zero) minrel(ex.nonzero)")
    for b in blocks + ["ALL_IN", "ALL_OUT"]:
        rs = [r for r in res if r["block"] == b] if not b.startswith("ALL") else \
             [r for r in res if r["scope"] == ("IN" if b == "ALL_IN" else "OUT")]
        if not rs:
            continue
        nw = [r for r in rs if not r["w0"]]
        mz = max(r["float_max_rel_exact_zero"] for r in rs)
        mn = min([r["float_min_rel_exact_nonzero"] for r in rs if r["float_min_rel_exact_nonzero"] is not None], default=float("nan"))
        lines.append(f"{b:18s} {len(rs):5d} {sum(r['thmT_ok'] for r in rs):5d} {sum(r['tstar_ok'] for r in rs):5d} "
                     f"{sum(r['features_ok'] for r in rs):5d} {sum(r['deg_ok'] for r in rs):5d} {sum(r['escalated'] for r in rs):4d} "
                     f"{sum(r['thr_matches_exact'] for r in rs):6d} {len(nw):5d} {sum(bool(r['naive_ok']) for r in nw):5d}  "
                     f"{mz:.1e}          {mn:.1e}")
    lines.append("columns: ThmT = certified-nonzero terms ⊆ path prediction (incl. mean); T* = generic support (union over "
                 "points) == prediction incl. mean term; feat = feature sets equal (symplectic-cone tightness); deg = max|w_q| "
                 "== max path count n_q for every q; esc = escalated to 5 points; thr=ex = float rel>1e-22 rule == exact "
                 "at point A; noW0 = #configs without W_0; naive = naive criterion (no end condition) exact among them")
    for r in res:
        if not r["thmT_ok"]:
            lines.append(f"  !! ThmT VIOLATION cid={r['cid']} {r['block']} {r['graph']}")
    for r in [r for r in tot_in if not r["tstar_ok"]]:
        lines.append(f"  !! IN-scope T* mismatch cid={r['cid']} {r['block']} {r['graph']} m={r['m']} L={r['L']} "
                     f"extra-zero={sorted(set(map(tuple, r['pred'])) - set(map(tuple, r['exact_union'])))} "
                     f"mean pred/exact={r['pred_mean']}/{r['mean_union']}")
    for r in [r for r in tot_in if not r["deg_ok"]][:10]:
        lines.append(f"  !! IN-scope degree mismatch cid={r['cid']} exact={r['deg_exact']} path={r['deg_path']}")
    outs = [r for r in res if r["scope"] == "OUT" and not r["tstar_ok"]]
    for b in sorted({r["block"] for r in outs}):
        r = min([r for r in outs if r["block"] == b], key=lambda r: (r["m"], r["L"], len(str(r["layers"]))))
        miss = sorted(set(map(tuple, r["pred"])) - set(map(tuple, r["exact_union"])))
        lines.append(f"  OUT smallest mismatch {b}: cid={r['cid']} m={r['m']} L={r['L']} graph={r['graph']} family={r['family']} "
                     f"tying={r['tying']} readout={r['readout']} w0={r['w0']} layers={r['layers']} obs={r['obs']} "
                     f"generic-zero-but-path-allowed={miss[:8]} mean pred/exact={r['pred_mean']}/{r['mean_union']}")
    thr_bad = [r for r in res if not r["thr_matches_exact"]]
    lines.append(f"threshold artefacts (float rel>1e-22 rule != exact at the same point): {len(thr_bad)} configs; "
                 f"false zeros (exact nonzero, float<=1e-22) {sum(len(r['thr_false_zero']) for r in thr_bad)} terms, "
                 f"false nonzeros {sum(len(r['thr_false_nonzero']) for r in thr_bad)} terms")
    for r in thr_bad[:8]:
        lines.append(f"   cid={r['cid']} {r['block']} m={r['m']} L={r['L']} false_zero={r['thr_false_zero'][:4]} "
                     f"false_nonzero={r['thr_false_nonzero'][:4]} rels={[r['float_rel'].get(','.join(map(str, S))) for S in r['thr_false_zero'][:4]]}")
    lines.append(f"CPU seconds (sum over configs): {sum(r['seconds'] for r in res):.0f}")
    txt = "\n".join(lines)
    print(txt)
    path.write_text(txt + "\n")


if __name__ == "__main__":
    quick = "--quick" in sys.argv
    cfgs = make_configs(quick)
    # compute budget (<= ~8 CPU-h for all of X-2, machine shared): keep every second of the heaviest configurations
    # (grid (2L+1)^m * 2^m >= 5e6, i.e. m=7 L=2 and m=6 L=3), selected by cid parity (deterministic, not by outcome)
    cost = lambda c: (2 * c["L"] + 1) ** c["m"] * (1 << c["m"])
    cfgs = [c for c in cfgs if cost(c) < 5e6 or c["cid"] % 2 == 0]
    print(f"{len(cfgs)} configurations ({sum(c['scope'] == 'IN' for c in cfgs)} IN scope)", flush=True)
    out = HERE / ("tstar_results_quick.jsonl" if quick else "tstar_results.jsonl")
    res = []
    done = set()
    if out.exists():   # resume: keep finished configurations
        for line in out.open():
            r = json.loads(line)
            for k in ("pred", "exact_A", "exact_B", "exact_union", "naive", "thr_false_zero", "thr_false_nonzero"):
                if r.get(k) is not None:
                    r[k] = [tuple(S) for S in r[k]]
            if any(c["cid"] == r["cid"] for c in cfgs):
                res.append(r); done.add(r["cid"])
        out.write_text("".join(json.dumps(dict(r, **{k: [list(S) for S in r[k]] for k in ("pred", "exact_A", "exact_B",
                       "exact_union", "thr_false_zero", "thr_false_nonzero")}, naive=[list(S) for S in r["naive"]]
                       if r.get("naive") is not None else None)) + "\n" for r in res))
    todo = [c for c in cfgs if c["cid"] not in done]
    print(f"resuming: {len(done)} done, {len(todo)} to run", flush=True)
    # big ones first for load balance
    order = sorted(todo, key=lambda c: -cost(c))
    with Pool(2) as pool, out.open("a") as fh:
        for i, r in enumerate(pool.imap_unordered(run, order, chunksize=1)):
            rr = dict(r)
            for k in ("pred", "exact_A", "exact_B", "exact_union", "naive", "thr_false_zero", "thr_false_nonzero"):
                if rr.get(k) is not None:
                    rr[k] = [list(S) for S in rr[k]]
            fh.write(json.dumps(rr) + "\n"); fh.flush()
            res.append(r)
            if (i + 1) % 50 == 0:
                print(f"  done {i + 1}/{len(todo)}  in-scope T* ok so far {sum(x['tstar_ok'] for x in res if x['scope'] == 'IN')}"
                      f"/{sum(x['scope'] == 'IN' for x in res)}", flush=True)
    res.sort(key=lambda r: r["cid"])
    summarize(res, HERE / ("tstar_summary_quick.log" if quick else "tstar_summary.log"))
