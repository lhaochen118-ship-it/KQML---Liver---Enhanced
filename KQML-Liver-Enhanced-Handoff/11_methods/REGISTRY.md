# Methods
M-001 original KAN+single-qubit QAOA, implemented in notebook, historical results only. M-002 corrected baseline design only. M-003 exact Bloch surrogate mathematical design only. M-004 reference-constrained interaction model idea only. None newly implemented/tested; no best validated model.

P0: M-001 partial executable component smoke only; full model blocked. M-002–004 unchanged; no new method or ranking.

P1 frozen exploratory controls: MLP 15-16-8-1 with both loss variants, last/best checkpoint; raw logistic C1, RF200 leaf5; majority positive. Independent complex/Bloch gate functions in run_p1.py. Legacy and corrected KAN/PQC not implemented/executed. No final candidate chosen.

P2 implemented fixed development controls M-005 ridge linear, M-006 additive spline ridge, M-007 pair spline ridge, M-008 additive Fourier ridge, M-009 ExtraTrees32, M-010 weighted/unweighted logistic and analytic offset, M-011 WDBC logistic/RF/HistGB. No new proposed method, unequal capacity, no optimization comparison.

P3 controls: M-012 centered spline pair ridge (same span altered penalty), M-013 polynomial ridge/OLS and oracle pair feature, M-014 fixed scalar linear/Fourier7/Fourier14/MLP5/merged Bloch, M-015 fixed linear projection quadratic ridge, M-016 ILPD preprocessing logistic. All development. No proposed final method.

P4 M017 RCSC, M018 SIA, M019 multi-environment, M020 dual reporting, M021 IWMB — proposed, not screened; see P4_METHOD_PORTFOLIO.md. A=M017/B=M018/C=M021 selected for P5 only. Exact F and rank-one identity sanity checked, not novel implementation validation.

P5 implemented M017 (certified low-rank enclosure), M018 (greedy minimax), M021 (mixed basis weighted ridge) and strong classical controls; A2 joint pivot/centered bootstrap, B2 block-log/target-D/minimax exchange, C2 residual eigen-direction variant. All three original proposed methods rejected as standalone contributions after two rounds. M019/M020 deferred, no new frozen method. Keep all implementations as exploratory diagnostic baselines; new H023–025 not yet proposed methods.

P5.2 M022 signed contrast Lipschitz LP/McShane, M023 affine bias-aware box/folded and cutting plane support LP with same-class controls, M024 bank discrimination and exact known-alternative DP. Implemented, not novel, all rejected as standalone contributions. Guarded minimum width only diagnostic. No candidate freeze.

P5.3 M025 split ordinal witness (cross Bonferroni) conditional candidate, maximin variant not advanced; M026 enumerated universal ordinal likelihood control; M027 prior-shift offset/dual-scale reporting; M028 affine geometry matched penalty. Implemented and evaluated development only, no freeze.

P5.4 M025 SOWT rejected as standalone method (sample efficiency and prior art gate fail). M029 closed order-union/fixed witness bank full-data controls, M030 exact context-stratified ordinal audit (CMH plus LP/IUT), M031 uncalibrated independent Beta posterior diagnostic (not BCC). All scoped controls; no candidate freeze.

P55 M032 group-balanced random-representative forest (reduced exploratory pilot, rejected); M033 estimated multi-target minimax allocation (classical convex program, gate failed); exact dedup, full-feature forest, all-budget allocation retained controls.

P55R2 M034: shallow ReLU centered-logit local contribution matching (grid alpha, Hungarian) + ridge; rejected standalone on prospective gate. M035 canonical/activation matching and ridge controls; M036 same-width nonlinear distillation controls posthoc. No freeze.

P55R3 M037 available-case Fourier moment estimator rejected standalone; M038 zero-fill polynomial and complete-case ridge/additive/HGB controls; M039 matched-mask real benchmark LR/RF/HGB. No novel frozen method.


P55R4 M040 exact moment-matched LP diagnostic; M041 classical frozen NTK forecast; M042 OR, rank and actual short-pilot geometric controls. M041 numerical screen passes but not novelty-cleared or cost-matched; no freeze.


P55R5: M043 conditional minibatch frozen NTK control, rejected standalone on ranking and cost. M044 additive noise quadratic diagnostic, classical. No new method frozen.


P55R6 M045 two-world minimax midpoint (classical diagnostic), M046 disagreement-only paired estimator (known active comparison, reject standalone), M047 source/NORM/TENT/EM controls. No new frozen method.


P55R7 M048 Euclidean gradient coordinate stress diagnostic; M049 classical covariance norm control, rejected standalone; M050 equal-deletion random/high-loss/Euclidean controls. No frozen method.


P55R8: M051 existing Zhou closed-form moment transport (source/target/both Gram), M052 existing non-parametric remask, M053 finite-empirical-population diagnostic, all controls only, no proposed/frozen method.


P55R9: M054 existing phase-wise DACI, M055 shared-state MACP-style two-sided independent control, M056 finite clipping/projected/rolling/tracker controls. None proposed/frozen; no superiority gate.
