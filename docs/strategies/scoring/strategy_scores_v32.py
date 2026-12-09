"""V3.2 addendum (Master Prompt §19): re-compare strategies when the Agent itself orchestrates parallel CPU
(local 4 cores + Kaggle CPU sessions, 4 cores each; 5 sessions/account verified on 1 account on 2026-12-09).

Adds 5 criteria required by V3.2 §19 to the original 24 (scores unchanged, imported from strategy_scores.py):
  V1 wall-clock time to a gate-quality result      V2 critical-path length (5 = short)
  V3 parallelisable fraction of the work           V4 failure-handling cost under orchestration (5 = low)
  V5 expected number of *informative* experiments completed per wall-clock hour
and a 7th strategy S' = S + parallel portfolio execution (see docs/RESEARCH_STRATEGY_COMPARISON.md §V3.2).
Scores are subjective judgements with rationale in the comparison doc. S and S' were designed after A-E were
compared, so their scores are optimistic by construction; the primary comparison is A-E.
Run: python docs/strategies/scoring/strategy_scores_v32.py
"""
import json
from pathlib import Path

import numpy as np

import strategy_scores as base  # same directory

NEW = ["V1 Wall-clock (parallel CPU)", "V2 Critical path (5 = short)", "V3 Parallelisable fraction",
       "V4 Failure-handling cost (5 = low)", "V5 Informative experiments per hour"]
#                 A  B  C  D  E  S  S'
NEW_SCORES = np.array([
    [4, 3, 4, 5, 2, 3, 4],   # V1
    [3, 2, 3, 5, 2, 3, 4],   # V2
    [5, 4, 5, 5, 1, 4, 5],   # V3
    [2, 4, 3, 4, 5, 4, 4],   # V4
    [2, 4, 3, 3, 2, 4, 5],   # V5
], dtype=float)
# S' inherits S's 24 original scores except 14 (local optimum: +1, portfolio) and 17 (parallelisation: +1)
S_PRIME = base.SCORES[:, 5].copy()
S_PRIME[13] += 1
S_PRIME[16] += 1
SCORES = np.vstack([np.column_stack([base.SCORES, S_PRIME]), NEW_SCORES])
NAMES = base.NAMES + ["S' Staged synthesis + parallel portfolio"]
CRITERIA = base.CRITERIA + NEW


def main():
    rng = np.random.default_rng(0)
    out = {"criteria": CRITERIA, "strategies": NAMES, "uniform": {}, "v32_emphasis": {}, "dirichlet": {}}
    k = len(CRITERIA)
    v32 = np.ones(k)
    v32[-5:] = 3.0  # V3.2 asks to weigh orchestration criteria explicitly
    for name, cols in [("A-E", list(range(5))), ("A-E+S+S'", list(range(7)))]:
        sc = SCORES[:, cols]
        names = [NAMES[i] for i in cols]
        for label, w in [("uniform", np.ones(k)), ("v32_emphasis", v32)]:
            v = sc.T @ (w / w.sum())
            out[label][name] = {n: round(float(x), 3) for n, x in sorted(zip(names, v), key=lambda t: -t[1])}
        W = rng.dirichlet(np.ones(k), size=20000)
        win = (W @ sc).argmax(1)
        out["dirichlet"][name] = {names[i]: round(float((win == i).mean()), 4) for i in range(len(names))}
    p = Path(__file__).with_name("strategy_scores_v32_results.json")
    p.write_text(json.dumps(out, indent=2, ensure_ascii=False))
    print(json.dumps({k: v for k, v in out.items() if k != "criteria"}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
