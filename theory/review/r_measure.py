"""Reviewer check: dependence of the CONJ2 term-level results on the input measure.
Thm N (terms outside the cone vanish) holds for every product measure; Lem P / Thm T / Prop P2 / Cor P2' use the
uniform measure on [0, 2pi).  Here: exact ANOVA variances of the same trigonometric polynomial under other product
measures, computed in closed form from the Fourier coefficients:
  f_S = sum_w c_w prod_{q in S} (e^{i w_q x_q} - m_q(w_q)) prod_{q not in S} m_q(w_q),   m_q(k) = E e^{i k x_q},
  Var f_S = sum_{w_S, w'_S} A(w_S) conj(A(w'_S)) prod_{q in S} [m(w_q - w'_q) - m(w_q) conj(m(w'_q))].
Circuits: ring-4 CZ L=2 readout (E030 exception), K_{2,4} (Cor P2'), ladder 2x3 (zeros {4},{2,4},{1,2,4}).
Seed: default_rng(77).  Run: .venv/bin/python theory/review/r_measure.py
"""
import itertools
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rlib  # noqa: E402

rng = np.random.default_rng(77)
CUR = {}


def char_uniform(lo, hi):
    def m(k):
        k = np.asarray(k, float)
        out = np.ones_like(k, complex)
        nz = k != 0
        out[nz] = (np.exp(1j * k[nz] * hi) - np.exp(1j * k[nz] * lo)) / (1j * k[nz] * (hi - lo))
        return out
    return m


def anova_measure(C, mchar, sets=None, sampler=None):
    mdim = C.ndim; N = C.shape[0]
    fr = np.fft.fftfreq(N, 1 / N).astype(int)
    var = {}
    allS = [S for r in range(1, mdim + 1) for S in itertools.combinations(range(mdim), r)]
    for S in (allS if sets is None else sets):
        if True:
            # A(w_S) = sum over w_{-S} c_w prod m(w_q)
            A = C.copy()
            for q in sorted(set(range(mdim)) - set(S), reverse=True):
                A = np.tensordot(A, mchar(fr), axes=([q], [0]))
            A = A.ravel()
            Ws = list(itertools.product(fr, repeat=len(S)))
            K = np.ones((len(Ws), len(Ws)), complex)
            Wa = np.array(Ws)
            for j in range(len(S)):
                a = Wa[:, j][:, None]; b = Wa[:, j][None, :]
                K *= mchar(a - b) - mchar(a) * np.conj(mchar(b))
            var[S] = float(np.real(np.conj(A) @ K.T @ A)) if False else float(np.real(A @ K @ np.conj(A)))
    if sets is not None:  # total variance by Monte Carlo (normalisation only)
        X = sampler((200_000, mdim))
        f = np.concatenate([rlib.evaluate(mdim, CUR["layers"], CUR["p"], {0: "Z"}, X[i:i + 20_000])[0]
                            for i in range(0, len(X), 20_000)])
        return var, float(f.var())
    Wall = np.array(list(itertools.product(fr, repeat=mdim)))
    c = np.array([C[tuple(w % N)] for w in Wall])
    mean = np.sum(c * np.prod(mchar(Wall), axis=1))
    D = Wall[:, None, :] - Wall[None, :, :]
    second = np.real(c @ np.prod(mchar(D), axis=2) @ np.conj(c))
    return var, float(second - abs(mean) ** 2)


cases = {
    "ring4_L2_readout": (4, [(0, 1), (1, 2), (2, 3), (3, 0)], [(2,)]),
    "K24_L2_readout": (6, [(a, b) for a in (0, 1) for b in (2, 3, 4, 5)], [(1,)]),
    "ladder2x3_L2_readout": (6, [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)], [(4,), (2, 4), (1, 2, 4)]),
}
measures = {"U[0,2pi)": (char_uniform(0, 2 * np.pi), (0, 2 * np.pi)), "U[0,pi]": (char_uniform(0, np.pi), (0, np.pi)),
            "U[-1,1]": (char_uniform(-1, 1), (-1, 1))}
for name, (m, edges, zeros) in cases.items():
    layers = [[("cz", a, b) for a, b in edges]] * 2
    p = rlib.random_params(m, 2, rng)
    C = rlib.fourier(m, layers, p, {0: "Z"})
    CUR.update(layers=layers, p=p)
    for mn, (mc, (lo, hi)) in measures.items():
        if m <= 4:
            var, tot = anova_measure(C, mc)
            s = sum(var.values())
        else:
            var, tot = anova_measure(C, mc, sets=zeros, sampler=lambda sh: rng.uniform(lo, hi, sh))
            s = float("nan")
        out = ", ".join(f"{S}: {var[S] / tot:.2e}" for S in zeros)
        outside = max([v / tot for S, v in var.items() if 3 in S] if name == "ring4_L2_readout" else [0.0])
        print(f"{name:22s} {mn:9s} sum ANOVA / Var = {s / tot:.12f} | rel var of uniform-measure structural zeros: {out}")
