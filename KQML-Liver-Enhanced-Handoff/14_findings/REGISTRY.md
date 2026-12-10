# Finding registry — INIT pre-P0, iteration 0
Evidence: notebook cells (zero-based), raw historical logs, prior README comparison. All are static deductions or historical observations; no new empirical runs.
| ID | Finding and evidence | Status / scope | Follow-up |
|---|---|---|---|
| F-001 | cell22/30 one qubit + scalar bottleneck, no inter-qubit entanglement | static confirmed for active config | H-001/002, EXP-003 |
| F-002 | cell41 val min .0825 epoch18, final .2184 epoch223; train .0033 final | historical; loss itself incorrectly weighted | H-003, EXP-004 |
| F-003 | cell28/38/41 scalar mean focal × mean ENS | algebra/static confirmed; not per-sample objective | H-003, EXP-002 |
| F-004 | cell11 18 rows removed before split | static; rationale unknown, potential selection bias not proven leakage | EXP-001/004 |
| F-005 | README/code differences in feature aug, scaling, qubits, interpretation | preliminary source comparison, manuscript not read | P1 reconcile |
| F-006 | prior detailed registry: small training fraction, single seed, no raw scores/CI | static; superiority unsupported | P1/P7 |
| F-007 | saved recall 1 vs specificity .3333; imbalance | historical; positive baseline important | EXP-004 |
| F-008 | train-only preprocessing is strength; patient grouping unknown | static | P1 provenance |
| F-009 | alpha_smooth=1 does not shrink weights toward one | algebra/static | EXP-002 |
| F-010 | index-to-row mapping and exclusion chronology not audited | open | P1 |
| F-011 | no best checkpoint active | static | EXP-004 |
| F-012 | source mismatch and missing dependency/data | blocker | P0 |
| F-013 | Hessian chain rule separates composition contributions (previous user-facing response called this F-006; preserve that alias) | mathematical identity; not novelty or causal claim | H-002/004/005, EXP-005 |
Alternatives: capacity, preprocessing, loss, seed, validation selection, classical periodic features. See theory and hypotheses. No negative *empirical* experiments yet. Corrections: original chat graph had rounded/inaccurate intermediate points; use CSV as authority. No finding superseded by new experiment in this handoff.

## P0 — engineering findings (not scientific model results)
F-014: 44/44 original manifest hashes match; PDF text normalization agrees; source manifest and provenance. Verified locally.
F-015: original preprocessing cells run on seed42 toy inputs, output 15 features, disjoint row indices; P0-SMOKE-001. Component check only; does not show clinical data leakage absent.
F-016: original BinaryFocalLoss backward finite on three dummy logits; not validation of ENS; P0-SMOKE-001.
F-017: quantum imports fail; full hybrid test blocked. Observed environment differs from historical; no resolved lock.
F-018: public arXiv v1 found, GitHub main confirmed, target 404, UCI license confirmed; exact CSV/submission remain pending. See 04_initialization/PROVENANCE.md.


F-019: user CSV schema, raw counts, missingness, duplicates verified (P0-DATA-001); historical byte identity unknown.
F-020: 18 row patterns map to 20 indices, drop_idx omits 41 and 69; class-asymmetric exclusions verified on user CSV, intent and bias effect unknown (resolves mapping portion F-010).
F-021: actual CSV legacy preprocessing yields historical 221/222/111 sizes, finite tensors, disjoint indices; scoped engineering validation, no model performance.

## P1
F-022: manuscript-code discrepancies in circuit, ENS, data distribution and analysis provenance; preprint extracted text vs notebook, not visual verification.
F-023: 570 distinct feature groups, no conflicting exact-feature labels; protected historical test and exact matches; 16 additional training rows, 13 negative/3 positive.
F-024: numeric autograd confirms ENS objective/gradient difference (P1-LOSS-001).
F-025: reconstructed one-qubit real and complex circuits match in float64, 32 cases; no historical PennyLane runtime (P1-CIRCUIT-001).
F-026: final RX angles redundant, only their sum identifiable; finite degree ≤14 scalar logit Fourier representation, mathematical deduction.
F-027: corrected ENS increases specificity and decreases sensitivity at .5 in MLP dev factorial; calibration degrades; conditional on surrogate.
F-028: best weighted-loss checkpoint not consistently superior; near-all-negative corrected predictions in dev.
F-029: raw RF/logistic controls higher mean dev AUC and lower Brier than transformed MLP arms; no causal attribution or hybrid comparison.
F-030: inclusion of excluded rows not uniformly beneficial in dev; changes sample size/composition and transforms; no proof of selection bias.

## P2
F-031: Fourier/data re-uploading/classical surrogate and QKAN conversion prior art directly overlaps H001/H006; no novelty claim.
F-032: GA2M, GAMI-Net, purification and dependence-aware ANOVA overlap H004; composition and reference recovery remain untested candidate gaps.
F-033: weighting/focal calibration prior art overlaps H007; TabPFN-4 Dec1 release; BUPA selector invalid liver target.
F-034: 9-task benchmark validated exact discrete product ANOVA reconstruction and marginal centering; 405 fits, no independent test.
F-035: expected basis/task effects and structural misspecification: additive controls miss pair/triple; Fourier strong periodic but not uniformly best; scoped dev.
F-036: correlated pair has lower observed dev RMSE yet higher product-reference component error for pair spline than independent task (not paired causal comparison).
F-037: composed sine has nonzero pair/triple reference components although latent additive; ground truth demonstration, not trained hybrid evidence.
F-038: balanced logistic offset restores posterior accuracy in synthetic low prevalence vs raw weighted model, not superior to unweighted, threshold BA falls.
F-039: WDBC dev baseline executed 15 fits; 114 reserved, distinct endpoint, not external liver validation.

## P3 (development, scoped)
F-040: paired copula sweep replicates predictive/structural divergence on pure pair in spline and correctly specified poly2; five seeds and two independent references.
F-041: pure pair spline misses true interaction in all five seeds at rho .9/.99, threshold .02; additive and composed targets also exhibit recovery deterioration.
F-042: reference centering does not universally improve recovery (46% of n256 cells); penalty changes and no EBM equivalence.
F-043: Gaussian additive-vs-pair two-point moment/KL and Pinsker error bound; MC moment check; observational equivalence at rho1.
F-044: ridge pair coefficient shrinks as design ill-conditioned; OLS counterexample shows variance; oracle pair-only succeeds with supplied structure. Not general impossibility.
F-045: finite Fourier interpolation of reconstructed Bloch matches 32 random circuits to 4e-15; not historical QNode validation.
F-046: fixed-scalar head comparison finds no uniform winner; Fourier7 beats Bloch on one Bloch teacher, Fourier14 wins high-frequency example, MLP nonperiodic; optimization mismatch caveat.
F-047: fixed linear scalar bottleneck irreducible rank2 Gaussian MSE >=2, empirical floor; linear task benefits from compression; not nonlinear encoder limitation.
F-048: ILPD linear preprocessing logistic controls show LDA1 AUC lower, combined affine dimension rank10; no consistent gain or clinical claim.
F-049: ICLR 2024 interaction Rashomon and dependent ANOVA/ALE/concurvity prior art directly overlap phenomenon; novelty remains open.

## P4 (theory, literature and numerical sanity; no candidate validation)
F-050: nearest FISC exact estimand inspected (joint vs individual permutation loss), empirical mask search; MCR, Rashomon consensus, optimal recovery and OED overlap proposed generic ideas. No novelty clearance.
F-051: optimized Gaussian additive alias g*, residual variance (1-rho²)²/(1+rho²); stronger scoped two-point KL/Pinsker bound; numerical moment checks.
F-052: fixed-dictionary joint ellipsoid yields simultaneous conservative reference-block intervals under exact model; known statistical machinery. Algebra tests validate coordinate invariance and linear witness.
F-053: 20,000 fixed-design Gaussian noise draws validate nominal joint F coverage but two-group norm intervals highly conservative; pair declaration nearly vanishes at rho .99/.999. Not comparative candidate evidence.
F-054: rank-one information update contrast/trace gain verified numerically; classical OED, no novel acquisition claim.

## P5 (development screening; no method advanced)
F-055: 6000 random-design exact simulations show RCSC enclosure improves triangle but fails P4 combined gate vs profile F in all 12 cells. 100/100 angular enclosure checks, no rank failures in 594k paired bootstrap refits.
F-056: Direct percentile bootstrap on nonnegative norm never covers true zero here; centered block bootstrap restores empirical joint norm coverage, not universal honesty.
F-057: A2 max-block MC pivot yields .8480 resolved vs profile .8421 but wider average median intervals; no gate pass. Near-threshold stress correct resolution only .05283, low error mainly abstention. Known simultaneous inference overlap.
F-058: Contrast-specific uncertainty ranks amplitude failure much better than global condition in two DGPs but matches marginal SE/trace; no novel diagnostic, no independent validation.
F-059: SIA minimax dramatically reduces variance vs random but not strong target A/c/D; target-A resolves more. B2 block-log improves minimax but target-D matches; no advancement.
F-060: Fixed-pool 8000 noise evaluations show worst width and threshold-decision utility diverge; cost10 minimax exchange reduces width yet correct resolution drops; scoped to fixed pool.
F-061: IWMB and directional variant fail against matched-span ARD/group lasso on development tasks; fixed-penalty weak pair suppresses true signal and worsens structural RMSE despite occasional predictive gain.
F-062: Hidden gated interaction counterexample: reference pair34 norm1, observed training event probability 1.537e-12 at rho .99; equal-prior testing lower bound ~.5 for n256 via coupling. Known overlap/partial ID principles, scoped two worlds.
F-063: 4500 paired designs confirm false-negligible declarations at rho .99 n256 (100% under hidden world), exact null world coverage .970; not valid F failure for correct model, highlights misspecification/reference-support ambiguity.
F-064: P5 targeted prior art simultaneous maxT, compound OED, generalized ridge and covariate-shift minimax directly threatens all standalone proposals; pivot conditional, no novelty cleared.

## P5.2 (exploratory scoped pivot)
F-065: C-infinity bounded hidden interaction replicated on Gaussian and uniform diagonal mixtures; at dependence .99 n256 true .5 signed coefficient, hidden OLS intervals cover 0% and declare negligible 100% in both. Exact-model null coverage .94/.97. 2400 paired designs.
F-066: Coupling yields testing error, honest interval width and decision-power bounds for two fixed smooth bounded worlds; known partial identification principles, no novelty claim.
F-067: 1080 finite-grid data sets show correct-class box/LP/affine bounds protect same signed estimand, generally abstain; wrong L=.15 yields .6139 coverage/.3861 wrong decisions overall, hidden wrong .9361. Known noise and L.
F-068: Post-hoc 96 designs at n256/1024, two valid L values: cutting-plane approximate bias-aware weights shorten mean interval but fail decision utility gate vs same-class nearest affine; only 78/192 solver convergence. Guarded radius replay no advancement.
F-069: 1080 finite-pool acquisitions; known two-world conditional error .5 if no support hits; disagreement better than within-class c design when alternatives accessible, not better than strong classical discrimination; cost-aware exact knapsack benchmark.
F-070: Held-out one-sided gate reveals bank mismatch: mix .2 cost5 alternative2 oracle error .00307 vs mean/robust .0834. No oracle-free discovery claim.
F-071: Targeted prior art, particularly Armstrong/Kolesar convex-class inference and ICML 2024 Lipschitz partial ID, directly overlaps proposed principles; no candidate for P6.

## P5.3 (exploratory discovery reassessment)
F-072: 223/223 prior hashes verified; full registry reassessment identifies distinct ordinal vs link vs response estimands; no empirical claim from checksum.
F-073: exact finite 3x3 monotone cycle has no additive representation up to strictly increasing transform despite every row/column monotone; rational 3-order cancellation witness; classical ACM, no novelty.
F-074: 1920 independent binomial grid datasets show split cross-witness higher power than Holm LP in two cycle regimes; ordinary sign reversal misses monotone cycles; known-link LRT rejects removable nonlinear teacher (different null). Conditional finite-sample IUT under independent cells/splits; no novelty clearance.
F-075: posthoc full-order universal e-value comparison on 1296 cones and 960 new 3x3/5x5 designs; 5x5 weak n4096 cross .55 vs Holm .30, maximin .375; maximin inconsistent, large cell counts, no direct prior-art comparison.
F-076: exact prior shift yields probability contrast sign reversal at constant zero logit pair, ranks preserved; fixed reference/known prior; known nonlinear model and label shift principles.
F-077: 1440 logistic fits on 360 data sets; weighted offset reduces posterior RMSE vs raw weighted in reported source .1 target .9 case but does not beat unweighted; no focal or clinical claim.
F-078: 5 ILPD development splits confirm affine augmentation equivalent to generalized ridge, prediction differences <=1.161e-9; orthogonal whitening restores raw predictions; no additional linear information, no general nonlinear claim.
F-079: direct novelty threats Dunn/Anderson, classical ACM, Karabatsos and Student/Read 2025; conditional direction A selected for one targeted follow-up, no P6, no method novelty claimed.

## P5.4 (targeted ordinal screening)
F-080: P53 hashes 258/258; Dunn/Anderson full text inaccessible; Karabatsos manuscript method and Student/Read full HTML reviewed; original BCC/SL/MLM not reproduced. Prior-art gate unpassed.
F-081: Finite strict-link null closure equals union closed order cones; tie-only alternative in closure cannot have power > alpha for uniformly valid finite-sample tests. Proof in P54_THEORY; no novelty assertion.
F-082: 1440 grid data sets; 7 valid variants all zero null rejection on 720; cross beats Holm but ties adjacent order-union on weak N18432, no realistic N gate. Missing counts diminish power.
F-083: independent beta-posterior strict-order mass threshold rejects 53.33% of grid nulls; uncalibrated diagnostic not BCC; near ties strong failure.
F-084: 216 higher-dimensional selected-context datasets; Holm/cross/slice-bank all zero at N<=2048; rare all zero even N8192.
F-085: exact context-stratified order-union replay power .4167/.75 at N2048 d6/d10 repeated cycle; fresh two-context replicated cycle .375; no weak/rare power. Classical exact CMH/IUT, not novel.
F-086: conditional additive teacher with nonremovable marginal mixture; naive marginal order union rejects 100% at N8192, stratified zero; rejection not false for marginal estimand but invalid conditional interpretation.
F-087: 225 deterministic ILPD development surface audits; logistic 0/75, RF39/75, HGB40/75 strict witnesses, 225 sqrt invariance and rational witness validation; nearest-neighbor support only heuristic; not causal/clinical evidence.
F-088: G6 no advancement; M025 fails same-null sample gate, stratified adaptation remains validity control; no frozen method or claimed novelty.

## P5.5-RP
F-089: CRC and manifest 300/300 verified; three-domain targeted literature, 18 distinct candidate ideas (not validated gaps).
F-090: shortcut exact multiplicity increases feature inclusion probability; sqrt RF shifted BA .2095→.0992 at 16 copies, ID nearly unchanged, 6-seed reduced pilot.
F-091: exact dedup returns .2095; grouped .1822/.1914 below full .2353/.2391 exact/noisy; candidate fails.
F-092: correlated difference counterexample group mean/representative near chance, ridge/full RF better; do not infer sufficiency from correlation.
F-093: digits 3 development splits exact cloning sqrt BA .9247→.9104, dedup invariant; limited artificial intervention.
F-094: estimated minimax fails 15% multi-target RMSE gate, rare regime loses, approximate coverage min .65; pilot overhead full-budget controls further weaken.
F-095: G6 remains failed; no novel method or protected confirmation, preserve scoped benchmarks and reject both standalone candidates.

## P55-RP Round 2
F-096: 327/327 manifest verified; 3-domain literature audit, 15 new ideas, not novelty-cleared.
F-097: exact positive scaling/permutation source logit deviation <=2.13e-14; raw copy merge RMSE 15.95178 Digits and 9.04439 synthetic at envelope64, canonical near zero. Known symmetry control.
F-098: local+ridge improves over canonical ridge ~11.8% Digits and ~14.8% synthetic, below prospective 15% gate; five seeds each; no advance.
F-099: pair-local residual loss ignores cross-pair covariance; exact cancellation gives zero global error despite positive pair losses.
F-100: initial Digits bias axis constant; corrected posthoc 128 matched calibration yields higher local RMSE under biased than random subset in both data sets.
F-101: nonlinear logit distillation posthoc mixed; synthetic full local nonlinear .3163 vs ridge .2729, no consistent improvement.
F-102: M034 not advanced, G6 failed; direct PLeaS and symmetry-aware canonicalization not reproduced.

## P55-RP Round 3
F-103: 353/353 input hashes verified; targeted missingness literature incl PRIMO method and repo landing, 10 ideas; novelty not cleared.
F-104: exact parity-mask design matches each marginal and pair observation probability, triple 0/.25; exact independent observed-law TV0/.15, full-target regret lower bound delta^2 under two-world ambiguity.
F-105: independent uniform Walsh coefficient identification iff positive co-observation, scoped interior model; correlated X1=X2 counterexample TV .3 even and odd; classical identifiability overlap.
F-106: 192 synthetic blocks, 1152 metric rows, N2048 q0 to1 regret poly ridge .10068->.00779, moment .10127->.01007; both signs improve; moments lose strongest ridge at q1, reject standalone.
F-107: 160 real metric rows initial and 160 posthoc balanced, Digits mixed small effects, Wine Brier worsens for all three pooled methods at odd masks despite identical realized marginal counts; artificial masks, no universal benefit.
F-108: exact known-magnitude parity sign error matches 75000 Monte Carlo draws across 15 settings, q0 .5, N256 q=.01 .35544, q=.25 .005943; oracle test not learned-model evaluation.
F-109: G6 remains failed; preserve diagnostic, no novel method or protected confirmation; direct PRIMO/StableMiss not reproduced.


## P55-RP Round 4
F-110: 397/397 input hashes, CRC OK, file-level inventory; full semantic audit not complete.
F-111: Wang 2026 v2 (Nov27) confirms one-step OR guarantee and empirical longer-horizon results; official repo listing lacked executable source, not reproduced.
F-112: exact moment-matched worlds share spectrum, OR, initial loss and G1; finite-horizon non-identifiability from these summaries; classical spectral identity.
F-113: 24/24 adversarial pairs exceed .10 G50 gap; average .2391/.5747; 144 one-step bound checks pass, no contradiction.
F-114: 112 nonlinear checkpoint probes; OR ranking .75/.7857 versus effective rank .6071/.6071; frozen NTK ranking .875/.8571; numeric criterion passes.
F-115: kernel forecast G50 MAE .0804/.0614 vs exp5 .3015/.3168; costs not matched, kernel slower than 5-step pilot; classical overlap.
F-116: no average actual loss of plasticity vs fresh in short histories; posthoc trained-only advantage persists, ranking advantage over exp5 uncertain.
F-117: G6 NOT PASSED, no novelty cleared, no method frozen/protected eval; retain finite-horizon diagnostic and controls.


## P55-RP Round 5
F-118: 425/425 input hashes and CRC verified; Wang source now visible, local clone DNS failed; official experiments not run.
F-119: Official OR is product of gradient strength and reliability; Round4 full-batch field only deterministic special case, Round5 strength surrogate.
F-120: 16 streams/64 checkpoints, 96k history and 3200 probe updates; final gain above fresh +.1657/.3697 teacher/Digits, below-fresh gate fails.
F-121: Last-layer inactive-on-probe fraction grows .0605->.8105/.2949->.5996 despite better mean final loss than fresh; not causal or global death.
F-122: Conditional NTK MAE .0445/.0658, rank .875/.9167 vs 20-step pilot .9583/.9792; median time exceeds full 50-step rollout; prospective practical gate fails.
F-123: Additive-noise matched strength/reliability/G1 control: 12 pairs, 480k trajectories; 9/12 gap>.01 at t100, max simulation z 2.536; classical covariance propagation.
F-124: No genuine impairment, official replication, practical advantage or novelty clearance; stop standalone spectral forecast, retain diagnostics, G6 not passed.


## P55-RP Round 6
F-125: Round5 CRC/hash 447/447; TENT raw mechanics inspected, no official benchmark replication.
F-126: Two worlds with same marginal, opposite posterior correction; minimax midpoint exact Brier regret, classical ambiguity.
F-127: 48 shifted pairs/16 null pairs; opposite 0-1 signs 96/96, EM improves L and harms C in all shifted cells, numerical identity verified.
F-128: Disagreement audit exact variance m^2-D^2 over n vs m-D^2 over n; classical paired comparison.
F-129: 230400 simulated audits, 32-label accuracy .7647->.9208/.6617->.9283 and RMSE .0714->.0288/.0400->.0092; direct prior art overlap.
F-130: 6 CNN fits, 18 real-label resampled streams; TENT at .95 prior balanced accuracy .991473 vs source .990229; fails harm reproduction criterion.
F-131: No novelty cleared or official/full real benchmark reproduction; G6 not passed, no freeze, standalone diagnostic/audit rejected.


## P55-RP Round 7
F-132: 463/463 input hashes verified; selected MEE paper and public source lines inspected; no official benchmark reproduction.
F-133: Fixed-function invertible coordinate map changes Euclidean input-gradient norm ordering; classical chain rule.
F-134: 16 source MLPs/80 transforms; wide-scale bottom-20% Jaccard .539291/.526831 Gaussian/Digits, final cut .597078/.678838, max logit error 2.3093e-14; controls all 1.
F-135: Covariance-weighted norm invariant in all 80 evaluations, max normalized discrepancy 4.6716e-15; diagonal covariance rotation overlap .943164/.914636; classical geometry.
F-136: 96 matched retraining fits; covariance accuracy .706719/.838194 vs strongest matched random .714219/.840741, no utility gate; no-delete .717188/.843287.
F-137: Base final cut precision .007812/0; covariance matched precision .007812/0; mostly clean deletion in this symmetric artificial-noise setup, no actual MEE filtering replication.
F-138: G6 not passed; reject covariance pruning standalone; scope and overlap unresolved. No protected tests, freeze, P6/P7.


## P55-RP Round 8
F-139: Round7 input 480/480 hashes verified; three candidate topics compared, DAMS code/formula inspected, local DNS failure, independent reproduction only.
F-140: Main screen 360 cells/2520 rows, UCAR paired mean gains -.000362/.004706/.000762/.005649 (bern1/2, diabetes/RAND), H71/72 fail; same-mask controls pass.
F-141: Main real-label anchor-dependent MAR cross-error increase max .01862/.02680; H73 and H74 fail; no meaningful harm to source established.
F-142: Always-observed synthetic anchor trivializes redundant feature benchmark; separate post-screen Figure2a protocol locked before new execution.
F-143: Figure2a 760 cells/3040 rows; eps .10/.90 gains .1914/.2001 and .0195/.0710; qualitative reproduction, strict joint gate fails confounded eps .10; all oracle gaps and null controls pass.
F-144: Fixed empirical population exact UCAR/same moment transport residual <=1.53e-13; MAR cross residual .04758/.05907 and Gram residual .2151-.3039; known assumption violation.
F-145: Population MAR excess relative to oracle diabetes .00427/.00610, RAND .00058/.00023; H76 fails joint gate; all MAR adjustments improve source, no meaningful source harm.
F-146: G6 NOT PASSED; no novel candidate, official run or natural missingness shift validation; pause standalone branch, preserve controls and failures; no protected evaluation or freeze.


## P55-RP Round 9
F-147: 506/506 hashes verified; paper phase-wise recursion and qmd pooled formulas inspected, official execution blocked; four observed series acquired locally.
F-148: preflight CO2 NaN assertion abort, before outcome metrics amended protocol to longest 452-month complete segment; no interpolation.
F-149: 360 configs, 59160 interval records, h1 exact and telescoping residual 2.415e-15; H77 passes.
F-150: H78 0/16 fails, phase h>1 mean raw .866285 and finite .808709; local coverage not established under locked concealment criterion.
F-151: pooled H79/80 fail (-3.10% local shortfall gain; .81% score gain vs simple, 1/4 datasets). No matched-label advantage.
F-152: H81 passes 10/16 across all 4 series; phase full-line 315/1572, 76 lost coverage after fallback, pooled 498/1572, 98 lost; known prior art.
F-153: follow-up 864 configs/141984 rows; projected/output clip gains 4.20%/3.72% vs phase fallback; best finite .63% vs simple; all H82-84 fail. Same data, exploratory.
F-154: G6 not passed; no novel method or official reproduction; pause delayed-ACI branch, no freeze/P6/P7/protected evaluation.

## P55-RP Round 10 (retrospective audit, not new independent scientific claims)
F-155: Round9 CRC pass, 536/536 hashes; 154 unique historical finding IDs and H001–084 verified; direct external data/source access blocked by DNS, no configured Kaggle credentials detected.
F-156: R4–9 retrospective paired audit, 29 contrasts with 20k seed-cluster resamples each; R4 rank gains over actual pilot uncertain, R5 rank inferior to longer pilot, R6–8 practical gates unchanged; conditional descriptive intervals only.
F-157: R9 raw metric reconstruction 2448 segment rows, max discrepancy 1.421085e-14, 144 historical selected configurations match validation minima and evaluation scores (ties allowed).
F-158: R9 h>1 validation choice retrospective evaluation-oracle relative score regret best finite .168333 vs within-pool oracle, selected best 1/16; simple .151555, best 7/16. Pool size and time shift confounded; no deployable oracle or novel mechanism.
F-159: R9 leave-one-series-out projected pooled gains .040062–.043877, all below .05; best finite vs simple sign unstable (-.025441 to .035761). No independent confirmation.
F-160: R4–9 hypothesis ledger 12 scoped passes,16 fail/reject including partial,2 exploratory/descriptive,1 untested; no cleared method. G6 NOT PASSED, pause low-value screens pending feasible official benchmark and novelty clearance.

## P55-RP Round 11 (source contract diagnostics)
F-161: 553/553 input hashes, CRC pass; individual official source/docs retrieved via connector; local DNS/official dataset and Kaggle blockers remain.
F-162: TabFSBench source blob 3956b08d16c72a0af83aa27f134518d9f6c33fa2 computes full-data Pearson for single/least/most; retrospective vs prospective estimands differ, not training leakage proof.
F-163: 713/3720 full masks changed under test-label permutations, 0/3720 train-only; 3 real bundled datasets, not official benchmark.
F-164: original labels most masks identical 93/93; least differ21/93, mean abs accuracy differences .001698/.004480 and diabetes NMSE .010625; no practical superiority or substantial general failure established.
F-165: exact positive-perfect correlation feature exclusion and single-loop IndexError in fixture, random degree off-by-denominator static check; official incidence unverified. G6 NOT PASSED.
