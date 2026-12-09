"""E044 — link/head arms on a FIXED KQML KAN backbone (X-3; H-P01, H-P02, H-P03).

Model: x -> KAN([d, 16, 8, 1], grid 7, k 3; same as src.kqml HybridModel, kan_fast) -> z (1-D latent)
       -> link g(z) -> fc_out (Linear 1->1) -> sigmoid.
Arms (link g):
  pqc             : 1-qubit QAOAEmbedding(13 layers, local_field Y) + BasicEntanglerLayers(2x1, RX) <Z>
                    (src.kqml.models.PQCSim, exact torch statevector == PennyLane TorchLayer, F-005)
  fourier_full    : c0 + sum_{k<=14} a_k cos kz + b_k sin kz (29 coefficients), uniform L2 (tuned)
  fourier_parity  : cos(phi) E(z) + sin(phi) O(z), E = sum_{k=0..14} alpha_k cos kz (even),
                    O = sum_{k=1..14} beta_k sin kz (odd), phi trainable (30 params; F-009 parent family), L2 on
                    (alpha_{>=1}, beta) (tuned)
  fourier_map     : as fourier_full, penalty sum_j (w c_j)^2 / Sigma_j with Sigma_j = E_theta[c_j(theta)^2] of the
                    PQC link at its KQML init (Monte-Carlo, spectrum_prior.py), normalised to mean 1 (tuned scale)
  fourier_mapshuf : (optional control of H-P03) as fourier_map with Sigma permuted across j (fixed seed)
  kan_only        : identity link (C02-style), no link hyperparameter

Penalties act on the EFFECTIVE logit-scale coefficients w*c (w = fc_out weight); otherwise the L2 on c could be
undone by growing w. The constant term c0 (alpha_0) is not penalised (it duplicates the fc_out bias).
KAN init, fc_out init and the head init are seeded separately so every arm shares the same KAN/fc_out init.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn

HERE = Path(__file__).resolve().parent
DEGREE = 14
N_GRID = 32  # DFT points; exact for degree <= 15
ARMS = ("pqc", "fourier_full", "fourier_parity", "fourier_map", "fourier_mapshuf", "kan_only")
FOURIER_ARMS = ("fourier_full", "fourier_parity", "fourier_map", "fourier_mapshuf")


# --------------------------------------------------------------------------- spectrum prior (H-P03)
def pqc_link_coeffs_mc(n_draws: int = 10_000, seed: int = 2026, n_qaoa_layers: int = 13, n_basic: int = 2):
    """Monte-Carlo Fourier coefficients of the KQML 1-qubit link at its init distribution.

    theta ~ init of PQCSim/TorchLayer: qaoa_weights (13 RY angles) ~ U[0, 2pi], weights (2 RX angles) ~ U[0, 2pi].
    Gate order (PennyLane 0.42 decomposition, theory/PROOF_F009_parity.md §0):
      RX(z) RY(w1) RX(z) ... RY(w13) RX(z) RX(phi1) RX(phi2), measure <Z>.
    Returns C (n_draws, 29) = [c0, a_1..a_14, b_1..b_14] of g(z) = c0 + sum a_k cos kz + b_k sin kz."""
    rng = np.random.default_rng(seed)
    w = rng.uniform(0, 2 * np.pi, size=(n_draws, n_qaoa_layers))
    phi = rng.uniform(0, 2 * np.pi, size=(n_draws, n_basic)).sum(1)
    z = 2 * np.pi * np.arange(N_GRID) / N_GRID
    psi = np.zeros((n_draws, N_GRID, 2), dtype=np.complex128)
    psi[..., 0] = 1.0

    def rx(psi, t):  # t broadcastable to (draws, grid)
        c, s = np.cos(t / 2), np.sin(t / 2)
        a, b = psi[..., 0], psi[..., 1]
        return np.stack([c * a - 1j * s * b, -1j * s * a + c * b], -1)

    def ry(psi, t):
        c, s = np.cos(t / 2), np.sin(t / 2)
        a, b = psi[..., 0], psi[..., 1]
        return np.stack([c * a - s * b, s * a + c * b], -1)

    zz = np.broadcast_to(z[None, :], (n_draws, N_GRID))
    for layer in range(n_qaoa_layers):
        psi = rx(psi, zz)
        psi = ry(psi, w[:, layer:layer + 1])
    psi = rx(psi, zz)
    psi = rx(psi, phi[:, None])
    g = np.abs(psi[..., 0]) ** 2 - np.abs(psi[..., 1]) ** 2  # (draws, grid)
    return dft_coeffs(g), dict(w=w, phi=phi)


def dft_coeffs(g: np.ndarray) -> np.ndarray:
    """g sampled at z_j = 2 pi j / N_GRID (last axis) -> [c0, a_1..a_D, b_1..b_D]."""
    z = 2 * np.pi * np.arange(N_GRID) / N_GRID
    k = np.arange(1, DEGREE + 1)
    c0 = g.mean(-1, keepdims=True)
    a = 2.0 / N_GRID * g @ np.cos(np.outer(z, k))
    b = 2.0 / N_GRID * g @ np.sin(np.outer(z, k))
    return np.concatenate([c0, a, b], -1)


def load_prior(path: Path = HERE / "spectrum_prior.json") -> dict:
    return json.loads(path.read_text())


def prior_weights(arm: str, prior: dict) -> np.ndarray:
    """Normalised Sigma for the 28 non-constant coefficients [a_1..a_14, b_1..b_14] (mean 1)."""
    s = np.asarray(prior["second_moment"][1:], dtype=float)
    s = np.maximum(s, prior.get("floor", 1e-12))
    s = s / s.mean()
    if arm == "fourier_mapshuf":
        s = s[np.random.default_rng(prior.get("shuffle_seed", 7)).permutation(len(s))]
    return s


# --------------------------------------------------------------------------- links
class FourierFull(nn.Module):
    def __init__(self, gen: torch.Generator, init_scale: float = 0.1, sigma: np.ndarray | None = None):
        super().__init__()
        k = torch.arange(1, DEGREE + 1, dtype=torch.float32)
        self.register_buffer("k", k)
        ra = torch.randn(DEGREE, generator=gen)
        rb = torch.randn(DEGREE, generator=gen)
        if sigma is None:  # same init as src.kqml.models.FourierLink (C01)
            sa = sb = 1.0 / torch.sqrt(k)
        else:  # MAP arms: init shaped by the prior (same normal draws)
            sg = torch.tensor(sigma, dtype=torch.float32)
            sa, sb = torch.sqrt(sg[:DEGREE]), torch.sqrt(sg[DEGREE:])
        self.c0 = nn.Parameter(torch.zeros(1))
        self.a = nn.Parameter(init_scale * ra * sa)
        self.b = nn.Parameter(init_scale * rb * sb)
        if sigma is not None:
            self.register_buffer("inv_sigma", 1.0 / torch.tensor(sigma, dtype=torch.float32))
        else:
            self.inv_sigma = None

    def forward(self, z):  # z: (B, 1)
        kz = z * self.k  # (B, D)
        return self.c0 + (torch.cos(kz) * self.a).sum(-1, keepdim=True) + (torch.sin(kz) * self.b).sum(-1, keepdim=True)

    def coeffs(self):  # non-constant coefficients [a, b] (28)
        return torch.cat([self.a, self.b])

    def penalty(self, w):
        c = w * self.coeffs()
        if self.inv_sigma is None:
            return (c ** 2).sum()
        return (c ** 2 * self.inv_sigma).sum()


class FourierParity(nn.Module):
    """g = cos(phi) E(z) + sin(phi) O(z); E even cosine series (alpha_0..14), O odd sine series (beta_1..14)."""

    def __init__(self, gen: torch.Generator, init_scale: float = 0.1):
        super().__init__()
        k = torch.arange(1, DEGREE + 1, dtype=torch.float32)
        self.register_buffer("k", k)
        ra = torch.randn(DEGREE, generator=gen)
        rb = torch.randn(DEGREE, generator=gen)
        self.alpha0 = nn.Parameter(torch.zeros(1))
        self.alpha = nn.Parameter(init_scale * ra / torch.sqrt(k))
        self.beta = nn.Parameter(init_scale * rb / torch.sqrt(k))
        self.phi = nn.Parameter(2 * math.pi * torch.rand(1, generator=gen))  # PQC: phi1 + phi2, U[0,2pi] each

    def forward(self, z):
        kz = z * self.k
        E = self.alpha0 + (torch.cos(kz) * self.alpha).sum(-1, keepdim=True)
        O = (torch.sin(kz) * self.beta).sum(-1, keepdim=True)
        return torch.cos(self.phi) * E + torch.sin(self.phi) * O

    def penalty(self, w):
        return ((w * self.alpha) ** 2).sum() + ((w * self.beta) ** 2).sum()


class PQCBloch(nn.Module):
    """Exact 1-qubit simulation of the SAME circuit as src.kqml.models.PQCSim(1, 13, 2) / PennyLane TorchLayer, on the
    real Bloch vector (float64): RX(t) rotates (y, z) by t, RY(t) rotates (z, x) by t; output <Z>.
    Same parameter names/shapes/init (qaoa_weights (13, 1), weights (2, 1), U[0, 2pi]). Equality with PQCSim (values
    and gradients) is checked by check_pqc_bloch() (smoke: max |diff| ~1e-7 float32 output). ~5x faster than PQCSim."""

    def __init__(self, gen: torch.Generator, n_qaoa_layers: int = 13, n_basic_layers: int = 2):
        super().__init__()
        self.qaoa_weights = nn.Parameter(2 * math.pi * torch.rand(n_qaoa_layers, 1, generator=gen))
        self.weights = nn.Parameter(2 * math.pi * torch.rand(n_basic_layers, 1, generator=gen))

    def forward(self, z):  # z: (B, 1)
        z = z.to(torch.float64).reshape(-1)
        cz, sz = torch.cos(z), torch.sin(z)
        x = torch.zeros_like(z)
        y = torch.zeros_like(z)
        zc = torch.ones_like(z)
        qw = self.qaoa_weights.to(torch.float64).reshape(-1)
        for layer in range(qw.shape[0]):
            y, zc = y * cz - zc * sz, y * sz + zc * cz  # RX(z)
            c, s = torch.cos(qw[layer]), torch.sin(qw[layer])
            zc, x = zc * c - x * s, x * c + zc * s  # RY(w)
        y, zc = y * cz - zc * sz, y * sz + zc * cz  # final RX(z)
        phi = self.weights.to(torch.float64).sum()  # BasicEntanglerLayers on 1 wire: RX(phi1) RX(phi2), no CNOT
        zc = y * torch.sin(phi) + zc * torch.cos(phi)
        return zc.to(torch.float32).unsqueeze(1)


def check_pqc_bloch(n_draws: int = 5, seed: int = 0) -> dict:
    """max |value| and |gradient| differences between PQCBloch and src.kqml.models.PQCSim on random params/inputs."""
    from src.kqml.models import PQCSim
    g = torch.Generator().manual_seed(seed)
    dv = dg = 0.0
    for _ in range(n_draws):
        b = PQCBloch(g)
        s = PQCSim(1, 13, 2)
        with torch.no_grad():
            s.qaoa_weights.copy_(b.qaoa_weights)
            s.weights.copy_(b.weights)
        z1 = (4 * torch.randn(64, 1, generator=g)).requires_grad_(True)
        z2 = z1.detach().clone().requires_grad_(True)
        o1, o2 = b(z1), s(z2)
        dv = max(dv, float((o1 - o2).detach().abs().max()))
        w = torch.randn(64, 1, generator=g)
        (o1 * w).sum().backward()
        (o2 * w).sum().backward()
        dg = max(dg, float((z1.grad - z2.grad).abs().max()), float((b.qaoa_weights.grad - s.qaoa_weights.grad).abs().max()),
                 float((b.weights.grad - s.weights.grad).abs().max()))
    return {"max_abs_value_diff": dv, "max_abs_grad_diff": dg}


class PQCLink(nn.Module):
    def __init__(self, gen: torch.Generator):
        super().__init__()
        self.sim = PQCBloch(gen)

    def forward(self, z):
        return self.sim(z)


class E044Model(nn.Module):
    def __init__(self, input_dim: int, arm: str, seed: int, prior: dict | None = None):
        super().__init__()
        from kan import KAN
        self.arm = arm
        # identical to src.kqml.models.HybridModel(backbone='kan', kan_fast=True)
        self.backbone = KAN(width=[input_dim, 16, 8, 1], grid=7, k=3, seed=seed, auto_save=False,
                            symbolic_enabled=False, save_act=False)
        gen = torch.Generator().manual_seed(10_000 + seed)  # head init (independent of the KAN/fc_out init)
        if arm == "pqc":
            self.head = PQCLink(gen)
        elif arm == "fourier_full":
            self.head = FourierFull(gen)
        elif arm in ("fourier_map", "fourier_mapshuf"):
            self.head = FourierFull(gen, sigma=prior_weights(arm, prior))
        elif arm == "fourier_parity":
            self.head = FourierParity(gen)
        elif arm == "kan_only":
            self.head = nn.Identity()
        else:
            raise ValueError(arm)
        self.fc_out = nn.Linear(1, 1)
        g2 = torch.Generator().manual_seed(20_000 + seed)
        bound = math.sqrt(6.0 / 2.0)  # xavier_uniform for a 1x1 weight (as HybridModel)
        with torch.no_grad():
            self.fc_out.weight.copy_((torch.rand(1, 1, generator=g2) * 2 - 1) * bound)
            self.fc_out.bias.zero_()

    def latent(self, x):
        return self.backbone(x)

    def forward(self, x):
        return torch.sigmoid(self.fc_out(self.head(self.backbone(x))))

    def penalty(self):
        if self.arm in FOURIER_ARMS:
            return self.head.penalty(self.fc_out.weight.reshape(()))
        return None

    def head_parameters(self):
        return list(self.head.parameters())

    def other_parameters(self):
        hp = {id(p) for p in self.head.parameters()}
        return [p for p in self.parameters() if id(p) not in hp]

    @torch.no_grad()
    def effective_link_coeffs(self) -> list | None:
        """Fourier coefficients [c0, a_1..14, b_1..14] of the logit-scale link w*g(z) (None for kan_only)."""
        if self.arm == "kan_only":
            return None
        z = torch.tensor(2 * np.pi * np.arange(N_GRID) / N_GRID, dtype=torch.float32).unsqueeze(1)
        g = (self.fc_out.weight.reshape(()) * self.head(z).reshape(-1)).double().numpy()
        return [float(v) for v in dft_coeffs(g)]
