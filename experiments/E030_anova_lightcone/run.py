"""E030 — T-INT I1 / T-THEORY: exact functional-ANOVA support of a data re-uploading PQC vs its causal light-cone.

No dataset is used (pure circuit analysis) -> exploratory, allowed before G1.

Circuit (m qubits, L layers): for l in 1..L: [RX(x_q) on every qubit q] -> [trainable Rot(a,b,c)=RZ(c)RY(b)RZ(a)
on every qubit] -> [entangler on every edge of graph G, in listed order]; then (final_rot=True) a trainable readout
Rot layer; observable Z_0. Variant cz/final_rot=False exposes the algebraic (commutation) shrinkage of the cone. Optionally a trainable Rot
layer before the first encoding (always on). x ~ Uniform[0, 2pi)^m.

Because each x_q enters once per layer through RX, the output is a trigonometric polynomial with integer frequencies
|w_q| <= L. Sampling on the grid of N = 2L+1 points per dimension recovers the Fourier coefficients exactly (FFT),
and under the uniform (product) measure the functional ANOVA term of S has variance sum_{w: supp(w)=S} |c_w|^2.

Cone: backward causal cone of Z_0 traced gate by gate; feature q is "in cone" if some encoding gate of x_q acts on a
qubit that is inside the cone at that time. Conj-2 (necessary): ANOVA var(S) > 0 => S subset of cone-features.
Genericity (sufficient direction, numerically): for random parameters, is var(S) > 0 for every nonempty S within the
cone features?  Output: results.json + summary.md
"""
from __future__ import annotations

import itertools
import json
import sys
import time
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent
TOL = 1e-22  # relative to total variance; float64 round-off of exact zeros is ~1e-32 absolute (sanity runs)


def graphs(m: int) -> dict[str, list[tuple[int, int]]]:
    chain = [(i, i + 1) for i in range(m - 1)]
    return {
        "none": [],
        "chain_0first": chain,                       # CNOT(0,1),(1,2),... in this order
        "chain_reversed_order": chain[::-1],         # same graph, gates applied from the far end towards qubit 0
        "ring": chain + ([(m - 1, 0)] if m > 2 else []),
        "star_center0": [(0, i) for i in range(1, m)],
        "star_center_last": [(m - 1, i) for i in range(m - 1)],
        "all_to_all": [(i, j) for i in range(m) for j in range(i + 1, m)],
    }


def rot(a, b, c):
    rz = lambda t: np.array([[np.exp(-1j * t / 2), 0], [0, np.exp(1j * t / 2)]])
    ry = lambda t: np.array([[np.cos(t / 2), -np.sin(t / 2)], [np.sin(t / 2), np.cos(t / 2)]])
    return rz(c) @ ry(b) @ rz(a)


def apply_1q(psi, U, q, m):
    """psi: (G, 2,...,2); U: (2,2) or (G,2,2)."""
    psi = np.moveaxis(psi, q + 1, -1)
    if U.ndim == 2:
        psi = psi @ U.T
    else:
        sh = psi.shape
        psi = np.einsum("gij,g...j->g...i", U, psi.reshape(sh[0], -1, 2)).reshape(sh)
    return np.moveaxis(psi, -1, q + 1)


def apply_2q(psi, kind, a, b):
    psi = psi.copy()
    idx = [slice(None)] * psi.ndim
    if kind == "cz":
        idx[a + 1] = 1; idx[b + 1] = 1
        psi[tuple(idx)] *= -1
    else:  # cnot control a target b
        idx[a + 1] = 1
        sub = psi[tuple(idx)]
        bb = b + 1 - (1 if b > a else 0)  # axis of b inside sub (axis a+1 removed)
        psi[tuple(idx)] = np.flip(sub, axis=bb)
    return psi


def cone_features(m, L, edges):
    """Backward causal cone of Z_0; returns set of features whose encoding gates touch the cone."""
    cone = {0}
    feats = set()
    for _ in range(L):  # walk layers backwards: entanglers (reverse order), then rot (no change), then encoding
        for (a, b) in reversed(edges):
            if a in cone or b in cone:
                cone |= {a, b}
        feats |= cone  # encoding of x_q acts on qubit q
    return feats


def run_one(m, L, edges, kind, rng, final_rot=True):
    N = 2 * L + 1
    grid = 2 * np.pi * np.arange(N) / N
    X = np.stack(np.meshgrid(*([grid] * m), indexing="ij"), -1).reshape(-1, m)  # (G, m)
    G = X.shape[0]
    psi = np.zeros((G,) + (2,) * m, complex)
    psi[(slice(None),) + (0,) * m] = 1
    for q in range(m):
        psi = apply_1q(psi, rot(*rng.uniform(0, 2 * np.pi, 3)), q, m)
    for _ in range(L):
        for q in range(m):
            t = X[:, q]
            c, s = np.cos(t / 2), np.sin(t / 2)
            U = np.empty((G, 2, 2), complex)
            U[:, 0, 0] = c; U[:, 1, 1] = c; U[:, 0, 1] = -1j * s; U[:, 1, 0] = -1j * s
            psi = apply_1q(psi, U, q, m)
        for q in range(m):
            psi = apply_1q(psi, rot(*rng.uniform(0, 2 * np.pi, 3)), q, m)
        for (a, b) in edges:
            psi = apply_2q(psi, kind, a, b)
    if final_rot:  # trainable readout rotation: otherwise Z_0 commutes with the last CZ / CNOT(control 0) layer
        for q in range(m):
            psi = apply_1q(psi, rot(*rng.uniform(0, 2 * np.pi, 3)), q, m)
    p = np.abs(psi) ** 2
    z0 = p[(slice(None), 0)].reshape(G, -1).sum(1) - p[(slice(None), 1)].reshape(G, -1).sum(1)
    F = np.fft.fftn(z0.reshape((N,) * m)) / N ** m
    P = np.abs(F) ** 2
    nz = np.stack(np.meshgrid(*([np.arange(N) != 0] * m), indexing="ij"), -1)  # which dims carry a nonzero freq
    total = P.sum() - P[(0,) * m]
    var = {}
    for r in range(1, m + 1):
        for S in itertools.combinations(range(m), r):
            mask = np.ones((N,) * m, bool)
            for q in range(m):
                mask &= nz[..., q] if q in S else ~nz[..., q]
            var[S] = float(P[mask].sum())
    return var, float(total)


def main(m_list=(2, 3, 4, 5), L_list=(1, 2, 3), n_seeds=10):
    rng = np.random.default_rng(2026)
    rows = []
    t0 = time.time()
    for m in m_list:
        for L in L_list:
            if (2 * L + 1) ** m > 200_000:
                continue
            for gname, edges in graphs(m).items():
                for kind, final_rot in (("cnot", True), ("cz", True), ("cz", False)):
                    if not edges and kind == "cz":
                        continue
                    cone = cone_features(m, L, edges)
                    for seed in range(n_seeds):
                        var, total = run_one(m, L, edges, kind, rng, final_rot)
                        nonzero = {S for S, v in var.items() if total > 0 and v / total > TOL}
                        inside = {S for S in var if set(S) <= cone}
                        rows.append({
                            "m": m, "L": L, "graph": gname, "entangler": kind if edges else "-", "seed": seed,
                            "final_rot": final_rot,
                            "cone_features": sorted(cone), "total_var": total,
                            "n_terms_inside_cone": len(inside),
                            "n_nonzero": len(nonzero),
                            "violations_outside_cone": sorted(map(list, nonzero - inside)),
                            "missing_inside_cone": sorted(map(list, inside - nonzero)),
                            "min_rel_var_inside_cone": min((var[S] / total for S in inside), default=None) if total else None,
                            "rel_var": {",".join(map(str, S)): v / total if total else 0 for S, v in var.items()},
                            "max_order_nonzero": max((len(S) for S in nonzero), default=0),
                            "var_by_order": {r: sum(v for S, v in var.items() if len(S) == r) / total if total else 0
                                             for r in range(1, m + 1)},
                        })
            print(f"m={m} L={L} done {time.time() - t0:.1f}s", flush=True)
    (OUT / "results.json").write_text(json.dumps(rows, indent=1))
    summarize(rows)


def md_table(df):
    fmt = lambda v: f"{v:.2f}" if isinstance(v, float) else str(v)
    out = ["| " + " | ".join(df.columns) + " |", "|" + "---|" * len(df.columns)]
    out += ["| " + " | ".join(fmt(v) for v in r) + " |" for r in df.itertuples(index=False)]
    return "\n".join(out)


def summarize(rows):
    import pandas as pd
    df = pd.DataFrame(rows)
    df["n_viol"] = df.violations_outside_cone.map(len)
    df["n_missing"] = df.missing_inside_cone.map(len)
    g = df.groupby(["m", "L", "graph", "entangler", "final_rot"]).agg(
        cone=("cone_features", lambda s: len(s.iloc[0])), terms_in_cone=("n_terms_inside_cone", "first"),
        nonzero_mean=("n_nonzero", "mean"), violations=("n_viol", "sum"), missing_mean=("n_missing", "mean"),
        max_order=("max_order_nonzero", "max")).reset_index()
    lines = ["# E030 summary (tự sinh)", "",
             f"Tổng số mạch: {len(df)}; tổng vi phạm Conj-2 (term ngoài cone khác 0): **{int(df.n_viol.sum())}**; "
             f"số mạch thiếu ít nhất 1 term trong cone: **{int((df.n_missing > 0).sum())}**", "",
             md_table(g)]
    miss = df[df.n_missing > 0]
    if len(miss):
        lines += ["", "## Các term trong cone bị triệt tiêu (ví dụ)", ""]
        for _, r in miss.drop_duplicates(["m", "L", "graph", "entangler", "final_rot"]).head(30).iterrows():
            lines.append(f"- m={r.m} L={r.L} {r.graph}/{r.entangler} final_rot={r.final_rot}: missing {r.missing_inside_cone[:8]}")
    (OUT / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:4]))


if __name__ == "__main__":
    if sys.argv[1:] == ["--summarize"]:
        summarize(json.loads((OUT / "results.json").read_text()))
    else:
        main()


def algebraic_cone_features(m, L, edges, kind, final_rot):
    """Commutation-aware backward cone of Z_0.
    CZ gates commute with each other and with Z, so a CZ layer expands the cone only to graph neighbours
    (simultaneously, independent of gate order), and a CZ layer directly before measuring Z_0 (no readout rotation)
    does not expand it at all. CNOT: sequential tracing as in `cone_features`."""
    cone, feats = {0}, set()
    for layer in range(L):  # backwards
        last = layer == 0
        if kind == "cz":
            if not (last and not final_rot):
                cone = cone | {b for a, b in edges if a in cone} | {a for a, b in edges if b in cone}
        else:
            for (a, b) in reversed(edges):
                if a in cone or b in cone:
                    cone |= {a, b}
        feats |= cone
    return feats


def check_algebraic(rows):
    """Does the algebraic cone predict the exact nonzero feature set (union of nonzero S)?"""
    ok = bad = 0
    for r in rows:
        kind = r["entangler"] if r["entangler"] != "-" else "cnot"
        edges = graphs(r["m"])[r["graph"]]
        pred = algebraic_cone_features(r["m"], r["L"], edges, kind, r["final_rot"])
        nonzero_feats = {int(q) for k, v in r["rel_var"].items() if v > TOL for q in k.split(",")}
        all_in = all(v > TOL for k, v in r["rel_var"].items() if {int(q) for q in k.split(",")} <= pred)
        if nonzero_feats <= pred and all_in:
            ok += 1
        else:
            bad += 1
    return ok, bad
