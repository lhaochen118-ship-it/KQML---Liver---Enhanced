# Pending experiments (no new runs)
EXP-001 exact reproduction seed42, original CSV hash and safe env, raw preds and all metrics. EXP-002 focal per-example shape [B,1], manual weighted loss/grad check, legacy separate. EXP-003 exact one-qubit Bloch surrogate gate sequence, random inputs/weights, float64 forward/gradients. EXP-004 row policy × weighting × checkpoint factorial paired dev split, predeclare row rationale, reduce factorial if budget. EXP-005 neutral synthetic additive/pair/higher/periodic/nonperiodic tasks, matched param/time baselines, reference interaction recovery. P1–P3 after gate; not run here.

P0-SMOKE-001 executed (engineering, not scientific EXP-001–005). 4 PASS/2 FAIL/1 BLOCKED; initial venv failure preserved. Script, JSON, logs and environment in 04_initialization. EXP-001–005 remain pending; no training.


P0-DATA-001 executed, see 04_initialization/dataset_check_results.json and script/log. EXP-001–005 remain pending. DS-001 candidate available; historical hash and exclusion rationale/dependencies pending.

P1-LOSS-001 complete; P1-CIRCUIT-001 complete scoped; P1-DEV-001 complete (30 fits, 55 metric rows); EXP-001 scoped row audit, EXP-002 scoped objective test, EXP-003 scoped circuit test, EXP-004 surrogate factorial only, EXP-005 pending. Full hybrid and benchmark reproducibility still pending. See P1 report and protocol.

P2 completed P2-SYN-001, P2-CAL-001, P2-REAL-001. P3: run same-latent linear/Fourier/Bloch/MLP controls; matched budgets, raw vs transformed/width, purified EBM/GAMI and decomposition recovery, reference/correlation sensitivity; no test use. Extend tasks with pure pairs, high-d, matched correlated streams and varied SNR; full QNode blocked.

P3 executed CORR-001 (1800), HEAD-001 (200), ALIAS-001 (150), WIDTH-001 (180), ILPD-001 (30), COUNTER-001 post-hoc (300); total 2660 fits, 32 numerical checks. See P3 report/protocol. Pending: higher d and varied noise; dependent reference, FISC/ALE/concurvity comparison; GAMI/EBM, QKAN/KAN and exact historical QNode; learned encoder vs fixed; matched optimization; independent confirmation after P6. P4 only on request.

P4-THEORY-001 executed (algebra, 7-rho Gaussian MC, 20k fixed-design noise draws). P5 A/B/C protocols proposed in 12_experiments/P4/P5_SCREENING_PROTOCOL.md; no candidate fit or confirmation. Inherited pending tasks remain.

P5 screening implemented and executed in P5/ with raw metrics and source. G6 pivot review, not P6. Next: full-text prior art on overlap/partial ID and model discrimination; smooth bounded hidden-interaction variants; H023–025 only after protocol and strong baseline match. No independent confirmation.

P5.2 completed scoped pivot (P52 run.py, run_round2.py, audit.py); G6 stop/review. Do not proceed to P6. If explicitly requested, reassess contribution strategy (negative results benchmark with new gap or unrelated direction), no further tuning without evidence.

P5.3 executed ordinal 1920, universal replay 1920, extended 960, transport 1440 fits, geometry 40 outer and 75 inner. Next only on request: targeted P5.4 ordinal direct prior-art reproduction/novelty audit, realistic label budgets and higher-dimensional semi-synthetic controls, no protected data; stop if no genuine gap.
