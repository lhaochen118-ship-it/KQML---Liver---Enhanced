"""Validation of sr_engine against the first reviewer's rlib.py and against dense matrices.
Run: .venv/bin/python theory/review/second_reader/sr_validate.py   (log: sr_validate.log)
  V1  float engine == rlib.evaluate (CZ/CNOT circuits, same normalised Rot matrices)            max |diff|
  V2  float engine == dense 2^m x 2^m unitary product (all gates incl. non-monomial Cliffords)    max |diff|
  V3  TABLE (cz, cnot) == rlib's original symplectic rule on all 16 Pauli pairs
  V4  mod-p support == float support on clear cases; two primes / two rational points agree
  V5  known cases: ring-4 main effect {2} = 0 (E030), review no-W_0 counterexample (m=2), Prop S counterexample
"""
import itertools
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sr_engine as E  # noqa: E402
from sr_engine import rlib  # noqa: E402


def rand_circuit(rng, m, L, gateset):
    edges = [(a, b) for a in range(m) for b in range(a + 1, m) if rng.random() < 0.6] or [(0, 1)]
    layers = []
    for _ in range(L):
        e = list(edges); rng.shuffle(e)
        layers.append([(str(rng.choice(gateset)), *((a, b) if rng.random() < .5 else (b, a))) for a, b in e])
    return layers


def params_for(rng, m, L, readout, w0, family="full", tying="indep"):
    kf = E.keyfun_for(tying)
    return kf, {k: E.rand_quat(rng, family) for k in E.all_keys(m, L, readout, w0, kf)}


def dense_f(m, layers, obs, readout, w0, kf, params, x):
    """independent dense reference: build full unitaries with np.kron."""
    def emb1(U, q):
        mats = [np.eye(2)] * m; mats[q] = U
        out = np.array([[1.0 + 0j]])
        for M in mats:
            out = np.kron(out, M)
        return out
    def emb2(U4, a, b):
        dim = 1 << m
        G = np.zeros((dim, dim), complex)
        for i in range(dim):
            bits = [(i >> (m - 1 - k)) & 1 for k in range(m)]
            col = U4[:, bits[a] * 2 + bits[b]]
            for o in range(4):
                if abs(col[o]) > 0:
                    nb = list(bits); nb[a], nb[b] = o >> 1, o & 1
                    G[sum(v << (m - 1 - k) for k, v in enumerate(nb)), i] += col[o]
        return G
    def nrm(f):
        M, n = E.quat_matrix(f); return M / np.sqrt(n)
    U = np.eye(1 << m, dtype=complex)
    for op in E.build_ops(m, layers, readout, w0, kf):
        if op[0] == "u":
            U = emb1(nrm(params[op[2]]), op[1]) @ U
        elif op[0] == "x":
            t = x[op[1]]
            U = emb1(np.array([[np.cos(t / 2), -1j * np.sin(t / 2)], [-1j * np.sin(t / 2), np.cos(t / 2)]]), op[1]) @ U
        else:
            M, s = E.GATES[op[1]]
            U = emb2(M / s, op[2], op[3]) @ U
    P = np.array([[1.0 + 0j]])
    for q in range(m):
        P = np.kron(P, E._PAULI[rlib._CODE[obs.get(q, "I")]])
    psi = U[:, 0]
    return np.vdot(psi, P @ psi)


def main():
    rng = np.random.default_rng(20261209)
    out = []
    # V1
    worst = 0.0
    for t in range(40):
        m = int(rng.integers(2, 6)); L = int(rng.integers(1, 4)); readout = bool(rng.random() < .5); w0 = bool(rng.random() < .5)
        layers = rand_circuit(rng, m, L, ["cz", "cnot"])
        obs = [{0: "Z"}, {0: "X"}, {0: "Y", 1: "Z"}][t % 3] if m > 1 else {0: "Z"}
        kf, params = params_for(rng, m, L, readout, w0)
        nrm = lambda f: (lambda M, n: M / np.sqrt(n))(*E.quat_matrix(f))
        rp = {"w0": [nrm(params[kf(("w0", q))]) for q in range(m)] if w0 else None,
              "W": [[nrm(params[kf(("w", l, q))]) for q in range(m)] for l in range(L)],
              "R": [nrm(params[kf(("r", q))]) for q in range(m)] if readout else None}
        X = rng.uniform(0, 2 * np.pi, (16, m))
        ref, _ = rlib.evaluate(m, layers, rp, obs, X)
        circ = E.Circuit(m, layers, obs, readout, w0, kf, params, E.Field(None))
        val = circ.evaluate(np.exp(0.5j * X))
        worst = max(worst, np.abs(val - ref).max())
    out.append(f"V1 float engine vs rlib.evaluate (40 CZ/CNOT circuits x 16 points): max |diff| = {worst:.2e}")
    # V2
    worst = 0.0
    allg = sorted(E.GATES)
    for t in range(40):
        m = int(rng.integers(2, 5)); L = int(rng.integers(1, 3)); readout = bool(rng.random() < .5); w0 = bool(rng.random() < .5)
        layers = rand_circuit(rng, m, L, allg)
        obs = {0: "Z"} if t % 2 else {0: "X", m - 1: "Y"}
        fam = ["full", "ry", "rzry", "h"][t % 4]
        kf, params = params_for(rng, m, L, readout, w0, fam, ["indep", "tie_qubits"][t % 2])
        circ = E.Circuit(m, layers, obs, readout, w0, kf, params, E.Field(None))
        for _ in range(4):
            x = rng.uniform(0, 2 * np.pi, m)
            worst = max(worst, abs(circ.evaluate(np.exp(0.5j * x)[None])[0] - dense_f(m, layers, obs, readout, w0, kf, params, x)))
    out.append(f"V2 float engine vs dense kron unitaries (40 circuits, all {len(allg)} gates, families full/ry/rzry/H, "
               f"tied/untied): max |diff| = {worst:.2e}")
    # V3
    ok = all(E._heis(s, k, 0, 1) == E.RLIB_CLIFFORD_ORIG(s, k, 0, 1)
             for k in ("cz", "cnot") for s in itertools.product(range(4), repeat=2))
    out.append(f"V3 Heisenberg tables cz/cnot == rlib symplectic rule on 16 Pauli pairs: {ok}")
    # V4
    agree = tot = 0; prime_agree = 0; gap_lo, gap_hi = 0.0, 1.0
    for t in range(40):
        m = int(rng.integers(2, 5)); L = int(rng.integers(1, 3)); readout = bool(rng.random() < .5); w0 = bool(rng.random() < .5)
        layers = rand_circuit(rng, m, L, allg)
        obs = {0: "Z"}
        kf, params = params_for(rng, m, L, readout, w0)
        t1, mean1, _ = E.exact_terms_modp(m, layers, obs, readout, w0, kf, params, E.PRIMES[0])
        t2, mean2, _ = E.exact_terms_modp(m, layers, obs, readout, w0, kf, params, E.PRIMES[1])
        var, totv, _ = E.float_anova(m, layers, obs, readout, w0, kf, params)
        fl = {S for S, v in var.items() if v / totv > 1e-22} if totv > 1e-28 else set()
        gap_lo = max([gap_lo] + [var[S] / totv for S in var if S not in t1 and totv > 0])
        gap_hi = min([gap_hi] + [var[S] / totv for S in var if S in t1 and totv > 0])
        agree += (fl == t1); prime_agree += (t1 == t2 and mean1 == mean2); tot += 1
    out.append(f"V4 mod-p (p1) support == float support (rel>1e-22) {agree}/{tot}; p1 == p2 (same rational point) "
               f"{prime_agree}/{tot}; max float rel among mod-p zeros {gap_lo:.1e}, min among nonzeros {gap_hi:.1e}")
    # V5
    kf = E.keyfun_for("indep")
    ring4 = [[("cz", 0, 1), ("cz", 1, 2), ("cz", 2, 3), ("cz", 3, 0)]] * 2
    _, params = params_for(rng, 4, 2, True, True)
    t1, _, _ = E.exact_terms_modp(4, ring4, {0: "Z"}, True, True, kf, params, E.PRIMES[0])
    pred = rlib.path_terms(4, rlib.path_signatures(4, ring4, {0: "Z"}, True, True))
    out.append(f"V5a ring-4 CZ L=2 readout: (2,) in exact terms? {(2,) in t1}; exact == path {t1 == set(pred)}; #terms {len(t1)}")
    lay = [[("cz", 0, 1)]]
    _, params = params_for(rng, 2, 1, True, False)
    t1, _, _ = E.exact_terms_modp(2, lay, {0: "Z"}, True, False, kf, params, E.PRIMES[0])
    naive = rlib.path_terms(2, rlib.path_signatures(2, lay, {0: "Z"}, True, True))
    ref = rlib.path_terms(2, rlib.path_signatures(2, lay, {0: "Z"}, True, False))
    out.append(f"V5b no-W_0 m=2 CZ readout Z_0: exact {sorted(t1)}, naive path {sorted(naive)}, end-condition path {sorted(ref)}")
    lay = [[("cnot", 2, 1), ("cnot", 0, 1)]]
    _, params = params_for(rng, 3, 1, True, True)
    t1, _, _ = E.exact_terms_modp(3, lay, {0: "Z"}, True, True, kf, params, E.PRIMES[0])
    out.append(f"V5c Prop S CNOT(2,1);CNOT(0,1) L=1: exact features {sorted(rlib.features(t1))} (seq cone "
               f"{sorted(rlib.seq_cone(3, lay, {0: 'Z'}))})")
    txt = "\n".join(out)
    print(txt)
    (Path(__file__).resolve().parent / "sr_validate.log").write_text(txt + "\n")


if __name__ == "__main__":
    main()
