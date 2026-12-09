"""KQML-Liver model and controlled variants (heads replaceable for ablation / dequantization)."""
from __future__ import annotations

import math

import pennylane as qml
import torch
import torch.nn as nn
from kan import KAN


def make_pqc_layer(n_qubits: int = 1, n_qaoa_layers: int = 13, n_basic_layers: int = 2, seed: int = 42):
    """Original circuit (cell 22): QAOAEmbedding + BasicEntanglerLayers, <Z_i> on every wire.
    With n_qubits >= 2, QAOAEmbedding adds ZZ couplings and BasicEntanglerLayers a CNOT ring,
    i.e. the multi-qubit configuration described in the paper (Eq. 5, Fig. 4)."""
    dev = qml.device("default.qubit", wires=n_qubits, seed=seed)

    @qml.qnode(dev, interface="torch")
    def qnode(inputs, qaoa_weights, weights):
        qml.QAOAEmbedding(inputs, qaoa_weights, wires=range(n_qubits))
        qml.BasicEntanglerLayers(weights, wires=range(n_qubits))
        return [qml.expval(qml.PauliZ(i)) for i in range(n_qubits)]

    # The notebook hard-coded (L, 2*n-1), which is PennyLane's shape only for n = 1; use the library shape.
    shapes = {"qaoa_weights": qml.QAOAEmbedding.shape(n_qaoa_layers, n_qubits),
              "weights": (n_basic_layers, n_qubits)}
    return qml.qnn.TorchLayer(qnode, shapes)


class PQCSim(nn.Module):
    """Exact batched statevector simulation (pure torch, complex128) of the same circuit as
    make_pqc_layer: QAOAEmbedding(features, local_field='Y') + BasicEntanglerLayers(RX, CNOT ring),
    returning <Z_i>. Gate order and weight layout reproduce PennyLane 0.42's decomposition
    (verified against TorchLayer for values and gradients in E010/check_pqc_sim.py).
    Parameters are named and initialised (U[0, 2pi], same order) exactly like TorchLayer."""

    def __init__(self, n_qubits: int = 1, n_qaoa_layers: int = 13, n_basic_layers: int = 2):
        super().__init__()
        n = self.n = n_qubits
        self.qaoa_weights = nn.Parameter(torch.nn.init.uniform_(
            torch.empty(qml.QAOAEmbedding.shape(n_qaoa_layers, n)), b=2 * math.pi))
        self.weights = nn.Parameter(torch.nn.init.uniform_(torch.empty(n_basic_layers, n), b=2 * math.pi))
        self.zz_pairs = [] if n == 1 else [(1, 0)] if n == 2 else [((i + 1) % n, i) for i in range(n)]
        self.cnot_ring = [] if n == 1 else [(0, 1)] if n == 2 else [(i, (i + 1) % n) for i in range(n)]
        idx = torch.arange(2 ** n)
        bits = torch.stack([(idx >> (n - 1 - w)) & 1 for w in range(n)])  # (n, 2^n); wire 0 = MSB
        self.register_buffer("zsign", (1 - 2 * bits).to(torch.float64))  # Z_i eigenvalue per basis state
        self._perm = {}
        for c, t in self.cnot_ring:
            self._perm[(c, t)] = idx ^ (bits[c] << (n - 1 - t))

    def _rot(self, psi, w, theta, kind):  # psi: (B, 2^n); theta: (B,) or scalar
        n, B = self.n, psi.shape[0]
        c = torch.cos(theta / 2).to(torch.complex128)
        s = torch.sin(theta / 2).to(torch.complex128)
        if kind == "X":
            U = torch.stack([torch.stack([c, -1j * s], -1), torch.stack([-1j * s, c], -1)], -2)
        else:
            U = torch.stack([torch.stack([c, -s], -1), torch.stack([s, c], -1)], -2)
        psi = psi.reshape(B, 2 ** w, 2, 2 ** (n - 1 - w))
        if U.dim() == 3:  # per-sample gate
            psi = torch.einsum("bij,bajc->baic", U, psi)
        else:
            psi = torch.einsum("ij,bajc->baic", U, psi)
        return psi.reshape(B, 2 ** n)

    def _zz(self, psi, a, b, theta):  # exp(-i theta/2 Z_a Z_b), diagonal
        par = self.zsign[a] * self.zsign[b]  # +1 if bits equal
        return psi * torch.exp(-0.5j * theta.to(torch.complex128) * par)

    def forward(self, x):  # x: (B, n) float
        B, n = x.shape[0], self.n
        x = x.to(torch.float64)
        qw, bw = self.qaoa_weights.to(torch.float64), self.weights.to(torch.float64)
        psi = torch.zeros(B, 2 ** n, dtype=torch.complex128, device=x.device)
        psi[:, 0] = 1
        nzz = len(self.zz_pairs)
        for layer in range(qw.shape[0]):
            for w in range(n):
                psi = self._rot(psi, w, x[:, w], "X")
            for j, (a, b) in enumerate(self.zz_pairs):
                psi = self._zz(psi, a, b, qw[layer, j])
            for w in range(n):
                psi = self._rot(psi, w, qw[layer, nzz + w], "Y")
        for w in range(n):
            psi = self._rot(psi, w, x[:, w], "X")
        for layer in range(bw.shape[0]):
            for w in range(n):
                psi = self._rot(psi, w, bw[layer, w], "X")
            for c, t in self.cnot_ring:
                psi = psi[:, self._perm[(c, t)]]
        prob = psi.real ** 2 + psi.imag ** 2
        return (prob @ self.zsign.T).to(torch.float32)


class FourierLink(nn.Module):
    """Classical, exact dequantization of a 1-wire data re-uploading circuit with r encoding gates:
    g(z) = c0 + sum_{k=1..r} a_k cos(kz) + b_k sin(kz), applied per latent dimension."""

    def __init__(self, dim: int, degree: int = 14, init_scale: float = 0.1):
        super().__init__()
        self.register_buffer("k", torch.arange(1, degree + 1, dtype=torch.float32))
        self.c0 = nn.Parameter(torch.zeros(dim))
        self.a = nn.Parameter(init_scale * torch.randn(dim, degree) / torch.sqrt(self.k))
        self.b = nn.Parameter(init_scale * torch.randn(dim, degree) / torch.sqrt(self.k))

    def forward(self, z):  # z: (B, dim)
        kz = z.unsqueeze(-1) * self.k  # (B, dim, r)
        return self.c0 + (self.a * torch.cos(kz)).sum(-1) + (self.b * torch.sin(kz)).sum(-1)


class Identity(nn.Module):
    def forward(self, z):
        return z


class HybridModel(nn.Module):
    """backbone ('kan' | 'mlp') -> head ('pqc' | 'fourier' | 'identity') -> Linear -> sigmoid."""

    def __init__(self, input_dim: int, latent_dim: int = 1, backbone: str = "kan", head: str = "pqc",
                 kan_hidden=(16, 8), kan_grid: int = 7, kan_k: int = 3, seed: int = 42,
                 n_qaoa_layers: int = 13, n_basic_layers: int = 2, fourier_degree: int = 14,
                 mlp_hidden=(16, 8), kan_fast: bool = False,
                 pqc_backend: str = "pennylane"):
        super().__init__()
        if backbone == "kan":
            self.backbone = KAN(width=[input_dim, *kan_hidden, latent_dim], grid=kan_grid, k=kan_k, seed=seed,
                                auto_save=False, symbolic_enabled=not kan_fast, save_act=not kan_fast)
            # kan_fast skips pykan's (masked, zero-valued) symbolic branch and activation caching:
            # ~20x faster, outputs equal up to float rounding (~1e-9); see E010 fast-mode check.
        else:
            torch.manual_seed(seed)
            layers, d = [], input_dim
            for h in mlp_hidden:
                layers += [nn.Linear(d, h), nn.SiLU()]
                d = h
            layers.append(nn.Linear(d, latent_dim))
            self.backbone = nn.Sequential(*layers)
        if head == "pqc":
            if pqc_backend == "pennylane":
                self.head = make_pqc_layer(latent_dim, n_qaoa_layers, n_basic_layers, seed)
            else:  # "torch": identical circuit, exact statevector in pure torch (~10x faster)
                self.head = PQCSim(latent_dim, n_qaoa_layers, n_basic_layers)
        elif head == "fourier":
            self.head = FourierLink(latent_dim, fourier_degree)
        else:
            self.head = Identity()
        self.fc_out = nn.Linear(latent_dim, 1)
        nn.init.xavier_uniform_(self.fc_out.weight)
        nn.init.zeros_(self.fc_out.bias)

    def forward(self, x):
        z = self.head(self.backbone(x))
        return torch.sigmoid(self.fc_out(z))


def count_params(model: nn.Module) -> int:
    return sum(p.numel() for p in model.parameters() if p.requires_grad)

