"""Independent adversarial checks of theory/CONJ2_MULTILAYER.md (reviewer code; uses only theory/review/rlib.py).

Sections (each prints one summary line + counterexamples if any):
 A  random CZ circuits (uniform graph per layer), readout on/off, W_0 on/off, L<=4, m<=6:
    Thm N (no term outside B_G(0,r)), Cor N1 degree bound deg_q <= r-d+1 (and how often tight), Thm C (feature set == ball),
    Thm T (exact terms subset of path terms), Conj T* (equality).
 B  random CNOT circuits with random orientation / order, readout on/off, W_0 on/off; mixed CZ+CNOT; per-layer different
    gate lists:  Thm N with sequential cone (+ per-layer degree count), Prop S counterexample, symplectic(path) feature set
    tightness, Thm T, Conj T*.
 C  other observables (X_0, Y_0, Z_0Z_1, X_0X_1, Z_0Z_2) for CZ/CNOT, readout off/on: Thm T and Conj T* (outside the
    stated scope of the document, which fixes Z_0).
 D  exhaustive: every connected graph on m<=6 vertices (networkx atlas) x every root, CZ, L=2, readout:
    Conj T* (all terms), Prop P2 (GF(2) system, both directions vs exact ANOVA), Cor P2'.
 E  exhaustive m<=5 (+ random sample m=6,7): CZ L=3 readout, L=3 no-readout, L=2 no-readout: Conj T*, and the
    "obstruction only at the boundary d = r" remark (CONJ2 s.7 item 3).
Seeds: numpy default_rng(4242 + task index).  Run: .venv/bin/python theory/review/r_conj2.py [sections]
"""
from __future__ import annotations

import itertools
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import networkx as nx
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rlib  # noqa: E402

OUT = Path(__file__).resolve().parent
MAXGRID = 120_000


def grid_ok(m, L):
    return (2 * L + 1) ** m <= MAXGRID


# ----------------------------------------------------------------------------------------- generic task
def run_task(task):
    m, layers, obs, readout, w0, seed = (task[k] for k in ("m", "layers", "obs", "readout", "w0", "seed"))
    rng = np.random.default_rng(4242 + seed)
    sets, degs, gaps = rlib.exact_terms(m, layers, obs, rng, readout=readout, w0=w0, n_seeds=task.get("n_seeds", 2))
    sigs = rlib.path_signatures(m, layers, obs, readout=readout, w0=w0)
    pt = rlib.path_terms(m, sigs)
    pt_naive = rlib.path_terms(m, rlib.path_signatures(m, layers, obs, readout=readout, w0=True))
    res = dict(task)
    res.update(exact=[sorted(s) for s in sets], seed_dep=len(set(sets)) > 1, path=sorted(pt),
               path_naive=sorted(pt_naive), degs=degs,
               max_zero=max(g[0] for g in gaps), min_nonzero=min(g[1] for g in gaps))
    E = sets[0]
    res["thmT_ok"] = all(s <= pt for s in sets)
    res["Tstar_ok"] = (not res["seed_dep"]) and E == pt
    res["Tstar_naive_ok"] = (not res["seed_dep"]) and E == pt_naive
    res["seq_feats"] = sorted(rlib.seq_cone(m, layers, obs))
    res["exact_feats"] = sorted(rlib.features(E))
    res["path_feats"] = sorted(rlib.features(pt))
    return res


def rand_graph(m, rng, p=None):
    p = rng.uniform(0.25, 0.8) if p is None else p
    return [(a, b) for a in range(m) for b in range(a + 1, m) if rng.random() < p]


def cz_layers(edges, L, rng, shuffle=True):
    out = []
    for _ in range(L):
        e = list(edges)
        if shuffle:
            rng.shuffle(e)
        out.append([("cz", a, b) for a, b in e])
    return out


# ----------------------------------------------------------------------------------------- section A
def section_A(pool):
    rng = np.random.default_rng(1)
    tasks = []
    while len(tasks) < 240:
        m = int(rng.integers(2, 7)); L = int(rng.integers(1, 5))
        if not grid_ok(m, L):
            continue
        edges = rand_graph(m, rng)
        readout = bool(rng.random() < 0.6); w0 = bool(rng.random() < 0.7)
        tasks.append(dict(sec="A", m=m, L=L, edges=edges, layers=cz_layers(edges, L, rng), obs={0: "Z"},
                          readout=readout, w0=w0, seed=len(tasks)))
    res = pool.map(run_task, tasks)
    n_thmN = n_deg = n_thmC = n_T = n_Ts = n_seed = 0
    tight = tot_deg = 0
    bad = []
    for r in res:
        m, L = r["m"], r["L"]
        rr = L if r["readout"] else L - 1
        dist = rlib.bfs_dist(m, r["edges"])
        ball = {q for q, d in dist.items() if d <= rr}
        okN = all(set(S) <= ball for s in r["exact"] for S in s)
        okdeg = True
        for deg in r["degs"]:
            for q in range(m):
                bound = rr - dist[q] + 1 if q in ball else 0
                okdeg &= deg[q] <= bound
                if q in ball:
                    tot_deg += 1; tight += deg[q] == bound
        okC = all(rlib.features(s) == ball for s in map(lambda z: [tuple(S) for S in z], r["exact"]))
        n_thmN += okN; n_deg += okdeg; n_thmC += okC; n_T += r["thmT_ok"]; n_Ts += r["Tstar_ok"]
        n_seed += r["seed_dep"]
        if not (okN and okdeg and okC and r["thmT_ok"] and r["Tstar_ok"]):
            bad.append({k: r[k] for k in ("m", "L", "edges", "readout", "w0", "exact", "path", "max_zero", "min_nonzero")}
                       | dict(okN=okN, okdeg=okdeg, okC=okC))
    gap = (max(r["max_zero"] for r in res), min(r["min_nonzero"] for r in res))
    print(f"[A] CZ random: {len(res)} circuits | Thm N {n_thmN} | Cor N1 deg bound {n_deg} (tight {tight}/{tot_deg} "
          f"feature-seeds) | Thm C {n_thmC} | Thm T {n_T} | Conj T* {n_Ts} | seed-dependent {n_seed} | "
          f"max zero rel {gap[0]:.1e}, min nonzero rel {gap[1]:.1e}")
    for b in bad[:10]:
        print("   [A-mismatch]", b)
    return res


# ----------------------------------------------------------------------------------------- section B
def seq_layer_counts(m, layers, obs):
    cone = set(obs); cnt = [0] * m
    for gates in reversed(layers):
        for kind, a, b in reversed(gates):
            if a in cone or b in cone:
                cone |= {a, b}
        for q in cone:
            cnt[q] += 1
    return cnt


def section_B(pool):
    rng = np.random.default_rng(2)
    tasks = []
    # the document's explicit counterexample (time order CNOT(2,1) then CNOT(0,1)), m=3, L=1, readout
    tasks.append(dict(sec="B", name="PropS_counterexample", m=3, L=1, layers=[[("cnot", 2, 1), ("cnot", 0, 1)]],
                      obs={0: "Z"}, readout=True, w0=True, seed=10_000))
    while len(tasks) < 260:
        m = int(rng.integers(2, 7)); L = int(rng.integers(1, 5))
        if not grid_ok(m, L):
            continue
        mode = rng.choice(["cnot", "cnot_perlayer", "mixed"])
        edges = rand_graph(m, rng)
        layers = []
        for _ in range(L):
            e = list(edges) if mode != "cnot_perlayer" else rand_graph(m, rng)
            rng.shuffle(e)
            g = []
            for a, b in e:
                if rng.random() < 0.5:
                    a, b = b, a
                kind = "cnot" if (mode != "mixed" or rng.random() < 0.5) else "cz"
                g.append((kind, a, b))
            layers.append(g)
        tasks.append(dict(sec="B", name=str(mode), m=m, L=L, layers=layers, obs={0: "Z"},
                          readout=bool(rng.random() < 0.6), w0=bool(rng.random() < 0.7), seed=len(tasks)))
    res = pool.map(run_task, tasks)
    n_N = n_deg = n_T = n_Ts = n_seed = seq_tight = path_tight = 0
    bad = []
    for r in res:
        m = r["m"]
        cnt = seq_layer_counts(m, r["layers"], r["obs"])
        okN = all(set(S) <= set(r["seq_feats"]) for s in r["exact"] for S in s)
        okdeg = all(d[q] <= cnt[q] for d in r["degs"] for q in range(m))
        n_N += okN; n_deg += okdeg; n_T += r["thmT_ok"]; n_Ts += r["Tstar_ok"]; n_seed += r["seed_dep"]
        seq_tight += r["seq_feats"] == r["exact_feats"]
        path_tight += r["path_feats"] == r["exact_feats"]
        if not (okN and okdeg and r["thmT_ok"] and r["Tstar_ok"]):
            bad.append({k: r[k] for k in ("name", "m", "L", "layers", "readout", "w0", "exact", "path")})
    ce = res[0]
    print(f"[B] Prop S counterexample: exact features {ce['exact_feats']}, sequential cone {ce['seq_feats']}, "
          f"path/symplectic features {ce['path_feats']}")
    print(f"[B] CNOT/mixed random: {len(res)} circuits | Thm N(seq) {n_N} | per-layer degree bound {n_deg} | Thm T {n_T} | "
          f"Conj T* {n_Ts} | seed-dependent {n_seed} | seq-cone feature set exact {seq_tight} | symplectic/path "
          f"feature set exact {path_tight}")
    for b in bad[:10]:
        print("   [B-mismatch]", b)
    return res


# ----------------------------------------------------------------------------------------- section C
def section_C(pool):
    rng = np.random.default_rng(3)
    tasks = []
    obs_list = [{0: "X"}, {0: "Y"}, {0: "Z", 1: "Z"}, {0: "X", 1: "X"}, {0: "Z", 2: "Z"}, {0: "Y", 1: "X"}]
    while len(tasks) < 200:
        m = int(rng.integers(3, 7)); L = int(rng.integers(1, 4))
        if not grid_ok(m, L):
            continue
        obs = obs_list[len(tasks) % len(obs_list)]
        if max(obs) >= m:
            continue
        edges = rand_graph(m, rng)
        kind = rng.choice(["cz", "cnot"])
        layers = []
        for _ in range(L):
            e = list(edges); rng.shuffle(e)
            layers.append([(str(kind), *((a, b) if rng.random() < 0.5 else (b, a))) for a, b in e])
        tasks.append(dict(sec="C", m=m, L=L, layers=layers, obs=obs, readout=bool(rng.random() < 0.4),
                          w0=bool(rng.random() < 0.7), seed=20_000 + len(tasks)))
    res = pool.map(run_task, tasks)
    n_T = sum(r["thmT_ok"] for r in res); n_Ts = sum(r["Tstar_ok"] for r in res)
    print(f"[C] other observables: {len(res)} circuits | Thm T {n_T} | Conj T* {n_Ts} | seed-dependent "
          f"{sum(r['seed_dep'] for r in res)}")
    for r in [r for r in res if not (r["thmT_ok"] and r["Tstar_ok"])][:10]:
        print("   [C-mismatch]", {k: r[k] for k in ("m", "L", "layers", "obs", "readout", "w0", "exact", "path")})
    return res


# ----------------------------------------------------------------------------------------- section D
def gf2_solvable(G, q):
    N0 = set(G[0]); N0c = N0 | {0}; M = N0 & set(G[q])
    nodes = sorted(N0c)
    for k in range(len(nodes) + 1):
        for T in itertools.combinations(nodes, k):
            T = set(T)
            if len(T & M) % 2 == 0:
                continue
            if all(len(set(G[v]) & T) % 2 == 0 for v in N0c - T):
                return True
    return False


def rooted_graphs(mmax, mmin=2):
    out = []
    for G in nx.graph_atlas_g():
        n = G.number_of_nodes()
        if n < mmin or n > mmax or not nx.is_connected(G):
            continue
        for root in G.nodes:
            perm = {root: 0}
            for v in G.nodes:
                if v != root:
                    perm[v] = len(perm)
            H = nx.relabel_nodes(G, perm)
            out.append(H)
    return out


def section_D(pool):
    Gs = rooted_graphs(6)
    tasks = []
    for i, H in enumerate(Gs):
        edges = sorted(tuple(sorted(e)) for e in H.edges)
        tasks.append(dict(sec="D", m=H.number_of_nodes(), L=2, edges=edges,
                          layers=[[("cz", a, b) for a, b in edges]] * 2, obs={0: "Z"}, readout=True, w0=True,
                          seed=30_000 + i))
    res = pool.map(run_task, tasks)
    n_Ts = sum(r["Tstar_ok"] for r in res)
    pairs = p2_agree = p2_zero = cor_app = cor_ok = 0
    p2_bad = []
    for r in res:
        H = nx.Graph(); H.add_nodes_from(range(r["m"])); H.add_edges_from(r["edges"])
        dist = nx.single_source_shortest_path_length(H, 0)
        for q, d in dist.items():
            if d != 2:
                continue
            pairs += 1
            exact_main = all((q,) in set(map(tuple, s)) for s in r["exact"])
            solv = gf2_solvable(H, q)
            p2_agree += solv == exact_main
            p2_zero += not exact_main
            if solv != exact_main:
                p2_bad.append((r["edges"], q, solv, exact_main))
            N0 = set(H[0])
            if not any(H.has_edge(a, b) for a, b in itertools.combinations(N0, 2)):
                cor_app += 1
                pred_zero = N0 <= set(H[q]) and len(N0) % 2 == 0
                cor_ok += pred_zero == (not exact_main)
    print(f"[D] exhaustive connected graphs m<=6 x roots, CZ L=2 readout: {len(res)} rooted graphs | Conj T* (all terms) "
          f"{n_Ts} | seed-dependent {sum(r['seed_dep'] for r in res)} | (graph,q) at d=2: {pairs}, GF(2) solvable <=> "
          f"exact main effect != 0: {p2_agree}, structural main-effect zeros {p2_zero} | Cor P2' applicable {cor_app}, "
          f"agrees with exact {cor_ok} | max zero rel {max(r['max_zero'] for r in res):.1e}, min nonzero rel "
          f"{min(r['min_nonzero'] for r in res):.1e}")
    for b in p2_bad[:10]:
        print("   [D-P2-mismatch]", b)
    for r in [r for r in res if not r["Tstar_ok"]][:10]:
        print("   [D-T*-mismatch]", {k: r[k] for k in ("m", "edges", "exact", "path")})
    return res


# ----------------------------------------------------------------------------------------- section E
def section_E(pool):
    rng = np.random.default_rng(5)
    G5 = rooted_graphs(5)
    G6 = rooted_graphs(6, 6); G7 = rooted_graphs(7, 7)
    tasks = []
    for cfg in (("L3_readout", 3, True), ("L3_noreadout", 3, False), ("L2_noreadout", 2, False)):
        pool_graphs = list(G5)
        idx6 = rng.choice(len(G6), 120, replace=False)
        pool_graphs += [G6[i] for i in idx6]
        if cfg[1] == 2:
            idx7 = rng.choice(len(G7), 60, replace=False)
            pool_graphs += [G7[i] for i in idx7]
        for H in pool_graphs:
            edges = sorted(tuple(sorted(e)) for e in H.edges)
            tasks.append(dict(sec="E", cfg=cfg[0], m=H.number_of_nodes(), L=cfg[1], edges=edges,
                              layers=[[("cz", a, b) for a, b in edges]] * cfg[1], obs={0: "Z"}, readout=cfg[2],
                              w0=True, seed=40_000 + len(tasks), n_seeds=2))
    res = pool.map(run_task, tasks)
    for cfg in ("L3_readout", "L3_noreadout", "L2_noreadout"):
        rs = [r for r in res if r["cfg"] == cfg]
        n_Ts = sum(r["Tstar_ok"] for r in rs)
        interior_zero = []
        n_with_zero = 0
        for r in rs:
            H = nx.Graph(); H.add_nodes_from(range(r["m"])); H.add_edges_from(r["edges"])
            dist = nx.single_source_shortest_path_length(H, 0)
            rr = r["L"] if r["readout"] else r["L"] - 1
            ball = sorted(q for q, d in dist.items() if d <= rr)
            exact = set(map(tuple, r["exact"][0]))
            zeros = [S for k in range(1, len(ball) + 1) for S in itertools.combinations(ball, k) if S not in exact]
            if zeros:
                n_with_zero += 1
            for S in zeros:
                if all(dist[q] < rr for q in S):
                    interior_zero.append((r["m"], r["edges"], S))
        print(f"[E] {cfg}: {len(rs)} rooted graphs | Conj T* {n_Ts} | seed-dependent "
              f"{sum(r['seed_dep'] for r in rs)} | graphs with structural zero terms in cone {n_with_zero} | zero terms "
              f"whose features all lie strictly inside the cone (d<r): {len(interior_zero)}")
        for z in interior_zero[:6]:
            print("   [E-interior-zero]", z)
        for r in [r for r in rs if not r["Tstar_ok"]][:6]:
            print("   [E-T*-mismatch]", {k: r[k] for k in ("m", "edges", "exact", "path")})
    return res


if __name__ == "__main__":
    secs = sys.argv[1:] or ["A", "B", "C", "D", "E"]
    allres = {}
    with Pool(4) as pool:
        for s in secs:
            t = time.time()
            allres[s] = globals()[f"section_{s}"](pool)
            print(f"    ({s}: {time.time() - t:.0f}s)", flush=True)
    for s, rs in allres.items():
        (OUT / f"r_conj2_{s}.json").write_text(json.dumps(rs, default=str))
