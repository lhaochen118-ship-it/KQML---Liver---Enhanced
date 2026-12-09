"""Multi-qubit data re-uploading classifier (torch statevector), feature-separable encoding (RQ*-mq, D-020).

m = d qubits, feature x_q (scaled to [-1, 1]) encoded only on qubit q.
Per layer l = 1..L: RX(a_{l,q} x_q + b_{l,q}) on every qubit -> trainable Rot on every qubit -> CZ on every edge of G.
Readout: trainable Rot on every qubit, logit = sum_j w_j <Z_j> + c.
With G = empty the model is additive (sum of 1-D trig polynomials). CZ layers are applied as one diagonal +-1 mask
(all CZ commute). Per CONJ2 Thm N/Cor N1, <Z_j> depends only on features in the graph ball B_G(j, L).
"""
from __future__ import annotations

import math

import numpy as np
import torch
from torch import nn


def rot_mats(p: torch.Tensor) -> torch.Tensor:
    """p: (..., 3) angles (phi, theta, omega) -> (..., 2, 2) complex RZ(omega) RY(theta) RZ(phi)."""
    phi, th, om = p[..., 0], p[..., 1], p[..., 2]
    c, s = torch.cos(th / 2), torch.sin(th / 2)
    e = lambda a: torch.polar(torch.ones_like(a), a)
    m00 = e(-(phi + om) / 2) * c
    m01 = -e((phi - om) / 2) * s
    m10 = e(-(phi - om) / 2) * s
    m11 = e((phi + om) / 2) * c
    return torch.stack([torch.stack([m00, m01], -1), torch.stack([m10, m11], -1)], -2)


class ReuploadPQC(nn.Module):
    def __init__(self, d: int, edges: list[tuple[int, int]], n_layers: int = 2, seed: int = 0):
        super().__init__()
        g = torch.Generator().manual_seed(seed)
        self.d, self.L = d, n_layers
        self.enc_a = nn.Parameter(torch.full((n_layers, d), math.pi / 2))
        self.enc_b = nn.Parameter(torch.zeros(n_layers, d))
        self.rot = nn.Parameter(torch.rand(n_layers, d, 3, generator=g) * 2 * math.pi)
        self.ro = nn.Parameter(torch.rand(d, 3, generator=g) * 2 * math.pi)
        self.w = nn.Parameter(torch.randn(d, generator=g) * 0.1)
        self.c = nn.Parameter(torch.zeros(()))
        idx = torch.arange(2 ** d)
        bits = ((idx[:, None] >> torch.arange(d - 1, -1, -1)[None, :]) & 1)  # qubit 0 = most significant
        sign = torch.ones(2 ** d)
        for a, b in edges:
            sign = sign * (1 - 2 * (bits[:, a] * bits[:, b]))
        self.register_buffer("cz", sign.to(torch.complex64))
        self.register_buffer("zsign", (1 - 2 * bits).float())  # (2^d, d)
        self.has_edges = len(edges) > 0

    def _apply_1q(self, psi, U, q):  # psi (B, 2^d); U (B,2,2) or (2,2)
        B = psi.shape[0]
        psi = psi.view(B, 2 ** q, 2, 2 ** (self.d - q - 1))
        if U.dim() == 2:
            psi = torch.einsum("ij,bajc->baic", U, psi)
        else:
            psi = torch.einsum("bij,bajc->baic", U, psi)
        return psi.reshape(B, -1)

    def expz(self, x: torch.Tensor) -> torch.Tensor:
        B = x.shape[0]
        psi = torch.zeros(B, 2 ** self.d, dtype=torch.complex64)
        psi[:, 0] = 1
        for l in range(self.L):
            ang = x * self.enc_a[l] + self.enc_b[l]  # (B, d)
            c, s = torch.cos(ang / 2).to(torch.complex64), torch.sin(ang / 2).to(torch.complex64)
            RX = torch.stack([torch.stack([c, -1j * s], -1), torch.stack([-1j * s, c], -1)], -2)  # (B, d, 2, 2)
            U = torch.matmul(rot_mats(self.rot[l]).unsqueeze(0), RX)  # fused Rot @ RX(x), (B, d, 2, 2)
            for q in range(self.d):
                psi = self._apply_1q(psi, U[:, q], q)
            if self.has_edges:
                psi = psi * self.cz
        R = rot_mats(self.ro)
        for q in range(self.d):
            psi = self._apply_1q(psi, R[q], q)
        p = psi.real ** 2 + psi.imag ** 2
        return p @ self.zsign  # (B, d)

    def forward(self, x):
        return self.expz(x) @ self.w + self.c


def fit_pqc(Xtr, ytr, Xva, yva, edges, n_layers=2, epochs=300, lr=0.05, seed=0, patience=60):
    torch.manual_seed(seed)
    m = ReuploadPQC(Xtr.shape[1], edges, n_layers, seed)
    opt = torch.optim.Adam(m.parameters(), lr=lr)
    Xt, yt = torch.tensor(Xtr, dtype=torch.float32), torch.tensor(ytr, dtype=torch.float32)
    Xv, yv = torch.tensor(Xva, dtype=torch.float32), torch.tensor(yva, dtype=torch.float32)
    lossf = nn.BCEWithLogitsLoss()
    best, best_state, bad = np.inf, None, 0
    for ep in range(epochs):
        m.train(); opt.zero_grad()
        loss = lossf(m(Xt), yt); loss.backward(); opt.step()
        with torch.no_grad():
            vl = lossf(m(Xv), yv).item()
        if vl < best - 1e-5:
            best, bad = vl, 0
            best_state = {k: v.detach().clone() for k, v in m.state_dict().items()}
        else:
            bad += 1
            if bad >= patience:
                break
    m.load_state_dict(best_state)
    m.eval()
    return m, {"best_val_loss": best, "epochs_run": ep + 1}


def n_params(m: nn.Module) -> int:
    return sum(p.numel() for p in m.parameters())
