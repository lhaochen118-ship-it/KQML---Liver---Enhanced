"""X-2 second reader: stress test of Thm C (CZ, feature level: generic f depends on x_q  <=>  q in B_G(j, r),
r = L with readout Rot, L-1 without; W_0 optional) outside every grid used so far (E030, review A).

Graphs: Erdős–Rényi (possibly disconnected), uniformly random labelled trees (Prüfer), grids / tori / grids with
random diagonals; m <= 10, L <= 4, random root j (observable Z_j), random edge order per layer, readout ±, W_0 ±.
Main block "IN": every Rot slot an independent full-SU(2) rotation (the theorem's setting).
Extension blocks (not part of the theorem as stated; reported separately):
  RY  : Rot = RY only (KQML-style local field).  The Clifford-transport witness of Thm C only uses I and RY(pi/2),
        so Thm C's proof goes through verbatim -> prediction: ball exact.
  RX  : Rot = RX only (BasicEntangler-style; commutes with the encoding) -> no basis change, witness impossible.
  TIEQ: same full Rot on every qubit of a layer (tied across qubits) -> witness impossible (needs I and H on one layer).
  CNOT: control with CNOT instead of CZ (Prop S): compare exact feature set with ball, sequential cone, symplectic cone.

Decision (exact, no thresholds): for each feature q and each of 2 rational parameter points (independent primes),
evaluate the Laurent polynomial F at 2 random points u_{-q} in F_p^* and at u_q = eta^k (k < N = 2L+1); DFT in u_q.
Any nonzero coefficient with w_q != 0 certifies (rigorously) that f depends on x_q for generic theta.  Out-of-ball
features must give exactly 0 (Thm N, proved; consistency check).  In-ball features with no certificate at 2 points are
escalated to 3 more points; still none -> counterexample.
Float side (same normalised point): Monte-Carlo total Sobol index tau_q / Var f (K = 8 samples of x_{-q}, exact
variance in x_q on the N-point grid), to report the smallest in-ball index (H-P04 metric).
Run: .venv/bin/python theory/review/second_reader/sr_thmC.py      outputs thmC_results.jsonl, thmC_summary.log
"""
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

MASTER_SEED = 31209


def er(rng, m):
    p = float(rng.uniform(0.15, 0.6))
    return [(a, b) for a in range(m) for b in range(a + 1, m) if rng.random() < p]


def tree(rng, m):
    if m == 2:
        return [(0, 1)]
    pr = [int(x) for x in rng.integers(0, m, m - 2)]
    deg = [1] * m
    for x in pr:
        deg[x] += 1
    edges = []
    for x in pr:
        leaf = min(i for i in range(m) if deg[i] == 1)
        edges.append((min(leaf, x), max(leaf, x))); deg[leaf] -= 1; deg[x] -= 1
    u, v = [i for i in range(m) if deg[i] == 1]
    edges.append((u, v))
    return edges


def grid(rng, m):
    shapes = [(r, c) for r in range(2, 6) for c in range(r, 6) if r * c <= m and r * c >= 4]
    r, c = shapes[int(rng.integers(len(shapes)))]
    kind = str(rng.choice(["grid", "torus", "diag"])) if r >= 3 or c >= 3 else "grid"
    idx = lambda i, j: i * c + j
    edges = set()
    for i in range(r):
        for j in range(c):
            if j + 1 < c or (kind == "torus" and c >= 3):
                edges.add(tuple(sorted((idx(i, j), idx(i, (j + 1) % c)))))
            if i + 1 < r or (kind == "torus" and r >= 3):
                edges.add(tuple(sorted((idx(i, j), idx((i + 1) % r, j)))))
            if kind == "diag" and i + 1 < r and j + 1 < c and rng.random() < .5:
                edges.add((idx(i, j), idx(i + 1, j + 1)))
    return f"{kind}{r}x{c}", sorted(edges), r * c


def make_configs():
    rng = np.random.default_rng(MASTER_SEED)
    cfgs = []
    spec = [("IN", "full", "indep", "cz", 600), ("RY", "ry", "indep", "cz", 100), ("RX", "rx", "indep", "cz", 40),
            ("TIEQ", "full", "tie_qubits", "cz", 40), ("CNOT", "full", "indep", "cnot", 60)]
    for block, fam, tie, gate, n in spec:
        for _ in range(n):
            gk = str(rng.choice(["er", "tree", "grid"]))
            mmax = 10 if gate == "cz" else 6
            m = int(rng.integers(4, mmax + 1))
            if gk == "er":
                name, edges = "er", er(rng, m)
            elif gk == "tree":
                name, edges = "tree", tree(rng, m)
            else:
                name, edges, m = grid(rng, m)
            L = int(rng.integers(1, 5)); readout = bool(rng.random() < .6); w0 = bool(rng.random() < .6)
            root = int(rng.integers(m))
            layers = []
            for _l in range(L):
                e = list(edges); rng.shuffle(e)
                layers.append([(gate, *((a, b) if gate == "cz" or rng.random() < .5 else (b, a))) for a, b in e])
            cfgs.append(dict(cid=len(cfgs), block=block, family=fam, tying=tie, graph=name, m=m, L=L, edges=edges,
                             layers=[[list(g) for g in lay] for lay in layers], root=root, readout=readout, w0=w0,
                             seed=int(rng.integers(1 << 31))))
    return cfgs


def certify(cfg, point, q, n_u=2):
    """True if f certifiably depends on x_q at rational point #point."""
    m, L = cfg["m"], cfg["L"]; N = 2 * L + 1
    layers = [[tuple(g) for g in lay] for lay in cfg["layers"]]
    kf = E.keyfun_for(cfg["tying"])
    rng = np.random.default_rng(cfg["seed"] + 104729 * point + 13 * q)
    params = {k: E.rand_quat(rng, cfg["family"]) for k in E.all_keys(m, L, cfg["readout"], cfg["w0"], kf)}
    p = E.PRIMES[point % len(E.PRIMES)]
    F = E.Field(p, N)
    circ = E.Circuit(m, layers, {cfg["root"]: "Z"}, cfg["readout"], cfg["w0"], kf, params, F)
    base = np.array([pow(F.eta, k, p) for k in range(N)], dtype=np.int64)
    U = np.empty((n_u * N, m), dtype=np.int64)
    for s in range(n_u):
        U[s * N:(s + 1) * N] = rng.integers(1, p, m)
        U[s * N:(s + 1) * N, q] = base
    vals = circ.evaluate(U).reshape(n_u, N)
    zeta = F.eta * F.eta % p
    for s in range(n_u):
        for w in range(1, N):
            acc = 0
            for k in range(N):
                acc = (acc + int(vals[s, k]) * pow(zeta, (-w * k) % N, p)) % p
            if acc:
                return True
    return False


def float_sobol(cfg, K=8, n_tot=256):
    m, L = cfg["m"], cfg["L"]; N = 2 * L + 1
    layers = [[tuple(g) for g in lay] for lay in cfg["layers"]]
    kf = E.keyfun_for(cfg["tying"])
    rng = np.random.default_rng(cfg["seed"] + 999331)
    params = {k: E.rand_quat(rng, cfg["family"]) for k in E.all_keys(m, L, cfg["readout"], cfg["w0"], kf)}
    circ = E.Circuit(m, layers, {cfg["root"]: "Z"}, cfg["readout"], cfg["w0"], kf, params, E.Field(None))
    X = rng.uniform(0, 2 * np.pi, (n_tot, m))
    tot = float(np.var(circ.evaluate(np.exp(0.5j * X)).real))
    grid = 2 * np.pi * np.arange(N) / N
    tau = []
    for q in range(m):
        Xq = np.repeat(rng.uniform(0, 2 * np.pi, (K, m)), N, axis=0)
        Xq[:, q] = np.tile(grid, K)
        v = circ.evaluate(np.exp(0.5j * Xq)).real.reshape(K, N)
        c = np.fft.fft(v, axis=1) / N
        tau.append(float(np.mean(np.sum(np.abs(c[:, 1:]) ** 2, axis=1))))
    return tot, tau


def run(cfg):
    t0 = time.time()
    m, L = cfg["m"], cfg["L"]
    r = L if cfg["readout"] else L - 1
    dist = rlib.bfs_dist(m, [tuple(e) for e in cfg["edges"]], cfg["root"])
    ball = sorted(q for q, d in dist.items() if d <= r)
    dep, npts = [], []
    for q in range(m):
        got, k = False, 0
        tries = 2 if q not in ball else 5
        for k in range(tries):
            if certify(cfg, k, q):
                got = True
                break
            if q not in ball and k == 1:
                break
        dep.append(got); npts.append(k + 1)
    exact = sorted(q for q in range(m) if dep[q])
    tot, tau = float_sobol(cfg)
    rel = [t / tot if tot > 1e-28 else 0.0 for t in tau]
    out = dict(cfg, ball=ball, exact=exact, points_used=npts,
               nec_ok=set(exact) <= set(ball), suff_ok=set(ball) <= set(exact),
               min_rel_tau_in_ball=min([rel[q] for q in ball], default=None),
               max_abs_tau_out_ball=max([tau[q] for q in range(m) if q not in ball], default=0.0),
               float_tot=tot, seconds=round(time.time() - t0, 2))
    if cfg["block"] == "CNOT":
        layers = [[tuple(g) for g in lay] for lay in cfg["layers"]]
        obs = {cfg["root"]: "Z"}
        out["seq_cone"] = sorted(rlib.seq_cone(m, layers, obs) & set(range(m)))
        out["symplectic"] = sorted(q for q in range(m) if E.path_max_count(m, layers, obs, cfg["readout"], cfg["w0"], q) >= 1)
    return out


def summarize(res, path):
    lines = [f"configurations: {len(res)}"]
    for b in ["IN", "RY", "RX", "TIEQ", "CNOT"]:
        rs = [r for r in res if r["block"] == b]
        if not rs:
            continue
        gk = {g: sum(1 for r in rs if r["graph"].startswith(g)) for g in ("er", "tree", "grid", "torus", "diag")}
        mins = [r["min_rel_tau_in_ball"] for r in rs if r["min_rel_tau_in_ball"] is not None]
        feats = sum(len(r["ball"]) for r in rs)
        lines.append(f"[{b}] n={len(rs)} (graphs {gk}; m 4..{max(r['m'] for r in rs)}; L 1..{max(r['L'] for r in rs)}; "
                     f"readout {sum(r['readout'] for r in rs)}, W_0 {sum(r['w0'] for r in rs)}; in-ball (config,feature) pairs {feats})")
        lines.append(f"     necessity (exact ⊆ ball, Thm N): {sum(r['nec_ok'] for r in rs)}/{len(rs)}   "
                     f"sufficiency (ball ⊆ exact): {sum(r['suff_ok'] for r in rs)}/{len(rs)}   "
                     f"escalated in-ball features: {sum(sum(1 for q in r['ball'] if r['points_used'][q] > 2) for r in rs)}")
        if mins:
            lines.append(f"     float: min over configs of min in-ball tau_q/Var = {min(mins):.2e}; median {np.median(mins):.2e}; "
                         f"max out-of-ball |tau_q| = {max(r['max_abs_tau_out_ball'] for r in rs):.1e}")
        if b == "CNOT":
            lines.append(f"     exact feature set == ball {sum(r['exact'] == r['ball'] for r in rs)}/{len(rs)}; == sequential cone "
                         f"{sum(r['exact'] == r['seq_cone'] for r in rs)}/{len(rs)}; == symplectic cone (coarse path) "
                         f"{sum(r['exact'] == r['symplectic'] for r in rs)}/{len(rs)}")
        for r in [r for r in rs if not (r["nec_ok"] and r["suff_ok"])][:6]:
            lines.append(f"     mismatch cid={r['cid']} graph={r['graph']} m={r['m']} L={r['L']} root={r['root']} readout={r['readout']} "
                         f"w0={r['w0']} edges={r['edges']} ball={r['ball']} exact={r['exact']}")
    lines.append(f"CPU seconds: {sum(r['seconds'] for r in res):.0f}")
    txt = "\n".join(lines)
    print(txt)
    path.write_text(txt + "\n")


if __name__ == "__main__":
    cfgs = make_configs()
    print(len(cfgs), "configurations", flush=True)
    res = []
    with Pool(2) as pool, (HERE / "thmC_results.jsonl").open("w") as fh:
        for r in pool.imap_unordered(run, sorted(cfgs, key=lambda c: -c["m"] * c["L"]), chunksize=2):
            fh.write(json.dumps(r) + "\n"); fh.flush(); res.append(r)
    res.sort(key=lambda r: r["cid"])
    summarize(res, HERE / "thmC_summary.log")
