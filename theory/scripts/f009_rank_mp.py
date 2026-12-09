"""T-THEORY / F-009: high-precision (mpmath, 60 digits) rank of the Jacobian of the coefficient maps
   (w_1..w_13, phi) -> 29 real Fourier coefficients of g,   w -> 29 coefficients of (E, O).
Analytic derivatives (dRY/dw = -i/2 Y RY), exact DFT on N = 32 points (frequencies <= 14 < 16).
Double-precision finite differences are too noisy here because high-frequency coefficients are tiny.
Run: .venv/bin/python theory/scripts/f009_rank_mp.py
"""
import random
import mpmath as mp

mp.mp.dps = 60
N, K = 32, 14


def mm(A, B):
    return [[A[0][0]*B[0][0]+A[0][1]*B[1][0], A[0][0]*B[0][1]+A[0][1]*B[1][1]],
            [A[1][0]*B[0][0]+A[1][1]*B[1][0], A[1][0]*B[0][1]+A[1][1]*B[1][1]]]


def RX(t):
    c, s = mp.cos(t/2), mp.sin(t/2); return [[c, -1j*s], [-1j*s, c]]


def RY(t):
    c, s = mp.cos(t/2), mp.sin(t/2); return [[c, -s], [s, c]]


def dRY(t):
    c, s = mp.cos(t/2), mp.sin(t/2); return [[-s/2, -c/2], [c/2, -s/2]]


def state(z, w, k=None):
    """V|0> with optionally RY(w_k) replaced by its derivative."""
    U = RX(z)
    for j, wj in enumerate(w):
        U = mm(RX(z), mm(dRY(wj) if j == k else RY(wj), U))
    return [U[0][0], U[1][0]]


def ev(psi, chi, P):  # Re <psi|P|chi> for P in {Z, Y}
    if P == "Z":
        v = mp.conj(psi[0])*chi[0] - mp.conj(psi[1])*chi[1]
    else:
        v = mp.conj(psi[0])*(-1j)*chi[1] + mp.conj(psi[1])*(1j)*chi[0]
    return mp.re(v)


def coefs(vals):
    """Real Fourier coefficients a_0..a_K, b_1..b_K of samples on N equispaced points."""
    a, b = [], []
    for k in range(K+1):
        ck = mp.fsum(v*mp.cos(2*mp.pi*k*n/N) for n, v in enumerate(vals))*(1 if k == 0 else 2)/N
        a.append(ck)
        if k:
            b.append(mp.fsum(v*mp.sin(2*mp.pi*k*n/N) for n, v in enumerate(vals))*2/N)
    return a, b


def jacobians(w, phi):
    zs = [2*mp.pi*n/N for n in range(N)]
    psis = [state(z, w) for z in zs]
    E = [ev(p, p, "Z") for p in psis]; O = [ev(p, p, "Y") for p in psis]
    cols_g, cols_eo = [], []
    for k in range(13):
        dps = [state(z, w, k) for z in zs]
        dE = [2*ev(p, d, "Z") for p, d in zip(psis, dps)]
        dO = [2*ev(p, d, "Y") for p, d in zip(psis, dps)]
        dg = [mp.cos(phi)*e + mp.sin(phi)*o for e, o in zip(dE, dO)]
        a, b = coefs(dg); cols_g.append(a + b)
        aE, _ = coefs(dE); _, bO = coefs(dO); cols_eo.append(aE + bO)
    dphi = [-mp.sin(phi)*e + mp.cos(phi)*o for e, o in zip(E, O)]
    a, b = coefs(dphi); cols_g.append(a + b)
    Jg = mp.matrix(29, 14); Jeo = mp.matrix(29, 13)
    for j, c in enumerate(cols_g):
        for i in range(29): Jg[i, j] = c[i]
    for j, c in enumerate(cols_eo):
        for i in range(29): Jeo[i, j] = c[i]
    return Jg, Jeo


def main(draws=3):
    random.seed(2026)
    for d in range(draws):
        w = [mp.mpf(random.randint(1, 6283))/1000 for _ in range(13)]
        phi = mp.mpf(random.randint(1, 6283))/1000
        Jg, Jeo = jacobians(w, phi)
        sg = mp.svd_r(Jg, compute_uv=False); se = mp.svd_r(Jeo, compute_uv=False)
        fmt = lambda s: ", ".join(mp.nstr(x, 3) for x in sorted(s, reverse=True))
        print(f"draw {d}: singular values J_g (29x14): {fmt(sg)}")
        print(f"draw {d}: singular values J_EO (29x13): {fmt(se)}")


if __name__ == "__main__":
    main()
