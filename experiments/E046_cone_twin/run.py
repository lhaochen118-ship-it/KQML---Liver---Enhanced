"""E046 — Fourier twin on the REACHABLE SUPPORT (light cone) of the learned graph (exploratory, synthetic).

Why: in E045 the "same-graph" twin used only the learned pairs (+ triangles), whereas a CZ re-uploading PQC with L
layers + readout reaches every feature subset inside the graph ball B_G(q, r), r = L (Cor N1, theory/CONJ2_MULTILAYER.md).
The correct classical control (B5) is therefore a twin on that reachable support. For each E045 unit we take the
learned edge set and the PQC's val-selected n_layers L (pqc_learned row), and build groups = all feature subsets of
size 2..3 contained in some ball B_G(q, L) (order capped at 3, the highest order present in the suite). Same fit() as
E043 (K, C chosen on val; refit on train only); same split/test as E040/E045. No new choice uses the test set.
Usage: python run.py   -> results.jsonl
"""
from __future__ import annotations

import importlib.util
import itertools
import json
import sys
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E040, E043, E045 = (ROOT / "experiments" / x for x in ("E040_tint_topology", "E043_fourier_twin",
                                                       "E045_learned_topology_nsweep"))
sys.path[:0] = [str(E040), str(ROOT)]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


e040 = _load("e040run", E040 / "run.py")
sys.modules["run"] = e040
e043 = _load("e043run", E043 / "run.py")


def ball(adj, q, r):
    seen, dq = {q: 0}, deque([q])
    while dq:
        u = dq.popleft()
        if seen[u] == r:
            continue
        for v in adj.get(u, ()):
            if v not in seen:
                seen[v] = seen[u] + 1; dq.append(v)
    return set(seen)


def cone_groups(edges, d, L, max_order=3):
    adj = {}
    for a, b in edges:
        adj.setdefault(a, set()).add(b); adj.setdefault(b, set()).add(a)
    groups = set()
    for q in range(d):
        B = sorted(ball(adj, q, L))
        for k in range(2, max_order + 1):
            groups.update(itertools.combinations(B, k))
    return sorted(groups)


def one(args):
    (fam, n, seed), r = args
    S = e040.setup(fam, n, seed)
    edges = [tuple(e) for e in r["graph"]["edges"]]
    L = r["cfg"]["n_layers"]
    groups = cone_groups(edges, S["d"], L)
    res = e043.fit(S, groups)
    return dict(family=fam, n=n, seed=seed, model="twin_cone_learned", L=L, n_groups=len(groups), **res)


def main(workers=3):
    from concurrent.futures import ProcessPoolExecutor
    out = HERE / "results.jsonl"
    done = {(r["family"], r["n"], r["seed"]) for r in map(json.loads, out.read_text().splitlines())} if out.exists() else set()
    units = {}
    for f in sorted((E045 / "runs").glob("*.jsonl")):
        for l in f.read_text().splitlines():
            r = json.loads(l)
            if r["model"] == "pqc_learned":
                units[(r["family"], r["n"], r["seed"])] = r
    todo = [(k, r) for k, r in sorted(units.items(), key=lambda t: t[0][1]) if k not in done]
    with ProcessPoolExecutor(max_workers=workers) as ex, open(out, "a") as fo:
        for row in ex.map(one, todo):
            fo.write(json.dumps(row) + "\n"); fo.flush()
            print(row["family"], row["n"], row["seed"], row["L"], row["n_groups"], round(row["test_auroc"], 3), flush=True)


if __name__ == "__main__":
    main()
