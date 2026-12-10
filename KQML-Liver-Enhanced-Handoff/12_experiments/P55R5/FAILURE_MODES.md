# Failure modes
1. Gradient strength mislabeled as stochastic OR: correct baseline label, deterministic special case unchanged.
2. Below-fresh criterion fails both benchmarks despite within-stream decline and inactive-unit growth. No claim about genuine plasticity loss or causal role of inactivity.
3. Kernel forecast has no measured speed advantage versus full rollout, ranking loses short 20-step pilot. Timing noisy under concurrent CPU, no FLOP match. No reason to tune standalone on same regimes.
4. Frozen minibatch NTK conditional on known future batch sequence; cannot substitute for expected-gain forecast. No held-out prediction, only empirical probe loss.
5. Stochastic counterexample assumes additive iid noise; classical covariance dynamics, no novelty clearance. 3/12 pairs do not reach primary .01 threshold individually (aggregate criterion passes).
