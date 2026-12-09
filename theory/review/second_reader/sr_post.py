"""Post-processing of tstar_results.jsonl (no new simulation):
  P2   Prop P2 both directions on CZ-only, single-graph, L = 2, readout, observable Z_0 configurations:
       GF(2) system solvable  <=>  main effect {q} generically nonzero (exact, union over rational points),
       for every q with d(0, q) = 2; split by W_0 present / absent.  Cor P2' on the subset with N(0) independent.
  B73  CONJ2 s.7 item 3 ("obstruction only at the boundary of the cone"): among CZ-only single-graph configurations
       (observable Z_0), count generic structural zeros S (nonempty, S inside the ball B(0,r)) that contain NO feature
       at distance exactly r.
Run: .venv/bin/python theory/review/second_reader/sr_post.py   -> post_summary.log
"""
import itertools
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from sr_engine import rlib  # noqa: E402


def gf2_solvable(adj, q):
    N0 = adj[0]; Nc = sorted(N0 | {0}); M = N0 & adj[q]
    for r in range(len(Nc) + 1):
        for T in itertools.combinations(Nc, r):
            T = set(T)
            if len(T & M) % 2 == 1 and all(len(adj[v] & T) % 2 == 0 for v in Nc if v not in T):
                return True
    return False


def main():
    res = [json.loads(l) for l in (HERE / "tstar_results.jsonl").open()]
    out = []
    rows = {True: [0, 0, 0, 0], False: [0, 0, 0, 0]}   # w0 -> [pairs, agree, solvable&zero, unsolvable&nonzero]
    corp = {True: [0, 0], False: [0, 0]}
    bad = []
    b73 = {w: {"configs": 0, "zeros_in_ball": 0, "interior_zeros": 0} for w in (True, False)}
    b73_ex = []
    for r in res:
        if r["scope"] != "IN" or r["obs"] != {"0": "Z"}:
            continue
        lay = r["layers"]
        if not all(g[0] == "cz" for l in lay for g in l):
            continue
        es = [frozenset(g[1:]) for g in lay[0]]
        if any({frozenset(g[1:]) for g in l} != set(es) for l in lay):
            continue
        m = r["m"]
        adj = {v: set() for v in range(m)}
        for e in es:
            a, b = tuple(e); adj[a].add(b); adj[b].add(a)
        dist = rlib.bfs_dist(m, [tuple(e) for e in es], 0)
        ex = {tuple(S) for S in r["exact_union"]}
        if r["L"] == 2 and r["readout"]:
            for q, d in dist.items():
                if d != 2:
                    continue
                sol = gf2_solvable(adj, q); nz = (q,) in ex
                w = rows[r["w0"]]; w[0] += 1; w[1] += (sol == nz); w[2] += (sol and not nz); w[3] += ((not sol) and nz)
                if sol != nz:
                    bad.append((r["cid"], r["w0"], q, sol, nz))
                N0 = adj[0]
                if all(not (adj[a] & N0) for a in N0):   # N(0) independent
                    pred_zero = N0 <= adj[q] and len(N0) % 2 == 0
                    corp[r["w0"]][0] += 1; corp[r["w0"]][1] += (pred_zero == (not nz))
        # s.7.3
        rr = r["L"] if r["readout"] else r["L"] - 1
        ball = {v for v, d in dist.items() if d <= rr}
        bb = b73[r["w0"]]; bb["configs"] += 1
        for k in range(1, len(ball) + 1):
            for S in itertools.combinations(sorted(ball), k):
                if S in ex:
                    continue
                bb["zeros_in_ball"] += 1
                if all(dist[v] < rr for v in S):
                    bb["interior_zeros"] += 1
                    if len(b73_ex) < 5:
                        b73_ex.append((r["cid"], r["graph"], r["m"], r["L"], r["readout"], r["w0"], S))
    # symplectic-cone tightness WITHOUT W_0: naive coarse path (no end condition) vs exact feature set
    nw = [r for r in res if r["scope"] == "IN" and not r["w0"]]
    feat = lambda T: {q for S in T for q in S}
    nfe = [r for r in nw if feat(r["naive"]) != feat(r["exact_union"])]
    out.append(f"no-W_0 IN-scope configs: {len(nw)}; naive criterion term set exact {sum(r['naive_ok'] for r in nw)}; "
               f"naive (end-condition-free) symplectic cone == exact feature set {len(nw) - len(nfe)}")
    for r in nfe[:3]:
        out.append(f"   feature-level failure without W_0: cid={r['cid']} m={r['m']} L={r['L']} layers={r['layers']} obs={r['obs']} "
                   f"readout={r['readout']} naive feats={sorted(feat(r['naive']))} exact feats={sorted(feat(r['exact_union']))}")
    for w0 in (True, False):
        p = rows[w0]
        out.append(f"P2 (CZ, L=2, readout, Z_0, d(0,q)=2) W_0={'present' if w0 else 'absent '}: {p[0]} (config,q) pairs; "
                   f"GF(2)-solvable <=> exact main effect nonzero: {p[1]}/{p[0]}; solvable but generic zero: {p[2]}; "
                   f"unsolvable but nonzero (would refute P2 vanishing direction): {p[3]}")
        out.append(f"   Cor P2' (N(0) independent subset): {corp[w0][1]}/{corp[w0][0]}")
    for b in bad[:10]:
        out.append(f"   disagreement cid={b[0]} w0={b[1]} q={b[2]} solvable={b[3]} exact_nonzero={b[4]}")
    for w in (True, False):
        bb = b73[w]
        out.append(f"s7.3 boundary claim, W_0 {'present' if w else 'absent'} (CZ single-graph Z_0 IN-scope configs: {bb['configs']}): "
                   f"generic zeros S ⊆ ball {bb['zeros_in_ball']}, of which with all features strictly inside (d < r): {bb['interior_zeros']}")
    for e in b73_ex:
        out.append(f"   interior zero: cid={e[0]} graph={e[1]} m={e[2]} L={e[3]} readout={e[4]} w0={e[5]} S={e[6]}")
    txt = "\n".join(out)
    print(txt)
    (HERE / "post_summary.log").write_text(txt + "\n")


if __name__ == "__main__":
    main()
