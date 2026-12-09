"""Named task families (P4.5). Neutral by design: several families favour additive / classical models.

Every family = a partial spec (overrides of generator.DEFAULT_SPEC) + rationale. A task instance is fully
determined by (family, seed, overrides): `make_task("chain", seed=3, n=200)`.
Column order is randomly permuted per seed (spec.permute=True) so that an index-ordered circuit topology
(e.g. a linear entangler over qubits 0-1-2-...) never matches the true graph by accident.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .generator import Task, _deep_update, generate


@dataclass(frozen=True)
class Family:
    name: str
    rationale: str             # one line: what it can discriminate
    favours: str               # which model class is expected to do well (prior expectation, not a result)
    hypotheses: tuple          # hypothesis IDs it informs
    params: dict = field(default_factory=dict)
    has_interactions: bool = True


_F = [
    Family("additive_linear",
           "Linear logit, no interactions: any interaction capacity is pure variance; LR is Bayes-optimal.",
           "logistic regression / additive models", ("H-S05 (control)", "H-S02"),
           {"n_active": 6, "n_irrelevant": 2, "main": "all", "basis": {"main": "linear"},
            "shares": {"main": 1.0}}, has_interactions=False),
    Family("additive_smooth",
           "Smooth nonlinear main effects only: GAM/EBM-main should win; measures spurious interactions "
           "(false-positive edges) of interaction-capable models.",
           "additive EBM / GAM / KAN-additive", ("H-S05 (control)", "H-S04 (false positives)"),
           {"n_active": 8, "n_irrelevant": 2, "main": "all", "basis": {"main": "smooth"},
            "shares": {"main": 1.0}}, has_interactions=False),
    Family("pairwise_sparse_low",
           "3 disjoint low-frequency pairs + main effects: baseline interaction task (GA2M-friendly).",
           "EBM-pairwise / GA2M; any model with pairwise capacity", ("H-S05", "H-S04"),
           {"n_active": 6, "n_irrelevant": 4, "main": "all", "pairs": {"kind": "disjoint", "n_edges": 3},
            "shares": {"main": 0.4, "pair": 0.6}, "basis": {"main": "smooth", "pair": "low"}}),
    Family("pairwise_sparse_high",
           "Same graph, high-frequency pair factors (cos k*pi*x, k=3..6): tests spectral bias of "
           "PQC re-uploading vs Fourier/RFF surrogates with matched frequencies.",
           "models with matched high-frequency capacity (Fourier features, trees); hard for low-freq-biased",
           ("H-S03", "H-S05"),
           {"n_active": 6, "n_irrelevant": 4, "main": "all", "pairs": {"kind": "disjoint", "n_edges": 3},
            "shares": {"main": 0.4, "pair": 0.6}, "basis": {"main": "smooth", "pair": "high"}}),
    Family("chain",
           "Chain graph x1-x2-...-x8 (7 edges): chain/linear-entangler topology matched vs mismatched.",
           "topology-matched (nearest-neighbour) interaction models", ("H-S05", "H-S04"),
           {"n_active": 8, "n_irrelevant": 2, "main": "all", "pairs": {"kind": "chain"},
            "shares": {"main": 0.4, "pair": 0.6}, "basis": {"main": "smooth", "pair": "monotone"}}),
    Family("star",
           "Star graph (hub + 6 leaves): star topology matched vs chain mismatched; hub = effect modifier.",
           "topology-matched (hub) interaction models", ("H-S05", "H-S04"),
           {"n_active": 7, "n_irrelevant": 3, "main": "all", "pairs": {"kind": "star"},
            "shares": {"main": 0.4, "pair": 0.6}, "basis": {"main": "smooth", "pair": "monotone"}}),
    Family("xor_pairwise",
           "Two disjoint XOR pairs (sign*sign), no main effects: additive models are at chance; pairwise "
           "capacity is necessary and sufficient.",
           "any model with pairwise capacity (EBM-pairwise, trees, MLP)", ("H-S04", "H-S05"),
           {"n_active": 4, "n_irrelevant": 4, "main": "none", "pairs": {"kind": "disjoint", "n_edges": 2},
            "shares": {"pair": 1.0}, "basis": {"pair": "sign"}, "signal_scale": 3.0}),
    Family("parity3",
           "Pure 3-way parity sign(x_a)sign(x_b)sign(x_c): main effects AND pairwise terms are exactly "
           "uninformative; only order-3 capacity (light-cone >= 3) helps.",
           "trees/MLP or circuits whose light-cone spans 3 features; NOT pairwise-only models",
           ("H-S04", "Conj-2"),
           {"n_active": 3, "n_irrelevant": 5, "main": "none", "triples": {"kind": "disjoint", "n_triples": 1},
            "shares": {"triple": 1.0}, "basis": {"triple": "sign"}, "signal_scale": 3.0}),
    Family("dense_weak",
           "All 28 pairs among 8 features, each ~1% of variance, mains 70%: all-to-all vs sparse "
           "entanglers; additive models nearly competitive; recovery is hard.",
           "additive models on AUROC; dense low-rank interaction models on recovery", ("H-S05", "H-S04"),
           {"n_active": 8, "n_irrelevant": 4, "main": "all", "pairs": {"kind": "dense"},
            "shares": {"main": 0.7, "pair": 0.3}, "basis": {"main": "smooth", "pair": "low"}}),
    Family("correlated_pairwise",
           "pairwise_sparse_low with latent corr 0.7 inside each interacting pair: interaction partly "
           "indistinguishable from main effects on-manifold (identifiability; interventional vs conditional).",
           "unclear by design (identifiability stress test)", ("H-S05 (robustness)", "H-S06"),
           {"n_active": 6, "n_irrelevant": 4, "main": "all", "pairs": {"kind": "disjoint", "n_edges": 3},
            "shares": {"main": 0.4, "pair": 0.6}, "basis": {"main": "smooth", "pair": "low"},
            "correlation": {"kind": "interacting", "rho": 0.7}, "prevalence": 0.5}),
    Family("irrelevant_heavy",
           "6 relevant (3 pairs) among 40 features incl. 4 redundant copies (rho 0.9): needs feature "
           "selection / compression before a few-qubit circuit; tests whether latent compression keeps "
           "interactions.",
           "sparse models (L1, trees, EBM); hard for fixed-width circuits without selection",
           ("H-S05", "RQ-02/03"),
           {"n_active": 6, "n_irrelevant": 30, "n_redundant": 4, "main": "all",
            "pairs": {"kind": "disjoint", "n_edges": 3}, "shares": {"main": 0.4, "pair": 0.6},
            "basis": {"main": "smooth", "pair": "low"}}),
    Family("small_n_pairwise",
           "n=100, 4 features in 2 strong pairs + 2 irrelevant: sample-efficiency regime (curves over "
           "n in {50..800} via the n override; samples are prefix-nested).",
           "low-variance models; inductive bias matters most here", ("H-S05", "H-S01", "H-S03"),
           {"n": 100, "n_active": 4, "n_irrelevant": 2, "main": "all", "pairs": {"kind": "disjoint", "n_edges": 2},
            "shares": {"main": 0.3, "pair": 0.7}, "basis": {"main": "smooth", "pair": "monotone"}}),
    Family("mixed_messy",
           "Mains + 3 pairs + 1 three-way (hierarchical), imbalance 30%, 5% label flips, 10% MAR "
           "missingness, mild equicorrelation: realistic robustness task.",
           "robust tabular learners (GBDT/EBM); no clear prior winner", ("H-S04", "H-S06", "H-S08"),
           {"n_active": 7, "n_irrelevant": 3, "main": "all",
            "pairs": {"kind": "explicit", "edges": [[0, 1], [2, 3], [4, 5]]},
            "triples": {"kind": "explicit", "triples": [[0, 1, 6]]},
            "shares": {"main": 0.5, "pair": 0.35, "triple": 0.15},
            "basis": {"main": "mixed", "pair": "mixed", "triple": "low"},
            "correlation": {"kind": "equi", "rho": 0.2}, "prevalence": 0.3,
            "noise": {"label_flip": 0.05}, "missing": {"kind": "mar", "rate": 0.1, "features": "all"}}),
]

FAMILIES: dict[str, Family] = {f.name: f for f in _F}


def family_spec(name: str, **overrides) -> dict:
    fam = FAMILIES[name]
    return _deep_update(_deep_update(fam.params, {"family": name}), overrides)


def make_task(name: str, seed: int = 0, data_seed: int | None = None, **overrides) -> Task:
    """Build task `name` with `seed`; keyword overrides are deep-merged into the family spec
    (e.g. n=200, noise={'label_flip': 0.1}, task='regression')."""
    if name not in FAMILIES:
        raise KeyError(f"unknown family {name!r}; available: {sorted(FAMILIES)}")
    return generate(family_spec(name, **overrides), seed=seed, data_seed=data_seed)


def list_families() -> list[dict]:
    return [{"name": f.name, "rationale": f.rationale, "favours": f.favours,
             "hypotheses": list(f.hypotheses), "has_interactions": f.has_interactions} for f in _F]
