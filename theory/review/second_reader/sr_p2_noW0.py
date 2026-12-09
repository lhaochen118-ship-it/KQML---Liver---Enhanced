"""Smallest counterexample to the converse of Prop P2 WITHOUT W_0 (review s.3 consequence (i) read in the review's own
setting, which allows "no W_0 + end condition").  Exhaustive over all graphs of the networkx atlas with <= 6 vertices
(connected), every root (relabelled to 0), every q with d(0,q) = 2; CZ, L = 2, readout Rot, observable Z_0:
    GF(2) system of Prop P2 solvable  but  refined coarse-path criterion (end condition {I,Z}^m) forbids main effect {q}.
The smallest instance is then simulated EXACTLY (mod-p certificate, 3 rational points) with and without W_0.
Run: .venv/bin/python theory/review/second_reader/sr_p2_noW0.py   -> p2_noW0.log
"""
import sys
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import numpy as np  # noqa: E402
import sr_engine as E  # noqa: E402
from sr_engine import rlib  # noqa: E402
from sr_post import gf2_solvable  # noqa: E402


def main():
    out = []
    found = []
    n_pairs = n_solv = n_bad = 0
    for G in nx.graph_atlas_g()[1:]:
        m = G.number_of_nodes()
        if m > 6 or not nx.is_connected(G) or m < 3:
            continue
        for root in G.nodes:
            perm = {root: 0}
            for v in G.nodes:
                if v != root:
                    perm[v] = len(perm)
            edges = sorted(tuple(sorted((perm[a], perm[b]))) for a, b in G.edges)
            adj = {v: set() for v in range(m)}
            for a, b in edges:
                adj[a].add(b); adj[b].add(a)
            dist = rlib.bfs_dist(m, edges, 0)
            layers = [[("cz", a, b) for a, b in edges]] * 2
            ref = rlib.path_terms(m, rlib.path_signatures(m, layers, {0: "Z"}, True, False))
            withw0 = rlib.path_terms(m, rlib.path_signatures(m, layers, {0: "Z"}, True, True))
            for q, d in dist.items():
                if d != 2:
                    continue
                n_pairs += 1
                sol = gf2_solvable(adj, q)
                assert sol == ((q,) in withw0)        # P2 reduction == coarse path criterion with W_0
                n_solv += sol
                if sol and (q,) not in ref:
                    n_bad += 1
                    found.append((m, len(edges), edges, q))
    out.append(f"rooted connected graphs <= 6 vertices, CZ, L=2, readout, Z_0: {n_pairs} (graph, root, q) with d(0,q)=2; "
               f"GF(2) solvable {n_solv} (always == coarse path with W_0); solvable but forbidden without W_0: {n_bad}")
    found.sort()
    m, ne, edges, q = found[0]
    out.append(f"smallest: m={m}, edges={edges}, q={q}")
    layers = [[("cz", a, b) for a, b in edges]] * 2
    for w0 in (True, False):
        kf = E.keyfun_for("indep")
        ok = []
        for i in range(3):
            rng = np.random.default_rng(4242 + i)
            params = {k: E.rand_quat(rng, "full") for k in E.all_keys(m, 2, True, w0, kf)}
            terms, _, _ = E.exact_terms_modp(m, layers, {0: "Z"}, True, w0, kf, params, E.PRIMES[i])
            ok.append((q,) in terms)
            if i == 0:
                var, tot, _ = E.float_anova(m, layers, {0: "Z"}, True, w0, kf, params)
                fl = var[(q,)] / tot
        out.append(f"   W_0 {'present' if w0 else 'absent '}: main effect {{{q}}} certified nonzero at {sum(ok)}/3 rational points; "
                   f"float rel. variance at point 1 = {fl:.2e}")
    txt = "\n".join(out)
    print(txt)
    (HERE / "p2_noW0.log").write_text(txt + "\n")


if __name__ == "__main__":
    main()
