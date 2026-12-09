"""1-D basis functions that are exactly centred and unit-variance under the reference marginal.

Reference marginal of every feature: X_j ~ Uniform[-1, 1] (the generator produces uniform marginals
through a Gaussian copula, so this holds with and without feature correlation).

Every basis phi satisfies E[phi(X)] = 0 and E[phi(X)^2] = 1 under Uniform[-1, 1]:
  * closed form for legendre / fourier / step / sign / abs;
  * composite Gauss-Legendre quadrature (split at knots / kinks) for spline / sigmoid. For splines the
    quadrature is exact up to round-off (piecewise polynomial of degree <= 6, 16 nodes per panel).
A product of such factors over distinct, *independent* variables is therefore a pure functional-ANOVA
component (Hoeffding): all its lower-order marginal integrals vanish.
"""
from __future__ import annotations

import numpy as np
from numpy.polynomial import legendre as _leg
from scipy.interpolate import BSpline

_GL_X, _GL_W = np.polynomial.legendre.leggauss(16)


def composite_gl(fun, breakpoints=(), n_panels=64):
    """Integrate fun over [-1, 1] with composite 16-point Gauss-Legendre, splitting at breakpoints."""
    edges = np.unique(np.concatenate([np.linspace(-1.0, 1.0, n_panels + 1),
                                      np.clip(np.asarray(breakpoints, float), -1.0, 1.0)]))
    a, b = edges[:-1, None], edges[1:, None]
    x = 0.5 * (b - a) * _GL_X[None, :] + 0.5 * (a + b)
    w = 0.5 * (b - a) * _GL_W[None, :]
    return float(np.sum(w * fun(x)))


class Basis1D:
    """phi(x) = (raw(x) - shift) / scale, with shift/scale making phi mean-0 / variance-1 on U[-1,1]."""

    def __init__(self, kind: str, **params):
        self.kind = kind
        self.params = params
        self._spline = None
        if kind == "legendre":
            k = int(params["k"])
            assert k >= 1
            self._coef = np.zeros(k + 1)
            self._coef[k] = 1.0
            self.shift, self.scale = 0.0, 1.0 / np.sqrt(2 * k + 1)
        elif kind == "fourier":
            k = int(params["k"])
            assert k >= 1
            self.shift, self.scale = 0.0, 1.0 / np.sqrt(2.0)
        elif kind == "step":  # 1[x > c]
            c = float(params["c"])
            p = (1.0 - c) / 2.0
            assert 0 < p < 1
            self.shift, self.scale = p, np.sqrt(p * (1 - p))
        elif kind == "sign":  # sign(x): mean 0, var 1 exactly
            self.shift, self.scale = 0.0, 1.0
        elif kind == "abs":  # |x|: mean 1/2, var 1/12
            self.shift, self.scale = 0.5, np.sqrt(1.0 / 12.0)
        elif kind in ("spline", "sigmoid"):
            if kind == "spline":
                t = np.asarray(params["knots"], float)
                c = np.asarray(params["coefs"], float)
                self._spline = BSpline(t, c, 3, extrapolate=True)
                bp = t[(t > -1) & (t < 1)]
            else:
                bp = [float(params["c"])]
            m = composite_gl(self._raw, bp) / 2.0
            m2 = composite_gl(lambda x: self._raw(x) ** 2, bp) / 2.0
            var = m2 - m * m
            if var <= 1e-12:
                raise ValueError("degenerate basis function (zero variance)")
            self.shift, self.scale = m, np.sqrt(var)
        else:
            raise ValueError(f"unknown basis kind {kind!r}")

    def _raw(self, x):
        x = np.asarray(x, float)
        k = self.kind
        if k == "legendre":
            return _leg.legval(x, self._coef)
        if k == "fourier":
            return np.cos(self.params["k"] * np.pi * x + self.params.get("phase", 0.0))
        if k == "step":
            return (x > self.params["c"]).astype(float)
        if k == "sign":
            return np.where(x > 0, 1.0, -1.0)
        if k == "abs":
            return np.abs(x)
        if k == "spline":
            return self._spline(x)
        if k == "sigmoid":
            return np.tanh((x - self.params["c"]) / self.params["w"])
        raise AssertionError

    def __call__(self, x):
        return (self._raw(x) - self.shift) / self.scale

    def monotonicity(self) -> float:
        """m(phi) = E[(phi(X)-phi(Z)) sign(X-Z)] = 2 E[X phi(X)] for X, Z iid U[-1,1].

        Positive for increasing, negative for decreasing, ~0 for oscillating/symmetric factors.
        The signed interaction index of a pure pair term a*phi_i*phi_j equals a*m(phi_i)*m(phi_j).
        """
        bp = [self.params["c"]] if "c" in self.params else []
        if self.kind == "spline":
            t = np.asarray(self.params["knots"])
            bp = t[(t > -1) & (t < 1)]
        return 2.0 * composite_gl(lambda x: x * self(x), bp) / 2.0

    def max_frequency(self) -> float | None:
        """Nominal frequency (cycles over [-1,1]) for fourier factors; None otherwise."""
        return float(self.params["k"]) / 2.0 if self.kind == "fourier" else None

    def describe(self) -> dict:
        d = {"kind": self.kind}
        for key, v in self.params.items():
            if key == "coefs":
                d["n_coefs"] = len(v)
            elif key == "knots":
                d["n_interior_knots"] = int(np.sum((np.asarray(v) > -1) & (np.asarray(v) < 1)))
            else:
                d[key] = float(v) if isinstance(v, (float, np.floating)) else v
        return d


POOLS = ("linear", "poly", "low", "smooth", "high", "monotone", "step", "sign", "abs", "mixed")


def draw_basis(pool: str, rng: np.random.Generator, opts: dict | None = None) -> Basis1D:
    """Draw one 1-D factor from a named pool (controls frequency content / nonlinearity)."""
    opts = opts or {}
    if pool == "linear":
        return Basis1D("legendre", k=1)
    if pool == "poly":
        return Basis1D("legendre", k=int(rng.integers(1, int(opts.get("poly_max_degree", 3)) + 1)))
    if pool == "low":
        r = rng.integers(3)
        if r == 0:
            return Basis1D("legendre", k=1)
        if r == 1:
            return Basis1D("legendre", k=2)
        return Basis1D("fourier", k=1, phase=float(rng.uniform(0, 2 * np.pi)))
    if pool == "smooth":
        n_int = int(opts.get("spline_knots", 4))
        inner = np.linspace(-1, 1, n_int + 2)[1:-1]
        t = np.concatenate([[-1.0] * 4, inner, [1.0] * 4])
        return Basis1D("spline", knots=t.tolist(), coefs=rng.standard_normal(len(t) - 4).tolist())
    if pool == "high":
        kmin, kmax = opts.get("high_k", (3, 6))
        return Basis1D("fourier", k=int(rng.integers(kmin, kmax + 1)), phase=float(rng.uniform(0, 2 * np.pi)))
    if pool == "monotone":
        if rng.integers(2) == 0:
            return Basis1D("legendre", k=1)
        return Basis1D("sigmoid", c=float(rng.uniform(-0.5, 0.5)), w=float(rng.uniform(0.15, 0.6)))
    if pool == "step":
        return Basis1D("step", c=float(rng.uniform(-0.5, 0.5)))
    if pool == "sign":
        return Basis1D("sign")
    if pool == "abs":
        return Basis1D("abs")
    if pool == "mixed":
        sub = ("low", "smooth", "step", "poly", "abs", "monotone")[int(rng.integers(6))]
        return draw_basis(sub, rng, opts)
    raise ValueError(f"unknown basis pool {pool!r}; choose from {POOLS}")
