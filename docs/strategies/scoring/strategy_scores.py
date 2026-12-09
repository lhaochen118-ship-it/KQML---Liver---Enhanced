"""Research Strategy Comparison Matrix (section 19.3) + weight-sensitivity analysis.

Scores are the agent's subjective judgements (1 = worst, 5 = best) recorded with their
rationale in docs/RESEARCH_STRATEGY_COMPARISON.md. For criterion 19 ("research risk")
a HIGHER score means LOWER risk, so that every column is "higher is better".

Strategy S (synthesis) was designed AFTER A-E were compared, using their weaknesses,
so its scores are optimistic by construction. The primary comparison is therefore A-E;
S is reported separately and flagged.

Run: python docs/strategies/scoring/strategy_scores.py  (numpy only)
"""
import json
from pathlib import Path

import numpy as np

CRITERIA = [
    "Q1 contribution potential", "Scientific breakthrough potential", "Discover new research direction",
    "Develop new architecture/algorithm", "Mathematical/theoretical depth", "Discover learning mechanisms",
    "Discover unexpected phenomena", "Generalizability", "Leverage original work", "Hypothesis verification",
    "Quality of obtainable evidence", "Adaptivity to negative results", "Avoid anchoring bias",
    "Avoid local optimum", "Compute efficiency", "Research-time efficiency", "Parallelizability",
    "Reproducibility", "Research risk (5 = lowest risk)", "Convince reviewers", "Practical applicability",
    "Multi-agent handoff", "Knowledge accumulation/reuse", "Extensibility to future works",
]
#            A  B  C  D  E  S
SCORES = np.array([
    [3, 3, 4, 2, 3, 4],  # 1
    [3, 3, 3, 1, 4, 3],  # 2
    [2, 4, 4, 2, 3, 4],  # 3
    [5, 2, 3, 1, 3, 4],  # 4
    [2, 3, 3, 1, 5, 4],  # 5
    [2, 5, 4, 2, 4, 5],  # 6
    [2, 5, 4, 3, 2, 4],  # 7
    [4, 3, 3, 3, 4, 4],  # 8
    [4, 4, 4, 5, 3, 5],  # 9
    [3, 4, 4, 5, 3, 5],  # 10
    [2, 4, 3, 5, 3, 5],  # 11
    [1, 4, 4, 5, 3, 5],  # 12
    [1, 4, 3, 4, 3, 4],  # 13
    [2, 3, 4, 2, 3, 4],  # 14
    [2, 4, 3, 4, 5, 4],  # 15
    [2, 3, 2, 5, 3, 3],  # 16
    [3, 3, 5, 4, 2, 4],  # 17
    [3, 4, 3, 5, 4, 5],  # 18
    [1, 3, 3, 4, 2, 4],  # 19
    [2, 3, 3, 4, 3, 4],  # 20
    [4, 2, 3, 4, 1, 3],  # 21
    [4, 3, 2, 5, 3, 4],  # 22
    [3, 4, 4, 4, 4, 5],  # 23
    [3, 4, 4, 2, 4, 5],  # 24
], dtype=float)
NAMES = ["A Method-driven", "B Discovery-driven", "C Hybrid-adaptive", "D Evidence-first", "E Theory-first",
         "S Staged synthesis"]

# Named weight profiles (normalised inside).
PROFILES = {
    "uniform": np.ones(24),
    # emphasises scientific value for a Q1 venue: 1,2,4,5,6,11,20 doubled
    "q1_value": np.array([2, 2, 1, 2, 2, 2, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1], float),
    # emphasises feasibility/risk: 11,12,15,16,18,19 tripled
    "risk_averse": np.array([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 1, 1, 3, 3, 1, 3, 3, 1, 1, 1, 1, 1], float),
    # emphasises novelty/ambition: 2,3,4,5,7,24 tripled
    "ambition": np.array([1, 3, 3, 3, 3, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3], float),
}


def weighted(scores, w):
    w = w / w.sum()
    return scores.T @ w


def main():
    out = {"criteria": CRITERIA, "strategies": NAMES, "profiles": {}, "dirichlet": {}, "leave_one_out": {}}
    for subset_name, cols in [("A-E", slice(0, 5)), ("A-E+S", slice(0, 6))]:
        sc = SCORES[:, cols]
        names = NAMES[cols]
        prof = {}
        for p, w in PROFILES.items():
            v = weighted(sc, w)
            prof[p] = {n: round(float(x), 3) for n, x in sorted(zip(names, v), key=lambda t: -t[1])}
        out["profiles"][subset_name] = prof

        rng = np.random.default_rng(0)
        W = rng.dirichlet(np.ones(24), size=20000)
        totals = W @ sc  # (20000, k)
        winners = totals.argmax(1)
        out["dirichlet"][subset_name] = {names[i]: round(float((winners == i).mean()), 4) for i in range(len(names))}

        loo = {}
        for c in range(24):
            w = np.ones(24)
            w[c] = 0
            v = weighted(sc, w)
            loo[CRITERIA[c]] = names[int(v.argmax())]
        out["leave_one_out"][subset_name] = sorted(set(loo.values()))

    path = Path(__file__).with_name("strategy_scores_results.json")
    path.write_text(json.dumps(out, indent=2, ensure_ascii=False))
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
