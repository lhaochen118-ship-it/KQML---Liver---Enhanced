<!-- 05_research_questions/REGISTRY.md -->
# Open questions
RQ-001 What nontrivial property remains beyond classical equivalent? RQ-002 Where do feature interactions arise in scalar composition? RQ-003 How much historical gain is explained by protocol/objective? RQ-004 Can identifiable interaction recovery improve small-data learning? RQ-005 How do supervised compression and preprocessing alter interpretability? No gap verified yet; P2 full review.

P2 RQ-006: under what conditions does predictive generalization diverge from reference-structure recovery in small correlated data? Distinguish reference extrapolation, regularization, model misspecification, and finite sample effects.

P3 RQ-007: can residualized information/uncertainty intervals identify when interactions are not learnable without extra assumptions? RQ-008: how can acquisition or justified structural prior improve recovery under weak overlap without oracle leakage? Compare Rashomon/FISC and existing concurvity diagnostics.

P4 RQ-009: can certified, narrower block uncertainty give useful abstention beyond classical profile/Scheffe at controlled family error? RQ-010: can cost-constrained contrast acquisition improve structural decisions over optimized OED? RQ-011: can a matched information-aware mixed functional basis improve reference recovery beyond tuned ridge/ARD while preserving predictive error?

P5.2 RQ-007: scoped support/approximation ambiguity supported; open whether a distinctly novel and practically usable estimand-aware certificate exists beyond optimal recovery. Current candidates rejected; no automatic continuation.

P5.3 RQ-012: can calibration-invariant nonremovable structural tests use sparse witnesses, control finite-sample error and scale beyond exact order enumeration while beating direct ACM/monotonic linear model methods? RQ-013: separate risk and logit contrasts under exact prior shift (control). RQ-014: quantify metric changes from affine feature augmentation (control).

P55 RQ-015: schema multiplicity and shortcut reliance under shift; scoped signal, group mitigation rejected. RQ-016: multi-target label-budget allocation; minimax candidate rejected, full-cost control useful.

P55R2 RQ-017: does local functional contribution matching improve fixed-width merge fidelity beyond canonical and activation controls? Scoped improvement below gate; cancellation limits surrogate. RQ-018: does calibration support alter fidelity at fixed budget? Exploratory corrected pilot.

RQ-019: Can observation policies matching low-order marginals differ in higher-order supervised identifiability? Scoped independent product answer yes; empirical utility not universal; novelty unresolved.


RQ-020: Can identical one-step metrics hide distinct finite-horizon trainability, and can residual-aware forecasts outperform strong matched-cost controls in real plasticity-loss regimes? First part scoped yes, latter pending.


P55R5 RQ-020 follow-up: matched additive noise diagnostic supported, long stream below-fresh and practical forecast gates fail. Do not repeat M041/M043 absent new evidence; official SCR reproduction or new question next.


<!-- 06_ideas/P4_IDEA_BANK.tsv -->
ID	Family	Idea/mechanism	Prior art IDs	Gap to investigate (not established novelty)	Falsifier / control	Decision
I01	Identifiability	Reference-whitened contrast information, compare generalized eigen directions	A06,A14	Does pair-specific conditioning predict failure better than global condition number?	Matched design with nuisance collinearity only; compare VIF and partial F	M17
I02	Identifiability	Residual interaction Gram after projecting main and all other pairs	A02,A05,A14	Quantify which entire interaction block is weakly identified	Equal correlation but unequal residual information; compare concurvity	M17
I03	Identifiability	Sharp additive-vs-pair Gaussian alias after optimizing additive nuisance	A02,A06	Exact pedagogical stress family and sample/noise law	Monte Carlo and conditional likelihood, Hermite residual orthogonality	Theory control
I04	Identifiability	Null-space witness functions with reference-normalized structural displacement	A01,A03,A06	Actionable counterexample for each pair, not only scalar uncertainty	Compare exact trust region and mask sampling on same dictionary	M17
I05	Identifiability	Local curvature of logistic likelihood for link-scale structural effects	A08,A22	Separate response scale and covariate information	Separation/rare positives cause undercoverage; compare profile LR	Deferred
I06	Identifiability	Generalized eigen phase diagram by n, noise and overlap	A06,A14	Predict recovery boundaries across different copulas	Held-out DGP breaks phase diagram after normalizing information	M17
I07	Identifiability	Alias graph linking interchangeable basis groups	A01,A14	Report weakly identifiable clusters rather than unstable individual pairs	Compare graph with SVD/concurvity and arbitrary grouping	Deferred
I08	Identifiability	Reference sensitivity map for each contrast across plausible product measures	A11,A12,A22	Distinguish target change from estimator error	Stable truth under affine scaling yet scores change spuriously	M20
I09	Uncertainty	Simultaneous norm intervals for pair functions from confidence ellipsoid	A03,A08,A13,A22	Compare efficiency/utility to existing exact and bootstrap methods	No gain over Scheffe or profile bound means no method novelty	M17
I10	Uncertainty	Three-way presence/absence/undetermined using practical effect threshold	A04,A08,A21	Decision utility with finite-sample control of false structural claims	At matched family error coverage/utility no better than ordinary equivalence tests	M17
I11	Uncertainty	Bias-aware enlargement from prespecified dictionary approximation bound	A06,A13	Quantify model-class dependence rather than unjustified confidence	Misspecified teacher violates bound; no honest narrower interval	M17 extension
I12	Uncertainty	Separate sample uncertainty, model multiplicity, reference sensitivity	A01,A03,A11	Report which source drives uncertainty with controlled interventions	Components not separable or double-counted under joint simulation	M20
I13	Uncertainty	Pointwise simultaneous band on interaction surface, localized abstention	A08,A12,A13	Discover reliable subregions without assuming global recoverability	Compare spline confidence bands at same grid family error	M17 extension
I14	Uncertainty	Split-learned dictionary with held-out inference stage	A08,A21	Honest learned features with exact conditional baseline	Loss of sample efficiency outweighs coverage gain versus fixed basis	M17 extension
I15	Uncertainty	Sparse hierarchical selection with multiplicity-aware block testing	A05,A08,A21	Contrast strong vs weak heredity under pure pair DGP	Pure interaction systematically missed; compare group lasso + holdout	Deferred
I16	Uncertainty	Rashomon witness audit on same target and model space	A01,A03,A09	Separate search failure from estimand differences	Exact ellipsoid range vs sampled mask; no improvement beyond exact routine	Required baseline
I17	Data acquisition	Minimax reduction of worst pair contrast variance per purchased label	A07,A15	Mixed interaction groups, constrained realistic pools and unknown noise	Compare c-/A-/D-optimal and random at equal cost; no improvement	M18
I18	Data acquisition	Acquire samples maximizing residual interaction direction rather than density	A07,A15	Does nuisance-orthogonal sampling improve multi-pair precision?	Matched pool with leverage scores and fixed budgets	M18
I19	Data acquisition	Batch diversity in weak eigen-directions	A07	Avoid redundant near-collinear acquisition within batches	Sequential optimal design dominates at matched latency/cost	M18 extension
I20	Data acquisition	Multi-environment information complementarity without causal claim	A07,A11	Complementary covariance shifts can resolve aliasing despite per-site weakness	Same total n across identical vs opposing rho; test concept shift negative control	M19
I21	Data acquisition	Adaptive stopping when intervals cross practical threshold	A04,A07,A21	Label efficiency with valid inference after adaptive sampling	Naive fixed-n intervals under adaptive stopping undercover; separate inference batch	M18 extension
I22	Data acquisition	Acquisition under measurement cost and feature feasibility masks	A07,A15	Per-label and per-measurement constrained utility	Unrealistic off-support pool advantage disappears under feasibility masks	M18 extension
I23	Data acquisition	Design to distinguish additive and interaction candidate mechanisms	A15,A06	Use projected composite alternatives instead of known two-function oracle	Classical T-optimal discrimination matches it; no novel acquisition	M18 control
I24	Representation	Spectral head selected by observable information instead of frequency count	A16,A17,A18,A19	Frequency basis stability across dependence and small n	Same span and optimized ridge/ARD matches improvement	M21
I25	Representation	Hybrid spline/Fourier block chosen on held-out training criterion	A18,A19	Mechanism-specific bias/variance when periodic and local effects coexist	Nested CV kernel mixtures match performance	M21
I26	Representation	Reference-orthogonal spectral tensor interactions	A10,A18	Separate learned frequency main effects vs pair effects under fixed target	Purified tensor spline/GA2M equivalent or better	M21 control
I27	Representation	Frequency reparameterization of Bloch teacher with explicit spectral penalty	A17,A19,A20	Compare optimization cost and representable spectra under equal budget	Fourier ridge dominates as in P3 or no difference after cost matching	Challenger control
I28	Representation	Learn latent width using observable rank and target-aligned curvature	A14,A18	Avoid rank loss with minimal dimension	Learned nonlinear encoder width1 encodes target; compare bottleneck CV	Deferred
I29	Representation	Quantify interaction generated by head via chain rule vs encoder contribution	A01,A10	Mechanism attribution accounting for coordinate nonuniqueness	Equivalent reparameterization changes proposed decomposition	Control only
I30	Representation	Sparse multi-index residual using mixed Hessian rank	A05,A14	Low-rank interactions when d large	Additive with nonsmooth functions or dense interactions; compare spline tensor low-rank	Deferred
I31	Robustness	Missingness-induced weak identification with mask-specific information	A06,A14	Pair estimability when both features rarely measured jointly	MAR vs MNAR counterexample; compare complete-case and IPW under known MAR	Deferred
I32	Robustness	Errors-in-variables interaction attenuation vs collinearity	A06,A14	Separate measurement error from support loss using known repeat measurements	No identifiability without replicate/known error; compare SIMEX baseline	Deferred
I33	Robustness	Heteroscedastic structural confidence sets with robust covariance	A08,A13	Scope when Gaussian certificate fails, not first robust inference	HC3/bootstrap at equal coverage; heavy tails cause failure	M17 extension
I34	Reliability	Class weighting effect on structural link vs probability scale	A23,A22	Calibration may change apparent probability interactions without link changes	Known logistic additive logit; compare weighted offsets and proper loss	Validity control
I35	Scientific discovery	Benchmark truth vs model recovery vs reference shift explicitly factorized	A01,A11,A12	Challenge existing explanations on same targets and fixed references	Trivial baselines solve all cases or metric redundant with centered error	Benchmark contribution candidate
I36	Scientific discovery	Interaction certificate transfer across cohort with same conditional mean	A07,A11,A12	Coverage transfer only under verified shared conditional function	Concept shift counterexample; no clinical/external claims from WDBC	M19 extension


<!-- 06_ideas/P4_SELECTION.md -->
# Portfolio decision G5 (subjective screening, not acceptance probabilities)
Score weights: gap distinctness 25%, scientific depth 25%, falsifiability 20%, feasibility 15%, generality 15%; 0–5 anchors per criterion (0 none, 5 strong); scores are subjective and high overlap reduces gap. Do not pick solely score; keep distinct challenger.
| Method | Gap | Depth | Falsifiability | Feasibility | Generality | Weighted /100 | Decision |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| M017 RCSC | 2 | 5 | 5 | 4 | 5 | 82 | A primary; standard ellipsoid is baseline, extension needed |
| M018 SIA | 2 | 4 | 5 | 4 | 4 | 74 | B complementary mechanism, c/A-optimal high overlap |
| M019 multi-environment | 2 | 4 | 4 | 3 | 4 | 67 | Defer; optional DGP for B |
| M020 dual reporting | 2 | 3 | 4 | 4 | 4 | 65 | Audit control, no separate implementation |
| M021 IWMB | 2 | 4 | 5 | 4 | 4 | 74 | C independent challenger; spectral control |
No method has cleared novelty. Tie between B/C kept for diversity. Reject any that matches only naive controls, or simply recovers known method. A/B could become one story only after evidence; not mandatory. If all fail, pursue bounded benchmark/discovery or pivot, not forced paper. Review nearest methods in full text/implementations before G6; Biometrika full text, FISC repository, AISTATS sampler, group selective inference, OED and KAF exact penalty remain open. Distinct targets must not be scored against same ground truth without transformation.


<!-- 06_ideas/P53_REASSESSMENT.md -->
# Reassessment of 36 original ideas and all negative-result phases
I01–I16: retain pair-specific classical inference, uncertainty, partial identification as controls, not standalone methods after P5/P52; I05, I08, I12, I20, I29 and I34 suggest disentangling output-scale effects from structural effects. I17–I23: acquisition rejected as main method vs classical design; I20 and I36 multi-environment concept shift remain possible but not screened in P53. I24–I30: spectral/basis methods overlap known work, IWMB rejected; I28/I30 nonlinear encoder rank still open but not prioritized. I31–I33 missingness, measurement error, heteroscedasticity remain genuinely deferred; not evidence of failure. I34 explored new prior-shift transport. I35 benchmark direction revised to distinct estimands and counterexamples; I36 not tested. Historical H001–028 retain scoped statuses (no protected data, no untested assumptions promoted).
New gaps considered: (1) ordinal/nonremovable structure in binary model audit — selected conditional; (2) sparse exact Farkas witnesses with split finite-sample confirmation — implemented; (3) bottleneck-witness selection — tested, not advanced; (4) exact global ordinal likelihood — control, combinatorial bottleneck; (5) class-prior transport with fixed reference — tested, control; (6) separating response/link/ordinal estimands in benchmark — retained candidate benchmark contract; (7) affine geometry penalty equivalence — tested on ILPD, control; (8) multi-cohort ordinal transport with nonmonotone recalibration as counterexample — future; (9) measurement masks and interaction identification — deferred; (10) independent learned-encoder reparameterization audit — deferred. No automatic method freeze. A only for one targeted follow-up, not guaranteed novelty; avoid more open-ended tuning. If direct methods reproduce equivalent tests/power, terminate A and consider reporting bounded negative results or a separate research problem.


<!-- 06_ideas/P55R2_IDEA_BANK.tsv -->
ID	Idea	Mechanism	Strong control	Falsifier	Disposition
RP-19	Function-level local merging	Pair neuron contribution approximation	Canonical/activation alignment + ridge and distillation	Global residual cancellation	M034 screened
RP-20	Gauge stress benchmark	Permutation and positive scales preserve f	Canonical matching	Canonical controls fully invariant	Diagnostic only
RP-21	Global covariance merge	Cross-neuron residual covariance objective	Direct logit distillation	No generalization gain under calibration shift	Defer; overlap
RP-22	Merge calibration coverage	Same calibration budget different support	Random subset and stratified selection	No difference at matched size	Posthoc control
RP-23	Adaptive merge width	Retain discordant features within budget	ZipIt/PLeaS	No improvement over partial merging	Defer; direct prior art
RP-24	Ray-splitting gauge	Duplicate hidden rays with divided outgoing weights	Exact duplicate collapse	Near rays encode real differences	Defer; related prior art
RP-25	Layerwise gauge conditioning	Magnitude scaling changes optimization only	Path normalization and scale-invariant optimizers	No controlled benefit	Defer
RP-26	Missingness joint-mask shift	Same marginal missing rates different mask dependence	StableMiss/DAMS	Conditional Bayes predictor solves	Defer
RP-27	Informative mask policy reversal	Label-related observation mechanism changes	Missing-indicator predictor and oracle	Unobserved target nonidentifiable	Defer
RP-28	Acquisition mask cost	Optimize missing-feature acquisition with policy uncertainty	Value-of-information policies	Cost mismatch	Defer
RP-29	Mask conditional extrapolation	Rare co-observation geometry	Pattern-specific Gaussian oracle	Oracle matches pooled model	Defer
RP-30	Seed coupling design	Covariance changes contrast variance	Paired/unpaired designs	Negative covariance defeats pairing	Defer; known math
RP-31	Benchmark compute allocation	Train seeds vs evaluation items tradeoff	Hierarchical variance decomposition	Dominant variation changes with regime	Defer; direct prior art
RP-32	Hyperparameter stochasticity	Ranking changes across tuning budgets	Nested equal-budget tuning	Ranking stable across budgets	Defer
RP-33	Prediction-target mismatch	Logit approximation versus accuracy/ranking	Ensemble and calibrated student	Lower logit error does not improve accuracy	Observed scoped diagnostic


<!-- 06_ideas/P55R2_SELECTION.md -->
Select one of three domains before outcomes: model merging (mechanism explicit, cheap exact function-preserving falsifier, realistic small real-data pilot, high novelty risk); missingness shift (meaningful, direct DAMS/StableMiss overlap, need same-estimand reproduction); benchmark variance (useful but direct established literature and limited novel question). 15 ideas retained, no asserted gaps. M034 only, no method advancement absent prospective gate plus direct prior art. See protocol and report.


<!-- 06_ideas/P55R3_IDEA_BANK.tsv -->
ID	Idea	Mechanism	Strong control	Falsifier	Disposition
RP-34	Order-matched mask designs	Same low-order marginals different high-order support	Exact parity and complete data	No identifiability difference	Screened diagnostic
RP-35	Coverage-aware Fourier estimator	Available-case orthogonal moments	Zero-fill polynomial ridge	No improvement	Rejected standalone
RP-36	Observation hypergraph rank	Identifiable functional terms in correlated feature basis	Observed likelihood rank	Classical equivalence	Open, not novelty cleared
RP-37	Budgeted co-observation design	Target term support under additive costs	Classical optimal design	No utility gain	Deferred
RP-38	Mask shift certificate	Source-target support mismatch	Pattern predictor and partial identification	No information beyond positivity check	Deferred
RP-39	Unknown synergy order discovery	Sequential acquisition with adaptive order	Random/optimal design	Overhead cancels gain	Deferred
RP-40	External paired anchors	Few jointly measured bridge samples	Complete-case and pooled training	No benefit at fixed cost	Deferred
RP-41	Correlated modality adversary	Redundancy invalidates pure parity impossibility	Exact observed law	Correlated counterexample fails	Supported diagnostic
RP-42	Unpaired benchmark uncertainty	Distinguish parameter from completion uncertainty	PRIMO and partial ID	No distinction under realistic models	Deferred
RP-43	Mask-order transfer learning	Learn shared terms from patterns then target residual	StableMiss/PRIMO	No stronger fidelity	Deferred


<!-- 06_ideas/P55R3_SELECTION.md -->
# Selection
Discovery-first selected RQ019, one track rather than three: low-order-matched mask policies with high-order information mismatch; mathematical identifiability and CPU experiment. RP35 classical available-case estimator is diagnostic; gate fails. Do not claim general missingness or multimodal improvement. Prior art threatens originality. Further work must be justified by direct reproduction and distinct estimand; no endless tuning.


<!-- 06_ideas/P55R4_IDEA_BANK.tsv -->
ID	Idea	Mechanism	Control	Disposition
RP-44	Moment-matched trainability ambiguity	Residual spectral moments	Exact GD and OR	Supported scoped diagnostic
RP-45	Finite-horizon frozen NTK forecast	Label-weighted spectral filter	OR, exp1, exp5	Screen passed numeric only; classical
RP-46	Krylov forecast under matched compute	Matrix-free quadrature	Actual equal-cost rollout	Deferred; prior-art risk
RP-47	Stochastic covariance alignment	Noise direction and curvature	Exact stochastic quadratic	Deferred; known overlap
RP-48	Dynamic kernel forecast	NTK drift correction	Short pilot and relinearization	Deferred
RP-49	Checkpoint ranking robust to loss scale	Task-normalized gain	Fresh reset and absolute loss	Deferred
RP-50	Trainability/retention Pareto	Separate new-task optimization from forgetting	Replay/LN/weight decay	Deferred
RP-51	Budgeted adaptation screening	Select continuation versus reset at fixed steps	Actual pilot decision	Deferred


<!-- 06_ideas/P55R4_SELECTION.md -->
# Selection
Chosen one track, finite-horizon trainability. Strong relevance, accessible mathematical control, nearest work dated 2026. Spectral-filter prior art is a high novelty risk. Conformal robust inference/PPI considered only at abstract level; deferred due direct reproduction cost and overlap with historical reliability, not declared inferior. No independent third track forced. Reject promoting classical frozen NTK as novel; retain as diagnostic and comparator. Numeric screen not sufficient for G6; no actual plasticity degradation across this short stream and no matched compute. Future genuine loss regime and official code/revision first.


P55R5 follow-up: RP-45/RP-48 frozen forecast family not advanced, RP-47 additive noise control scoped positive but classical; RP-49 fresh comparison gate fails. No additional ideas counted because mechanisms already in bank.


<!-- 06_ideas/P55_IDEA_BANK.tsv -->
ID	Idea	Mechanism	Strong control	Falsifier	Disposition
RP-01	Schema clone invariance	Random subspace representation multiplicity	RF full, dedup	Exact and noisy clones	A screen
RP-02	Group-balanced trees	One representative per cluster	Cluster mean, representative	Correlated contrast signal	A screen
RP-03	Contrast-preserving compression	Preserve low-variance residual directions	PCA, ridge, supervised reduction	Signal only in discarded residual	defer
RP-04	Schema perturbation benchmark	Information-equivalent feature edits	Dedup and invariance tests	Real schema changes vs artificial	defer
RP-05	Minimax multi-target audit	Worst loss-contrast variance	Neyman, proportional	Rare strata and pilot shift	B screen
RP-06	Joint label re-use	Shared true label across models	Paired active selection	Discordant model pairs	defer
RP-07	Audit budget accounting	Compare effective vs total labels	All-budget proportional	Homogeneous strata	B countercontrol
RP-08	Cost-heterogeneous audits	Cost-weighted sampling	Cost Neyman allocation	Cost misspecification	defer
RP-09	Sequential rank stability	Stop on simultaneous rank uncertainty	Confidence sequences	Near ties	defer
RP-10	TFM schema multiplicity	Feature-axis attention normalization	TabPFN/TabICL and trees	Duplicates and near copies	defer weights
RP-11	TFM context conflict	Conflicting demonstrations under shift	Retrieval and context subsampling	Correct rare contexts lost	defer
RP-12	Domain shift observability	Detect harmful conditional shift	MMD, confidence, labeled audit	Same marginal opposite labels	known limitation
RP-13	Gradient representation geometry	Equivalent parameterizations change dynamics	Whitening and natural gradient	Well-conditioned settings	overlaps F078; defer
RP-14	Training-data replication	Repeat rows vs sample weights	Weighted ERM	Optimizer and batch effects	defer
RP-15	Measurement redundancy versus replication	Noisy independent sensors can add information	Averaging and full model	Common noise vs independent noise	defer
RP-16	Model-family audit under low prevalence	Rare-target comparison	Stratified PPI and active testing	Rank reversal	defer
RP-17	Benchmark metamer audit	Equal ID risk different OOD risk	Group robust controls	Latent domain ambiguity	prior art risk
RP-18	Feature deletion sensitivity	Contrast null vs causal intervention	Conditional permutation	Correlated signal	defer, no causal claims


<!-- 06_ideas/P55_SELECTION.md -->
# P55 selection
A schema multiplicity/tree inductive bias and B multi-target audit allocation selected before metrics; original protocol preserved. Third domain foundation models deferred (weights, direct benchmarks and novelty unresolved). Qualitative scores (1–5, retrospective documentation of selection, not prospective scored ranking): A significance 4, novelty 2, falsifiability 5, feasibility 5; B significance 4, novelty 1, falsifiability 5, feasibility 5; TFM significance 4, novelty 2, falsifiability 4, feasibility 1. Two tracks chosen for CPU cost and distinct mechanisms. 18 ideas catalogued; not 18 validated research gaps. Both candidates fail advancement.


<!-- 07_hypotheses/P4_HYPOTHESES.tsv -->
ID	Research question	Hypothesis	Theory	Mechanism	Assumptions	Alternative	Null	Prediction	Setup	Controls	Dataset	Metrics	Support gate	Falsifier	Confounders	Resources	If supported	If rejected	Follow-up
H-011	RQ-007 pair-specific information	Pair-specific contrast amplification predicts pair failure beyond global condition number	T2 generalized eigen/residual Gram	Nuisance directions differ from relevant pair	Fixed basis and product Q	Global condition is sufficient	No incremental held-out predictive value	At equal global condition pair failure differs	Orthogonal rotations/block nuisance correlations paired seeds	VIF, partial F, global condition, oracle noise	Gaussian quadratic and copula pure pairs	Spearman risk ranking, held-out failure AUC	AUC gain >=.05 over global diagnostic in two DGPs with paired CI; versus pair VIF report equivalence	No incremental value over pair VIF or unstable under basis transform	Scale, ridge, changing reference	CPU <1 core-hour	Contrast-specific reporting justified	Use ordinary VIF; no new diagnostic	Test nonlinear blocks
H-012	RQ-007 uncertainty	Joint block intervals can separate trustworthy from undetermined effects at controlled simultaneous error	T2 F ellipsoid and norm bound	Use shared confidence region not one fitted model	Gaussian correct fixed dictionary p<n	Conventional Scheffe suffices	No width/utility gain beyond standard intervals	Broad intervals at rho high, informative at moderate rho	Multiple pair truth with null and nonnull, 500 repetitions each selected condition	Scheffe, partial F+Bonferroni, profile exact, bootstrap	P3 gaussian and correlated copula polynomial	Family error, width, decision fraction, accuracy	Exact baseline within MC tolerance of .05; extension +10pp decisions at same error in >=2 regimes	Undercoverage or no advantage vs best standard control	Post selection, sigma, tau, p/n	CPU <2 core-hours	Conditional reliability, novelty only if extension beats controls	Use standard inference as control	Trust-region tightening
H-013	RQ-007 numerical range	Exact block range improves decision rate over triangle outer interval	T2 trust region quadratic	Avoid loose worst direction bound when fitted vector aligned differently	Fixed PSD B, SPD G, numerical outer certificates	Conservative simple band adequate	No gain at same coverage	Tighter lower/upper especially multi-rank groups	Same ellipsoid and target; solve min/max with certified residual	Triangle, exact profile, random sampling	Polynomial and spline synthetic	Width, valid enclosure, runtime, decision fraction	>=10% median width reduction and >=5pp decisions without undercoverage in >=2 regimes	Violation of enclosure or profile baseline equally efficient	Numerical ill conditioning and solver tolerance	CPU <2 core-hours	Algorithmic efficiency candidate	No new method; profile baseline	Low-rank block solver
H-014	RQ-007 approximation	Explicit bias envelope avoids overconfident structural claims under dictionary misspecification	T3 deterministic bounds	Separate observation bias and reference residual	Known upper bounds (oracle only initially), known sigma	Intervals become useless	No useful valid decision at plausible bias bounds	Coverage restored vs naive OLS, narrower when bounds small	Nonpolynomial omitted interaction, vary amplitude and bound inflation	Naive F, larger dictionary, honest split, oracle bounds	Sine/bump/composed with small n	Coverage, false declarations, width	nominal .95 coverage within prespecified binomial MC tolerance and meaningful decisions	Coverage below MC threshold or all abstain even mild bias	Unverifiable Q bias, oracle bound	CPU <2 core-hours	Quantify assumptions and sensitivity	Report no credible certification outside exact class	Data-dependent bound validity
H-015	RQ-007 selection	Training-only adaptive dictionary + independent inference improves reliability relative to same-data feature selection	T2 conditioning and A08	Selection separated from inferential noise	Independent observations; target in chosen span or scope best class	Lost n cancels benefit	No coverage/utility gain over fixed dictionary	Same-data naive undercoverage; split preserves conditional claims	Compare 30/70 and 50/50 sample allocation using same seeds	Fixed dictionary, full split, selective group inference	Sparse pair d=4,12,30; p<n inference	FWER, width, prediction	FWER within nominal MC band; >10pp decisions vs fixed over two sparse regimes at matched coverage	Undercoverage or fixed baseline better	Selection misspecification, multiple testing, p<n	CPU <2 core-hours	Honest learned representation plausible	Keep fixed dictionary only	Cross-fit proof obligations
H-016	RQ-008 acquisition	Worst-block structural acquisition reduces costly ambiguous interactions better than prediction variance acquisition	T4 rank-one update	Buy labels aligned with weak contrast	Feasible unlabeled pool, fixed budget and dictionary	Standard A-/c-optimal suffices	No equal-cost utility advantage over OED	More resolved blocks for same m without error inflation	Pool from correlated mixture with limited rare discordant points; labels hidden until selected	Random, D-, A-, c-, weighted A-optimal, prediction variance	Gaussian and copula multi-pair	Worst width, correct resolved fraction, cost, RMSE	>=15% worst-width reduction vs random and >=5pp utility vs strongest OED in 2 regimes, no undercoverage	No gain vs OED or only infeasible candidate advantage	Pool selection, costs, rank seed	CPU <3 core-hours	Target-specific design candidate	Use OED as standard, abandon novelty	Batch design
H-017	RQ-008 coverage	Few discordant observations can reduce structural uncertainty more than many redundant observations	T1 KL and T4 information addition	Weak-direction information grows disproportionately	Shared f*, same noise, feasible support	Effect solely n or leverage	Same gains after matching leverage	Contrasts tighten sharply with rare off-diagonal labels	Fixed n and pool; vary feasible rare fraction	Random, leverage, c-optimal, oracle design	Gaussian pair vs additive and nonlinear copula	Info gain per label, width, error	Replicated monotone increase across 2 DGPs after fixed total n; no independent novelty unless beyond leverage	No contrast-specific benefit after matched leverage	Outliers, changing domain, extrapolation	CPU <1 core-hour	Explain information bottleneck	Coverage heuristic unsupported	Measurement cost
H-018	RQ-008 cost	Cost-weighted multi-group allocation retains utility under realistic rare sample price	T4 gain/cost	Avoid high-leverage but prohibitively expensive rows	Known costs, fixed budget; selection covariate-only	Cheap dense samples better	No incremental resolved blocks per cost	Optimal policy changes as discordant cost rises	Compare budget rather than m with price ratios 1,2,10	Random cost-aware, weighted A, c and D-optimal cost-aware	Synthetic pool mixtures with costs independent of y given X	Correct decisions per cost, interval width, runtime	>=5pp resolved fraction over cost-aware OED in two price settings, no false claims	No advantage or selection requires unobservable costs	Pool composition and cost model	CPU <2 core-hours	Practical feasibility conditional	Discard active extension	Feasible acquisition audit
H-019	RQ-008 multi-environment	Complementary correlation regimes improve structural identification at fixed total n	T2 kernel intersection	Different environment weak modes complement	Invariant conditional mean, comparable noise	Ordinary pooling explains gain	No effect beyond pooled information	Opposing covariance shifts reduce D_S	Equal n sites; aligned vs opposing correlation, concept shift negative control	Pool OLS, site balancing, optimal design	Gaussian/copula sites	Worst D_S, held-out reference error, coverage	Complementary sites improve D_S and recovery in >=2 DGPs under shared f; flag failure under shift	No effect or false certainty under shift	Concept shift, differing label noise	CPU <1 core-hour	Explains useful heterogeneity, not method novelty	Drop transfer claims	Independent site validation
H-020	RQ-007 reference ambiguity	Dual estimand reporting distinguishes nonidentification from reference-dependent definition	T2 and dependent ANOVA	Change Q without changing observations	Fixed Q family, no causal claims	ALE alone sufficient	No actionable distinction beyond native ALE	Product-reference ambiguity remains when local effects stable	Same data and truth, Q choices and observed projection	ALE, purified ANOVA, FISC native and matched target	Copula pure pair, nonperiodic, singular support	Reference sensitivity, matched target errors	Separate known target changes from estimation errors in 2 DGPs; explicit counterexamples	Misleading conflation or no new utility	Reference estimation, dependent projection ambiguity	CPU <1 core-hour	Benchmark/reporting contribution candidate	Use established estimand only	Dependent ANOVA full-text review
H-021	RQ-001 spectral challenger	Reference-aware information penalty improves bias-variance tradeoff of mixed spline/Fourier basis under small n	T5 SVD filter	Shrink weakly observed basis directions selectively	True target aligned with stable directions in some regimes	Tuned ridge/ARD already sufficient	No matched budget gain	Gain on stable targets, loses when truth lies in weak modes	Same span normalized, nested CV, varied spectrum/noise/correlation	Plain ridge, group lasso, ARD, Fourier/spline, MLP/Bloch if available	Periodic, localized, mixed, adversarial weak-direction synthetic	RMSE, pair amplitude error, cost	>=10% reference error reduction in 2 regimes at <=5% observed RMSE degradation versus strongest matched baseline	No gain or systematic weak-direction harm	Scaling, regularization tuning, budget and teacher alignment	CPU <3 core-hours	Conditional inductive bias insight	Keep simple ridge; no method contribution	Learned frequency comparison
H-022	RQ-001 spectral and capacity	Spectral support alignment rather than quantum origin explains head performance under fixed scalar latent	T5 finite Fourier and bias-variance	Target frequency matches basis and optimizer	Fixed latent, matched params and time separately	Bloch geometry aids optimization beyond spectrum	No systematic performance difference after alignment	Fourier wins periodic, local spline/MLP wins nonperiodic; no universal ordering	Multiple random Bloch teachers with controlled energy strata; low/high/nonperiodic targets	Matched ridge Fourier, spline, MLP, reconstructed Bloch, QNode if possible	P3 heads extended seeds and teachers	Signal RMSE, spectral error, time	Replicate conditional alignment and report failures; challenger useful only if IWMB beats strong control	Benefit explained by tuning/time or fails multiple teachers	Training compute, teacher complexity, input distribution	CPU <3 core-hours	Mechanistic spectral control	Abandon quantum-origin claim	Nonlinear learned latent


<!-- 07_hypotheses/P52_HYPOTHESES.tsv -->
ID	Research question	Hypothesis	Theory	Mechanism	Assumptions	Alternative	Null	Prediction	Setup	Controls	Dataset	Metrics	Support gate	Falsifier	Confounders	Resources	If supported	If rejected	Follow-up
H-026	RQ-007	Understating structural smoothness bounds yields false certificates	P52 support LP	Wrong class excludes true function	Known sigma, grid, signed contrast	Conservative intervals abstain	No systematic false resolution	Wrong L fails coverage	Stress L .15 vs 1/2	same-estimand exact LP	synthetic grid	coverage, wrong rate	Replicate on multiple smooth teachers	No failure under class misspecification	truth and noise scale	CPU	Report class sensitivity	Keep known assumptions	H024 rejected advancement; scoped evidence
H-027	RQ-007	Optimizing worst-case radius need not maximize threshold decision utility	Affine support function	Decision depends on center and boundary	Known symmetric class and Gaussian noise	Radius optimization dominates utility	No gain beyond nearest affine	Smaller interval may not resolve more	Round2 cutting-plane vs nearest	same-class bias bound and LP	synthetic grid	width, correct	+5pp vs strong control in 2 regimes	No utility gain	solver convergence, small n reps	CPU	Study decision-specific objective	No method advancement	Scoped evidence; classical overlap
H-028	RQ-007	Misspecified alternative bank limits discrimination acquisition	two-world separation	Wrong gate directs acquisition to irrelevant cells	Fixed feasible pool, known sigma	Robust bank generalizes	No mismatch effect	held-out gate regret vs exact oracle	paired pool costs and gates	mean, robust, exact knapsack	synthetic pool	conditional Bayes error	replicate on distinct alternative banks	No regret	oracle not deployable	CPU	Bound mismatch regret	Reject method claim	Scoped evidence only


<!-- 07_hypotheses/P53_HYPOTHESES.tsv -->
ID	Question	Hypothesis	Theory	Mechanism	Assumptions	Alternative	Null	Prediction	Setup	Controls	Dataset	Metrics	Support gate	Falsifier	Confounders	Resources	If supported	If rejected	Follow-up
H-029	RQ-013	Probability pair contrast changes sign while logit pair and ordinal ranks stay fixed under prior shift	Odds correction + sigmoid identity	Curvature shifts	Known label shift, fixed Q, binary additive logit	Structure itself changes	No sign change	Opposite risk sign across target prevalence	Exact 2x2 sweep	logit contrast and target mass check	Synthetic	Contrast, sign	Two opposite signs and constant logit	No change or assumptions broken	Changing Q, concept shift	CPU	Validity control	Revise estimand	Scoped supported, known prior art
H-030	RQ-013	Balanced weight offset restores posterior and risk contrast better than raw weights but not necessarily unweighted	Population weighted BCE	Intercept correction	Known class weights and prior shift	Regularization changes slopes	Offset no gain	Better RMSE vs raw	360 paired synthetic datasets	unweighted and restricted additive	Synthetic binary grids	posterior, contrast error	Compare at same sample/target	No consistent gain or worse vs unweighted	Finite ridge, sample imbalance	CPU	Control only	No new method	Scoped diagnostic, not exact focal correction
H-031	RQ-014	Affine augmentation effect under L2 logistic equals change of raw-space penalty	SVD and minimum norm	Anisotropic ridge	full row rank J/free intercept	Feature information added	No equivalence	Same predictions to 1e-7	5 P1 dev splits	Raw C1, raw tuned, orthogonal rotation	ILPD dev	prediction difference, AUC/Brier	max discrepancy <1e-7	Numerical mismatch	Nonlinear pipeline omitted	CPU	Known mechanism, no novelty	Audit code	Supported, control
H-032	RQ-012	Strict ordinal cancellation detects nonremovable interactions missed by sign reversal; split witness increases power over simultaneous order tests	Farkas + conditional IUT	Select sparse contradiction then test independent data	Independent binomial fixed cells, strictly increasing link	Generic Holm or likelihood control suffices	No power gain at controlled null	Cycle rejected without sign reversal	1920 + 960 new posthoc grids	Holm LP, qualitative, universal e-test, known-link LRT different null	Synthetic grid	Rejection rates, witness size	>=10pp in >=2 regimes plus direct prior-art clearance	Power vanishes or direct method matches	Small reps, high n/cell, ties, design	CPU	Conditional candidate only	Use as control	Empirical gate vs implemented controls, novelty pending
H-033	RQ-012	Maximin discovery witness improves split power	Bottleneck threshold graph	Choose strongest weakest edge	Same split, exact certificate	Average cost adequate	No consistent improvement	Higher power on 5x5	960 posthoc new grids	Original split and Holm	Synthetic	Power, size	Consistent gain at same error	Worse in at least one key regime	Discovery noise, multiple witnesses	CPU	Continue if replicated	Reject variant	Rejected as improvement, 5x5 weak cycle power lower


<!-- 07_hypotheses/P54_HYPOTHESES.tsv -->
ID	Question	Hypothesis	Theory	Mechanism	Assumptions	Alternative	Null	Prediction	Setup	Controls	Dataset	Metrics	Support gate	Falsifier	Confounders	Resources	If supported	If rejected	Follow-up
H-034	RQ-014	Tie-only nonadditivity may be untestable uniformly	Closure and continuity	Additive strict refinements	Finite independent binomial fixed cells	Positive separation	Null closure	No power above alpha on tie-only example	Proof and 2x2 example	Exact strict versus relaxed cone	Synthetic	Power bound	Proof	Alternative outside closure	Numerical ties	CPU	Report limitation	Revise	Supported mathematically; known principles
H-035	RQ-014	Full-data test improves SOWT sample efficiency	Union-null IUT	No split	Fixed cells independent labels	Holm/cross equivalent	No advantage	>=10pp two plausible regimes	1440 datasets	Holm cross fixed bank	Synthetic	Power/type I	N<=2048 gate	Fails criterion	Missing cells	CPU	Advance only with novelty	Control	Not supported gate
H-036	RQ-014	Shared context signs enable evidence pooling	CMH convolution	Conditioned margins	Independent contexts fixed focal pair	Sparse localized effects	No gain	Increased replicated cycle power	216 replay +480 fresh	Strat Holm/Fisher and marginal	Synthetic	Power	Same-null gain at realistic N	Weak/rare failure	Context selection	CPU	Control unless novelty	Reject general claim	Scoped supported; no advancement
H-037	RQ-014	Marginal pooling misleads conditional inference	Simpson construction	Mixture weights	Conditional teacher additive	Marginal and conditional coincide	No divergence	Marginal nonadditive conditional additive	480 fresh subset	Exact stratified	Synthetic	Rejection	Conditional null safe	No divergence	Estimand mismatch	CPU	Validity control	Revisit	Supported counterexample
H-038	RQ-014	Tree models can have nonremovable fitted surfaces	Gordan witness	Nonlinear tree partitions	Fixed query grid, exact scores	Removable surfaces	No witness	Tree witness logistic none	15 fits 225 audits	Logistic RF HGB	ILPD dev	Witness rate	Rational witness	No valid witness	Support/tolerance	CPU	Audit only	Revise	Scoped supported, not population inference


<!-- 07_hypotheses/P55R2_HYPOTHESES.tsv -->
ID	Question	Hypothesis	Theory	Mechanism	Assumptions	Alternative	Null	Prediction	Setup	Controls	Dataset	Metrics	Support gate	Falsifier	Confounders	Resources	If supported	If rejected	Follow-up
H-044	RQ-017	Raw averaging fails gauge-equivalent copy	Positive homogeneous ReLU	Parameter scale/permutation	Shallow ReLU	Canonical matching	Raw invariant	RMSE increases with envelope	5 seeds each dataset	Canonical and source copy	Digits/synthetic	RMSE	Sanity check	No degradation	Permutation already at envelope1	CPU	Retain audit	Debug	Supported scoped
H-045	RQ-017	Local match and ridge improves ensemble fidelity	Pair squared functional error	Contribution-aware Hungarian	Shared calibration and width	Canonical/activation ridge	<15% improvement	>=15% both datasets envelopes1/64	Prospective protocol	Canonical/activation/source/random ridge	Digits/synthetic	Centered logit RMSE and accuracy	15% and accuracy guard	Either data fails	Small model and fixed alpha	CPU	Direct prior art replication	No advance	Failed gate
H-046	RQ-017	Local error objective need not optimize global error	Cross residual covariance	Cancellation	Two opposite contributions	Global distillation	Pair objective equals global	Exact cancellation	Analytic construction	Global objective	Scalar toy	Squared error	Exact counterexample	Equality universally	Degenerate zero function	CPU	Retain limitation	Revise	Supported mathematical control
H-047	RQ-018	Calibration support shift harms ensemble approximation	Empirical objective vs target distribution	Coverage loss	Fixed budget	Random half calibration	No deterioration	Biased RMSE higher	Posthoc corrected split	Matched random half	Digits/synthetic	RMSE	Exploratory only	No degradation	Feature selection and support	CPU	Replicate on larger data	Defer	Scoped observed; not confirmatory
H-048	RQ-017	Nonlinear distillation may remove alignment advantage	Direct global loss	Joint fitting	Same width and calibration	LBFGS from multiple initializations	No difference	Variable held-out fidelity	Posthoc 100 iterations	Five initializations	Digits/synthetic	RMSE and accuracy	Exploratory	Local always superior	Optimizer convergence	CPU	Explore only with novel gap	No tuning	Mixed


<!-- 07_hypotheses/P55R3_HYPOTHESES.tsv -->
ID	Question	Hypothesis	Theory	Mechanism	Assumptions	Alternative	Null	Prediction	Setup	Controls	Dataset	Metrics	Support gate	Falsifier	Confounders	Resources	If supported	If rejected	Follow-up
H-049	RQ-019	Low-order matched masks differ in parity identifiability	Walsh orthogonality	Joint support	Independent uniform bits MCAR	Distinct laws	Same TV	Even TV0 odd TV.15	Exact enumeration	Correlated counterexample	Synthetic	TV	Exact	Nonzero even TV	Correlation	CPU	Keep diagnostic	Debug	Supported scoped
H-050	RQ-019	Joint coverage improves full-test regret	Observed coefficient identification	More full rows	Independent bits MCAR	Additive teacher	No improvement	Lower q1 than q0 both signs	12 seeds two N	Poly ridge HGB additive complete	Synthetic	Regret	Both signs N2048	Either sign fails	Row pattern differences	CPU	Keep benchmark	Reject	Supported scoped
H-051	RQ-019	Available moment outperforms ridge	Orthogonal moment	Use partial rows	Independent bits MCAR	Classical ridge	No 15% gain	15% gain vs both ridge controls	Prospective	Polynomial and complete ridge	Synthetic	Regret	15% both signs q1 N2048	Fails either	Finite sample correlations	CPU	Further audit	No advance	Failed gate
H-052	RQ-019	Independent-product necessity fails with redundant bits	Exact marginalization	X1=X2	Binary correlated	No hidden sign	Even TV0	Even TV positive	Exact enumeration	Independent case	Synthetic	TV	Exact	TV0	Degenerate duplicates	CPU	Keep limitation	Debug	Supported scoped
H-053	RQ-019	Real data need not benefit from more full rows	Unknown synergy	Tradeoff partial patterns	Random artificial masks	Universal advantage	Mixed effects	Mixed Brier and accuracy	8 splits each	Same methods balanced counts posthoc	Digits Wine	Brier accuracy	Exploratory no inferential gate	Consistent gains would weaken conjecture	Small samples random groups	CPU	Keep negative	Reassess	Exploratory mixed


<!-- 07_hypotheses/P55R4_HYPOTHESES.tsv -->
ID	Question	Hypothesis	Protocol	Falsifier	Disposition
H-054	RQ-020	Equal OR, spectrum and one-step gain allow distinct 50-step gain	A: 24 LP pairs, gap>.10 >=18	Fewer than18	24/24 supported scoped
H-055	RQ-020	Wang one-step bound remains valid in deterministic special case	A: eta .2 .5 .8 per world	Any violation	144 checks pass
H-056	RQ-020	Frozen NTK predicts 50-step gain better than OR ranking and exp5 MAE	B: +.05 ranking and >=15% MAE reduction both	Either fails	Numeric gate passed; classical and cost unmatched
H-057	RQ-020	Benefit is not entirely random-init contrast	Posthoc trained-only ranks	Advantage vanishes	Exploratory support only
H-058	RQ-020	Cheap residual-aware forecast remains useful in actual plasticity loss under matched stochastic compute	Pending new regime and exact prior-art replication	No equal-cost advantage	Untested





<!-- 07_hypotheses/P55R5_HYPOTHESES.tsv -->
ID	Question	Hypothesis	Falsifier	Disposition
H-059	RQ-020	Longer streams yield below-fresh gain impairment in both regimes	Mean loss of gain <.05 or fewer than 6/8 worse gain and terminal loss	Rejected on both selected regimes
H-060	RQ-020	Frozen minibatch NTK meets matched-time ranking and MAE criteria	Either metric fails in either regime	Rejected: ranking and cost fail
H-061	RQ-020	Matching strength, reliability, expected G1 does not determine expected G100 with additive noise	Fewer than 9/12 gaps >.01 or Monte Carlo discrepancy >4 SE	Supported scoped 9/12, no MC violations
H-062	RQ-020	Near-inactive units alone indicate below-fresh impairment	High inactive proxy alongside better-than-fresh terminal loss/gain	Counterexample at aggregate level, descriptive only


<!-- 07_hypotheses/P55_HYPOTHESES.tsv -->
ID	Question	Hypothesis	Theory	Mechanism	Assumptions	Alternative	Null	Prediction	Setup	Controls	Dataset	Metrics	Support gate	Falsifier	Confounders	Resources	If supported	If rejected	Follow-up
H-039	RQ-015	Shortcut cloning changes RF shifted risk	Hypergeometric feature inclusion	Multiplicity increases candidate exposure	Uniform m-subsets; split proxy only	All features	No risk change	Shift BA declines	12 seed plan reduced 6	Full RF/dedup	Synthetic	BA	mechanism exploratory	No shift decline	RNG and training effects	CPU	Benchmark review	Reject universal claim	Supported scoped pilot
H-040	RQ-015	Group-balanced forest improves over controls	Group sampling	One representative per group	Correlation clusters valid	Full RF/representative/mean	No improvement	>5pp two regimes	Reduced A pilot	Matched tree budgets	Synthetic	paired BA	original gate not run	Loses to full RF	Cluster ambiguity/RNG	CPU	Replicate	Reject	Fails exploratory
H-041	RQ-015	High correlation does not justify collapse	Difference signal	Residual contains label signal	Gaussian paired features	Ridge/full RF	No loss from collapse	Near chance collapsed	6 seeds	Full RF/ridge	Synthetic	BA	descriptive	No difference	Finite capacity	CPU	Retain counterexample	Reassess	Supported scoped
H-042	RQ-016	Estimated minimax improves worst contrast RMSE	Convex allocation	Balance target variances	Independent vector observations and strata	Pooled Neyman	No gain	15% reduction	4 regimes x2 budgets x200	Neyman/proportional/oracle	Synthetic	worst RMSE	both budgets two regimes	Fails threshold	Pilot cost/no actual model pairs	CPU	Novelty audit	Stop standalone	Fails gate
H-043	RQ-016	Pilot overhead can erase allocation gains	Variance decomposition	Budget lost to independent pilot	Fixed total cost	All-budget proportional/equal	Pilot free	Some gains vanish	Posthoc fresh control	All budget	Synthetic	RMSE/exact variance	exploratory	Dominates all controls	Different random seeds	CPU	Budget benchmark	Reassess	Supported scoped


<!-- 07_hypotheses/P5_PIVOT_HYPOTHESES.tsv -->
ID	Research question	Hypothesis	Theory	Mechanism	Assumptions	Alternative	Null	Prediction	Setup	Controls	Dataset	Metrics	Support gate	Falsifier	Confounders	Resources	If supported	If rejected	Follow-up
H-023	RQ-007 reference support	Within-class information can miss between-class reference ambiguity	P5 coupling bound	Hidden gated interactions on rare regions	P/Q explicit; smooth bounded variants future	Wide model-class intervals already handle it	No extra explanatory value beyond overlap metrics	Near-zero F width can coexist with true effect error	Paired worlds smooth and discontinuous; vary overlap, n, dimension	Density ratio, ALE, partial ID, optimal recovery, exact F	Gaussian/coplanar manifold synthetic	Coverage, false negligible, risk coverage	Replicate in >=2 smooth bounded DGPs and compare strong controls	Disappears with realistic smoothness bounds or known methods fully solve	Q choice, tail rarity, misspecification	CPU scoped	Develop limited support-aware reporting	Use known overlap diagnostics only	Novelty full-text audit
H-024	RQ-007 model approximation	Joint approximation and estimation envelopes can improve honest structural decisions at controlled error	P5 triangle and bias bounds	Separate dictionary bias from coefficient noise	Explicit credible approximation envelope, fixed Q	Classical partial identification suffices	No utility gain beyond best standard method	Lower false-negligible rates without universal abstention	Independent dictionary fit; controlled smoothness and overlap; oracle envelope first	Partial ID, honest bands, profile, robust bootstrap, conformal only matched estimand	Synthetic known ground truth	Coverage, width, correct resolved, worst-case error	Matched coverage utility +5pp across >=2 regimes and meaningful non-oracle envelope	Only oracle bounds or all abstain or novelty overlap	Misspecified smoothness, validation target, tuning	CPU capped after P5 pivot	Candidate extension only after novelty review	Report negative result	No protected holdout
H-025	RQ-007 information acquisition	Acquisition targeting between-class disagreement can resolve hidden reference effects more efficiently than within-class OED	P5 two-world no-hit bound	Sample feasible disagreement regions rather than dominant covariance direction	Explicit alternative class, feasible pool, fixed budget	T-optimal discrimination/active learning already sufficient	No advantage over strong discrimination design	Improves structural utility at equal cost only when disagreement accessible	Pool mixtures, smooth gates, matched costs, finite hypotheses and continuous alternatives	T-optimal, active disagreement, target-A/D, random	Synthetic feasible pools	Correct resolved, cost, coverage, regret	Beat strong T-optimal/active controls in >=2 regimes without oracle	Oracle-only or off-support sample required or standard equivalent	Pool feasibility and labels, adaptive stopping inference	CPU capped	Investigate robust experimental design	Keep OED controls only	Assess sequential inference separately


<!-- 07_hypotheses/SEED_HYPOTHESES.md -->
# Seed hypotheses, untested, not exhaustive P4
H-001 (RQ-001/F-001): exact single-qubit Bloch surrogate matches output/gradient; compare same gate order and weights float64 tol 1e-8, investigate floating point/optimizer differences; EXP-003. Not multi-qubit claim.
H-002 (RQ-002/F-013): nonlinear scalar head creates interactions even if pre-head additive; compare linear/Fourier/PQC and synthetic main vs interaction; test component recovery/false discovery; alternative KAN already learned all effects; EXP-005.
H-003 (RQ-003/F-002–004): corrected weights/checkpoint changes minority trade-off; paired factorial dev split; BA/spec/AUROC/Brier, control rows and seed; no expected direction; EXP-002/004.
H-004 (RQ-004/F-005/013): reference-constrained additive+interaction residual improves recovery in small n; compare EBM/purified additive/matched KAN/MLP, reference sensitivity; reject if advantage disappears matched or not replicated; EXP-005.
H-005 (RQ-005/F-005): LDA and scalar bottleneck may obscure feature-level interpretation; compare raw-only/transformed-only/both/width, recovery and sensitivity; alternative compression regularization. All provisional; 20-field registration and novelty check in P4, no confirmatory claim.

P0: H-001–005 remain untested. No inference from smoke tests on the hypotheses.

P1: H001 supported for mathematical reconstructed circuit (not historical QNode); H003 supported for operating-point change in MLP surrogate only; H002/H004/H005 remain untested. H006 candidate: finite-bandwidth Fourier head can reproduce or challenge periodic quantum head under matched latent representation; H007 candidate: class weighting and calibration decoupling improves tradeoff versus extreme ENS. Both provisional, novelty unassessed.

P2: H001/H006 known prior art, retain controls; H002 ground truth composition demonstrable, learned model mechanism untested; H003 retained validity control; H004 direct overlap, need matched purification/GAMI/EBM controls; H005 remains untested, need dimension reduction and ridge-function literature; H007 analytic offset pilot supports probability recovery vs weighted raw only, not advantage vs unweighted. H008 provisional: predictive error under correlated observed data can diverge from product-reference structure error; compare same DGP across matched correlation/seeds/sample sizes and alternative references, reject if disappears or no generalization. No novelty cleared.

P3: H001/H006 supported for reconstructed fixed scalar circuit Fourier equivalence and classical controls; no historical QNode or novelty; H002 composition identity known, trained full model attribution still pending; H003/H007 validity controls inherited; H004 no consistent benefit of simple reference-centering, full purified/GAMI still pending; H005 supported for fixed linear width restriction, counterexample rank1 benefits, nonlinear encoder untested; H008 replicated on matched draws and two independent references, scoped to observed vs reference distribution. H009 candidate: residualized interaction information can diagnose ambiguity and permit calibrated abstention/intervals under dependence; compare Rashomon/FISC, concurvity diagnostics, bootstrap and profile uncertainty, reject if no coverage/utility beyond controls. H010 candidate: explicit knowledge or additional coverage of low-density directions can improve structural recovery; quantify tradeoff with assumptions and data cost, reject if oracle-only or no real-world feasible version. No novelty cleared.

P4: H001–010 unchanged as historical scoped statuses. H011–022 are new preregistered exploratory hypotheses in P4_HYPOTHESES.tsv (20 fields each). No proposed-method hypothesis confirmed. H012 standard F baseline sanity checked; extension untested. H016 update algebra checked; utility untested.

P5: H011 contrast-specific score improves over global condition (two DGPs) but equivalent to marginal SE/trace, no novelty/orthogonal nuisance test or CI. H012/H013 improve over weak triangle, fail strong profile/coordinate controls; no advancement. H014 misspecification counterexample strongly motivates but no approximation-aware method tested; H015 honest adaptive inference untested. H016 minimax fails advancement vs OED; H017 informed vs random supported in simulated feasible pools; H018 cost-aware block-log/target-D ties, no method advantage. H019/H020 deferred. H021 IWMB and directional challenger fail matched-span controls, weak-direction mechanism supported. H022 unchanged. H023–025 new provisional pivot hypotheses in P5_PIVOT_HYPOTHESES.tsv (20 fields each). H001–010 historical scopes unchanged. No independent confirmation.


<!-- 08_theory/MATHEMATICAL_INSIGHTS.md -->
# Mathematical insights (not novel claims)
1. Given per-sample loss ℓ_i and weight w_i, current L=(Σℓ_i/B)(Σw_i/B) vs intended L=Σw_iℓ_i/B. Difference is covariance (intended minus current). For same batch labels, weights constant w.r.t. model params; gradient of scalar mean multiplied by mean weight, not instance-specific weighting. Correct reduction must explicitly return vector (cell28 currently mean else sum).
2. A single qubit pure-state circuit is exactly represented by Bloch vector r initialized (0,0,1); each unitary acts as a real 3×3 rotation, Z expectation r_z. Exact differentiable classical computation O(gates). Verify gate order and forward/gradients in float64; candidate tolerance 1e-8; no claim about multi-qubit or hardware advantage.
3. z=KAN(T(x)), g(z)=a qθ(z)+b (logit). ∂ij g(z(x))=g''(z)∂i z∂j z + g'(z)∂ij z. If raw inputs x, T preprocessing is included in z, so second term is not solely KAN. Composition can introduce mixed derivatives even if z additive. No unique functional interaction decomposition from Hessian alone. Need reference distribution, ground truth and ANOVA purification controls. Prior chat F-006 alias F-013. Identity known; novelty must be established separately.

P1: RX(b2)RX(b1)RX(z)=RX(z+b1+b2); gradient wrt b1 equals b2, one flat direction. 14 feature RX gates, each Bloch rotation entries affine in sin(z), cos(z), so expectation is trigonometric polynomial of degree ≤14; affine readout preserves this bound, sigmoid generally does not. No novelty assertion. Numerical evidence P1-CIRCUIT-001.

P2: product-grid ANOVA recursion f_S=E_ref[f|x_S]-sum lower terms; reference matters; no causal inference. Weighted BCE population optimum q=w1*eta/(w1*eta+w0*(1-eta)); logit offset recovers eta at ideal optimum, not focal loss general correction. QKAN spectrum size not independent coefficient freedom.

P3: f=x1*x2 vs g=(x1²+x2²)/2, standard bivariate Gaussian rho; E[(f-g)^2]=3(1-rho)^2, KL_n=3n(1-rho)^2/(2sigma²) under equal Gaussian noise and common design. Pinsker equal-prior testing risk >=max(0,(1-sqrt(KL_n/2))/2). Independent reference gap MSE=3; pair energies 1 vs 0. At rho1 same observational law. Conditional design oracle risk Phi(-||delta||/(2sigma)). Scope two simple hypotheses, not arbitrary minimax rate. For x~N(0,I), f=x1²+x2²-2, fixed unit linear z=u^Tx, E[f|z]=(u1²+u2²)(z²-1); Bayes MSE=4-2(u1²+u2²)^2>=2. Nonlinear z=f counterexample. Uniform product ANOVA orthogonality makes total component MSE excluding intercept identical to centered grid prediction MSE. Distinguish functional decomposition uniqueness from recoverability. No new theorem novelty cleared.

P4: see P4_THEORY.md for T1 optimized additive projection; T2 exact Gaussian F region and reference contrast geometry; T3 deterministic bias envelope; T4 acquisition gain; T5 spectral prior. Numerical sanity P4-THEORY-001. No theorem novelty claim.

P5: see P5_THEORY.md for low-rank angular norm enclosures, exact conditional Monte Carlo rank pivot under Gaussian model, two-world hidden interaction no-hit coupling bound, bias envelope decomposition and directional shrinkage. Known mathematical tools, no novelty claim.

P5.2: see P52_THEORY.md for smooth bounded hidden alternatives, two-world testing/CI-width/decision bounds, exact signed grid LP and bias-aware affine support function. Known principles, not claimed novel.

P5.3: P53_THEORY.md — finite ordinal additive feasibility and Farkas cancellation, conditional sample-split IUT, universal likelihood control, exact sigmoid risk contrast sign and prior shift, full-rank affine induced L2 penalty. All known building blocks; scoped deductions and explicit assumptions, not novelty claims.

P5.4: strict ordinal null closure and tie-only indistinguishability, order-union test, context-stratified exact CMH comparison and Simpson adversary; details P54_THEORY.md. Classical principles, no novelty claim.

P55R3: Walsh observation-support characterization, parity-matched masks, two-world minimax regret, exact binomial sign test and correlated counterexample; P55R3_THEORY.md; classical principles.


P55R5: additive noise covariance trace and curvature-weighted trace matching, expected finite-horizon loss ambiguity; classical recurrence; conditional minibatch frozen kernel control. See P55R5_THEORY.md.


<!-- 08_theory/P4_THEORY.md -->
# P4 theory — derivations within stated models, not claimed novel
## T1: optimized additive alias, stronger alternative than P3
Let jointly standard Gaussian X1,X2 have rho in (-1,1), f=X1X2. In L2(P), the centered product f-rho belongs to the second Gaussian chaos. Additive subspace is spanned by Hermite polynomials H_k(X_i) plus constant; E[H_k(X_i)H_l(X_j)]=delta_kl k! rho^k for distinct i,j (same i gives rho=1). Product minus rho is orthogonal to all degrees except k=2. Let u=X1²-1, v=X2²-1. Cov(f,u)=Cov(f,v)=2rho; Var(u)=Var(v)=2, Cov(u,v)=2rho². The orthogonal projection onto the closed additive span is g*=rho+rho/(1+rho²)(u+v), with residual V=(1-rho²)²/(1+rho²). Equivalently conditional expectations of residual given either variable vanish by Gaussian conditional second moments, directly proving optimality among L2 additive functions. At rho=±1 singular use limits, f is additive on support. For common Gaussian label noise sigma², KL=nV/(2sigma²); Pinsker gives equal-prior testing lower bound max(0,(1-sqrt(KL/2))/2). For independent standard Gaussian reference Q, pair component of f is x1x2, energy 1; g* pair energy 0, and full gap E_Q(f-g*)²=1+rho²+4[rho/(1+rho²)]². Thus difficult observed discrimination can coexist with fixed nonzero structural separation. This is a simple model-specific projection/Le Cam argument; optimal recovery and identification prior art already known. Does not imply causal inference or all interactions impossible. For fixed rho, n→∞ improves discrimination; n(1-|rho|)²/sigma² governs this two-point local asymptotic regime. P3 alternative was unoptimized and gives gap 3(1-rho)².
## T2: geometry of observable vs reference structure
Fixed dictionary phi, coefficients theta, regression Y=Phi theta+eps; choose fixed product reference Q. Center/purify basis to define B_S=E_Q[(Pi_S phi)(Pi_S phi)^T], PSD; energy E_S(theta)=theta^T B_S theta, amplitude a_S=||B_S^{1/2}theta||. Information G=Phi^T Phi (unscaled). Under deterministic design or conditioning on X, eps iid N(0,sigma²), dictionary fixed independently of inference outcomes, full column rank p<n. The exact joint 1-alpha OLS confidence region C: (theta-hat)^T G (theta-hat) <= r²=p*s²*F_{p,n-p}(1-alpha), s²=RSS/(n-p). Known sigma: r²=sigma² chi-square_p. Define D_S=sqrt(lambda_max(G^{-1/2} B_S G^{-1/2})). Triangle inequality gives simultaneous conservative interval [max(0,a_hat-rD_S),a_hat+rD_S] for all predeclared groups from same C. Energy square endpoints valid. For linear contrast c, exact extremes c^T hat ± r sqrt(c^T G^-1 c), witness delta=rG^-1 c/sqrt(c^T G^-1 c). For block norm, exact upper/lower via trust-region max/min with outer numerical certificates; do not call triangle bound sharp. If G singular, use identifiable row-space only, degrees rank; B_S projecting nontrivially on ker(G) makes unbounded upper without extra bounded parameter assumptions. No ridge inverse substitution pretending validity. Whitened reference basis invariance under invertible coefficient transformation (including B and G). If fixed nonrandom dictionary and rank fixed, simultaneous event guarantees no wrong present (>tau)/absent (<tau) declarations for any group under assumptions; undetermined otherwise. This is classical Scheffe/ellipsoid geometry, not itself a novel method. Pair-specific residual Gram G_SS-G_S,-S G_-S,-S^-1 G_-S,S captures information after all nuisance directions; equal global condition numbers can mask differing pair precision.
## T3: approximate model / bias caveat
If conditional mean f*=phi^T theta0+b, with fixed deterministic ||b(X_train)||_2 <= B, then OLS coefficient bias G^-1 Phi^T b and contrast bias <= B sqrt(c^T G^-1 c). For reference norm add a *separate* bound ||Pi_S b||_Q <= delta_S. Known sigma joint noise radius + B by triangle yields conservative target amplitude interval enlarged by delta_S. Unknown sigma residual estimate under misspecification not justified by exact central F; use known bound/calibration independent or report sensitivity only. A data-estimated training residual bound cannot automatically certify out-of-support discrepancy. This is a possible extension, not verified adaptive confidence.
## T4: acquiring structural information
Given positive definite G and a candidate feature row v, rank-one information update G'=G+vv^T. For a scalar contrast, variance reduction (without sigma²) = (c^T G^-1 v)^2/(1+v^T G^-1 v). For block trace with fixed B_S, gain = v^T G^-1 B_S G^-1 v/(1+v^T G^-1 v). Derived by Sherman–Morrison. Worst block spectral radius after each update is alternative minimax criterion; no submodularity/greedy optimality assumed. c-optimal, A-optimal and goal-oriented OED already cover these primitives. Candidate differentiator only cost-aware multi-group decision utility vs optimized controls. Covariate-only fixed-size selection independent of labels preserves conditional inference if conditional model correct. Outcome-dependent stopping or selection breaks naive fixed-design inference; use independent inference or valid sequential methods. No synthetic counterfactual labels generated for real patients.
## T5: spectral model identifiability and trainability
Use product-reference normalized fixed basis functions (splines/Fourier), A design, Gram G; spectral filter from SVD of A, f_hat=A_ref V diag(s/(s²+lambda)) U^T y. Bias/variance known. Proposal: penalize weakly observed *reference* directions more, not claim information is created; show predictive vs structural risk at equal complexity. In correct orthonormal reference linear model noise variance along direction scales sigma²/s², but shrinkage bias depends on true coefficient. Hence prior/sparsity may help and cannot uniformly dominate. Fourier degree <=14 of reconstructed historical head already verified P3, not universal spectral advantage.


<!-- 08_theory/P52_THEORY.md -->
# P5.2 theory (scoped derivations; no novelty claim)
Let Q be product standard Gaussian or product Uniform[-1,1], P share marginals with dependent x1,x2 (Gaussian correlation rho or mixture with mass rho on x2=x1 and otherwise independent), x3,x4 independent of each other and first pair. Set b_a(d)=exp(-.25/(d²-a²)) for |d|>a, zero otherwise; a=.7. It is C-infinity on R, bounded by 1, all derivatives at boundary zero. h(x)=tanh(x3)tanh(x4)/E_Q[tanh(X3)^2], centered and unit L2(Q). q=E_Q b_a(x1-x2)>0. f0=.2 tanh(x1); f1=f0+.5 b_a h/q; both smooth bounded (|f1|<=.2+.5/(q E tanh²)). Pi34(f1-f0)=.5h, amplitude and signed coefficient .5. The two worlds have identical observations when no sample hits A={|x1-x2|>a}; p=P(A)=2Phi(-a/sqrt(2(1-rho))) Gaussian or (1-rho)(2-a)^2/4 uniform mixture. TV<=1-(1-p)^n by shared covariates and noise; equal-prior Bayes error >=.5(1-p)^n. If a CI for the same signed coefficient has coverage >=1-alpha in each world, under P0 probability it contains both 0 and .5 is >=max(0,(1-p)^n-2alpha), hence expected width >=.5 times that bound. Proof: P0(.5 in CI)>=P1(.5 in CI)-TV, use union bound with P0(0 in CI). Likewise if decision D0 declares negligible and D1 present with wrong-declaration probability <=alpha in each world, P0(D0), P1(D1)<=alpha+TV (capped at 1), because the same declaration is wrong in the other world. These are two-world finite-sample statements, no novelty asserted; no causal inference. At gaussian rho .99 n256 lower error .4999 (rounded); necessarily wide intervals or abstention for honest simultaneous worlds. A known smoothness constant small enough to exclude f1 changes the class and may evade this specific bound; smoothness alone without a bound does not.

Finite-grid signed reference contrast: Q uniform on 7x7 grid, c_j=x1_j*x2_j/(49 sqrt(E_Q[(X1 X2)^2])), target theta=c'f. Orthogonal to additive terms on Q, signed projection onto one unit-norm interaction direction, NOT entire interaction norm. Observed distinct cells O with counts N, mean y, independent errors sigma²/N. F_L={f: |f_j|<=1, |f_i-f_j|<=L/3 on adjacent cells}. This is exactly grid l1-Lipschitz by shortest paths, not continuous-domain certificate. Under known sigma and class, simultaneous Bonferroni cell boxes yield confidence polytope; min/max c'f by LP are sharp conditional on this polytope, not minimax CI over all procedures. McShane propagation bounds each coordinate but optimizing signs independently may not be simultaneously feasible. For any covariate-only w, estimator w'y, exact worst-case bias B(w)=max_{f in F_L}(c-A'w)'f (symmetric class), standard error s=sigma sqrt(sum w_i²/N_i). Interval w'y ±[B(w)+z_.975 s] honest >=95% conditional on counts if class and noise hold. Folded normal radius solves Phi((r-B)/s)-Phi((-r-B)/s)=.95; valid by monotonicity in |bias|. Box class B=||c-A'w||1, Pareto frontier w_i=sign(c_i) min(|c_i|, t N_i) by constrained weighted quadratic minimization; scalar numerical search implemented, no global optimizer certification. L class: cutting plane on constraints b>=(c-A'w)'f for extreme f; master SLSQP and exact support LP at each candidate. Valid radius from evaluated feasible weights, regardless convergence; floating point LP tolerance not formal interval arithmetic. Exact support LP classical optimal recovery; nearest/box recalibrated weights use same bias class. Minimum radius across fixed candidate weights can be chosen using X alone; audit replay uses rounded null-row widths (identical in exact arithmetic), one decision per design. Wrong L can break guarantee; infeasible box+class returns trivial range. Known noise, bound, L are simulation assumptions, not estimable guarantees from unsupported data.

Acquisition: two fixed known mean worlds, independent Gaussian noise sigma; given selected covariates, Bayes error Phi(-sqrt(sum_i (f1(x_i)-f0(x_i))²)/(2 sigma)). No actual label-based classifier or parameter estimation; known-alternative oracle discrimination objective. Integer cost budget16 exact 0/1 knapsack maximizes separation for each alternative separately; upper benchmark not deployable without true alternative. Robust bank uses two nested gates, held-out one-sided third gate challenges class misspecification. Strong overlap with classical T/robust design. No pool hits -> error .5 for all policies.


<!-- 08_theory/P53_THEORY.md -->
# P5.3 theory — known principles, scoped deductions, no novelty clearance
## Ordinal structural estimand
Finite factorial grid with conditional means p_ij. Null: exists a strictly increasing map h and real a_i,b_j such that p_ij=h(a_i+b_j). For distinct probabilities, equivalent to feasibility of A beta >= 1, where each row of A is the difference of additive one-hot vectors for an ordered pair p_high>p_low. Arbitrary finite positive gaps can be scaled to margin 1; strictly increasing interpolation exists on the finite scores. For exact ties impose equality of additive scores; numerical oracle uses 1e-12 tie tolerance. Noisy tests use only strict comparisons, so they may fail to detect contradictions requiring equality; no acceptance claim.
Farkas/Gordan theorem: if lambda>=0, sum lambda=1, A^T lambda=0, all asserted strict orders cannot hold in any additive index. A basic feasible solution uses at most rank(A)+1 nonzero rows; on m x m grid rank(A)<=2(m-1), thus at most 2m-1 strict comparisons. Rational reconstruction in code is checked exactly, not relying on floating residual. This is a classical cancellation certificate, not a new theorem. For p=.05+.90*[[0,3,4],[1,3.5,8],[6,7,9]]/9, every row and column increases, but p01>p10, p12>p21, p20>p02 imply b1-b0>a1-a0, b2-b1>a2-a1, a2-a0>b2-b0; contradiction. Hence absence of qualitative sign reversal is not sufficient. All strict orders invariant to strictly increasing transformation (not to non-strict isotonic ties). No causal interpretation.
## Split witness test
Select one certificate using only discovery data. Under ordinal null, at least one selected strict order is false. Independent confirmation tests each selected inequality p_hi>p_lo using one-sided conditional Fisher exact test; for independent binomial cells with fixed n, exact valid under p_hi<=p_lo (monotone likelihood ratio). Reject only when all reject at alpha, equivalently max p <= alpha. For any fixed discovery dataset this is intersection-union testing of the witness, so conditional error <=alpha regardless of dependent comparisons. Two-direction split test uses min of two witness p <=alpha/2 by union bound, no assumption of independence between directions. Empty witness p=1. Holm on all directed pairs and LP infeasibility is another valid control. Maximin discovery minimizes worst discovery p over certificates by binary search of sorted prefixes; it cannot create new validity or guarantee better confirmation power. Full data empirical order alone is not valid inference. Tests concern probability order at chosen cells, not arbitrary continuous domains, latent causal structure, nor equality-based alternatives. Conditional type I result assumes independent labels per cell and disjoint independent halves; not valid for correlated/repeated patient responses or learned model predictions treated as iid labels without further theory.
## Exact-order universal likelihood control
Sort row and column effects; every strict additive order is a linear extension of 3x3 grid order after row/column permutations. Enumerate 42 extensions, verify 36 feasible by LP, obtain 1296 distinct orders after permutations. Weak ties can be refined by generic perturbation of scores, and weakly monotone probability vectors on these orders give a conservative closure relaxation containing the null. For each order compute equal-count binomial isotonic MLE via max-min of contiguous block means; maximize likelihood over 1296 cones. Split universal e-value = holdout likelihood at alternative fitted on discovery / maximized holdout null likelihood (or upper bound). Its expectation <=1 under null conditional on discovery because denominator dominates true likelihood, and predictive density normalized. Average two e-values and reject >=20 for alpha=.05. No asymptotic chi-square approximation for this null. Finite float solver and enumeration implementation; no full equality-sensitive test. Complexity grows rapidly beyond 3x3. Known universal inference framework.
## Prior shift
Assume P_target(X|Y)=P_source(X|Y) and both priors interior. logit p_t(x)=logit p_s(x)+logit(pi_t)-logit(pi_s). Fixed reference Q uniform on 2x2; actual target X marginal different and computed explicitly in code. Constant shift cancels from any zero-sum logit contrast and preserves ranks. For additive logit z=b+a*x1+d*x2, let t=b+(a+d)/2, u=(a+d)/2, v=(a-d)/2. Risk interaction p11-p10-p01+p00 = sinh(t)[1/(cosh(t)+cosh(u))-1/(cosh(t)+cosh(v))], using sigmoid(t+s)+sigmoid(t-s)=1+sinh(t)/(cosh(t)+cosh(s)). If a*d>0, sign = -sign(t), and zero at t=0. For a*d<0 sign reverses; a*d=0 gives zero. Fixed logit interaction zero does not imply zero risk interaction. No clinical causal inference. For full logit L=A+I using a specified additive baseline A, risk contrast decomposes exactly C sigmoid(A+delta)+C[sigmoid(A+I+delta)-sigmoid(A+delta)]; split depends on baseline A, not canonical without a prespecified projection. Weighted BCE population offset valid under class-constant weights and correctly optimized posterior, not exact for finite ridge fits or focal loss.
## Affine feature geometry
For standardized raw x row, transformed z=xJ+b with J d x k full row rank, free unpenalized intercept absorbs b. A raw coefficient beta=Jw. Among w realizing beta, min ||w||^2=beta^T(JJ^T)^(-1)beta via pseudoinverse solution. Thus transformed isotropic ridge logistic is exactly a generalized raw-space ridge with same C. SVD J=U diag(s) V^T: use x U diag(s) as minimal equivalent features; xU is orthogonal rotation with raw isotropic penalty. If rank deficient, restrict beta to range(J) and pseudoinverse. Equivalence depends on same data, free intercept, L2 penalty, and affine transforms; nonlinear feature mapping, trees, KAN, quantum head and learned encoders not covered. This is known ridge non-invariance, not a novel architecture.


<!-- 08_theory/P54_THEORY.md -->
# P5.4 mathematical notes (exploratory, not novelty claims)
## A. Null closure and ties
For finite distinct feature tuples, let O be the strict total orders attainable by additive dummy scores. A generic arbitrarily small perturbation of any additive score preserves strict comparisons and breaks ties (finite union of proper hyperplanes). Therefore any strict-link additive table lies in at least one closed order cone C_o. Conversely every table in C_o is a limit of strictly ordered tables in that cone, each realizable by a strictly increasing interpolating link on the corresponding additive scores. Thus closure(H0) = union C_o (finite union). Example 2x2 [[.2,.2],[.3,.4]] cannot be strict-link additive: first row tie forces equal column contributions, but second row is strict. Yet [[.2,.2+epsilon],[.3,.4]] for 0<epsilon<.1 is realized by scores a=(0,2), b=(0,1). For any finite independent binomial sample sizes, rejection probability is continuous in p; uniform level-alpha on H0 implies level-alpha on its closure. Thus no such test has power above alpha at this tie-only alternative. Rejecting a strict ordinal contradiction is meaningful, non-rejection never proves additivity; exact ties in fitted deterministic surfaces may be audited separately, not inferred from noisy observations. Distinct rows assumption; restrict to feasible observed tuples when cells missing.
## B. Order-union test
On 3x3, enumerate increasing row/col grid extensions and filter by additive strict-score LP; permute row/col labels. Any strict additive order is included since its component orders can be sorted. 1296 orders. Each closed cone has eight adjacent inequalities. For o, exact one-sided Fisher p-values for violations of those eight inequalities; p_o=min(1,8 min p_edge) by Bonferroni. p_union=max_o p_o is valid for union null, no adjustment across cones needed: under H0 at least one cone contains p, so event p_union<=alpha subset p_o<=alpha. Alternative all 36 comparisons per cone, or Bonferroni combine the two methods. Missing cells get p=1, can cause adjacent test loss; all-pair control remains valid. Fixed bank of 2-opposite/3-zero-sum rows, 744 sets (2-row sets represented by repeating one index only for indexing); each contains a false directional claim under null; IUT max p then Bonferroni across bank. Split20 uses a random hypergeometric subsample of independent binomial observations, unconditional on total outcomes split gives independent disjoint sample counts given fixed cell sizes. Cross split tests use Bonferroni. All seven variants valid under fixed design independent binomial labels (numerical solver tolerance); posterior threshold not a frequentist test.
## C. Context-stratified evidence
If p(x,z)=h(sum_j f_j(x_j)+sum_l g_l(z_l)), strictly increasing h, for fixed focal pair x,x' the sign of p(x,z)-p(x',z) is independent of z. Each pairwise null is intersection of inequalities across fixed contexts; under it conditional on success totals in each independent 2x2 table, higher-claimed cell count follows noncentral hypergeometric with odds ratio <=1, stochastically dominated by central hypergeometric. Sum is stochastically dominated by convolution of independent central hypergeometrics; upper-tail p is valid. Use this p for focal additive comparisons in Holm LP or closed order-union. Tests only sufficient to reject full conditional ordinal null; failure to reject does not imply global additivity. Combining Fisher p via chi-square valid under independent strata, conservative for discrete p. No labels used for choosing focal pair or strata, multiplicity across scanned pairs must be controlled separately. CMH/Birch is established prior art; adaptation not new standalone principle. If different contexts have opposing comparison signs under alternative, evidence may cancel; localized or rare interactions may be missed. No pooling of conditional inference with learned-model audit.
## D. Simpson adversary
With z_i=.1(x1+x2-2), p_low=expit(z_i-4), p_high=expit(z_i+4), define target t_i=.05+.9 cycle_i/9 where cycle=[[0,3,4],[1,3.5,8],[6,7,9]]. Let w_i=(t_i-p_low)/(p_high-p_low), in (0,1). Then P(context=high|x=i)=w_i gives marginal p_i=t_i (nonremovable) while conditional function is exactly additive logistic including context. Marginal rejection is not error about marginal estimand, only if misinterpreted as rejecting conditional null. Fixed conditional strata avoids this conflation. Related Simpson phenomenon known.
## E. Practical limitations
High dimension 6/10 means only 36/72 observed factorial cells and selected contexts; not dense high-dimensional continuous inference. Product-grid counterfactual learned predictions can be implausible despite nearest-neighbor diagnostic; no label-based inference or causal/clinical conclusion. Strictly increasing transform invariance exact for strict signs; implemented tolerance may hide tiny changes. Full order enumeration expensive beyond 3x3; no general efficient solver claim.


<!-- 08_theory/P55R2_THEORY.md -->
# Local functional matching: scoped mathematics
For augmented input x and a shallow ReLU network f(x)=sum_i a_i ReLU(w_i^T x)+b, positive scaling w_i→s_i w_i, a_i→a_i/s_i leaves f unchanged. Permutation is also exact. Canonicalize each nonzero w to unit norm (bias included), with outgoing vector multiplied by original norm. Zero units require explicit treatment; implemented epsilon guard, no general deep-network guarantee. Center logits by subtracting per-example class mean; softmax and argmax invariant. If aligned neuron pairs p,q and centered outputs a,b are merged to r=αp+(1−α)q, define e_ij(x)=((a+b)ReLU(r^T x)−a ReLU(p^T x)−b ReLU(q^T x))/2. Choose α on fixed grid to minimize empirical E||e||², Hungarian on pair costs; refit output via ridge to centered ensemble logits. The pair-cost criterion is a surrogate for global error, since E||sum e_i||²=sum E||e_i||²+2 sum_{i<j}E<e_i,e_j>. Cauchy–Schwarz bounds global squared error by H sum E||e_i||² for H pairs, not equality or optimality. Counterexample: scalar x, two pairs with p=1,q=−1, a=b=1 for first pair and a=b=−1 for second, α=.5. Each residual is ±|x|/2, each has positive local error, global error exactly zero. Thus local loss can penalize perfect global cancellation. Not a novel theorem; no claim of optimal merging, extrapolation or general network gauge canonicalization.


<!-- 08_theory/P55R3_THEORY.md -->
# Observation-order identifiability under MCAR
For independent uniform Rademacher X and Y binary, write p(X)=E[Y|X]=sum_S beta_S chi_S(X), chi_S=product X_j. Assume mask M independent of (X,Y), observed set O(M). Conditional mean is sum_{S subset O} beta_S chi_S(X), by orthogonality and independence. Thus beta_S identifiable in this full model iff pi_S=P(S subset O)>0 (interior parameter space; perturb +/-epsilon in unsupported coefficient). For a test distribution of masks independent of X, only coefficients with positive target support matter; full target requires all. With source pi_S>0, E[Y chi_S | S observed]=beta_S (nonempty S); sample conditional mean has variance <=1/(4K) using (Y-.5)chi_S and K observed count; K random; no guarantee of accuracy in dependent data. Zero-fill polynomial regressors under product design have population Gram diagonal with entries pi_S. This explains why classical ridge is a strong control, not new theory.
For 3 bits, uniform even vs odd masks have P(M_i=1)=1/2, P(M_i=M_j=1)=1/4 and all-observed probabilities 0 vs 1/4. Mixture q has pi_123=q/4. In general even/odd parity mask distributions agree on all proper-subset marginals, with all-observed probability 2^{1-d} on the parity-compatible side and zero on the other. Expected additive observation costs match; row-level costs and pattern frequencies differ. For p_s=.5+s delta chi_123, the two source observed laws coincide under even masks (conditional distributions of Y equal .5). For full test X, mean over worlds of integrated squared regret for any estimator under identical training law equals E[(f-.5)^2]+delta^2 >=delta^2, hence worst-world regret >=delta^2. With .12 X4 term common, same proof around .5+.12 X4. No architecture can identify sign without extra assumptions or paired observations. At q>0 the exact pure-parity test with known magnitude delta=.3 and equal prior sees K~Bin(n,q/4), T~Bin(K,.8) under positive sign, T~Bin(K,.2) under negative, chooses majority with randomized ties. Error E_K[P(T<K/2|K)+.5 P(T=K/2|K)] ; at K=0 error .5. This is a simple-hypothesis oracle, not a practical sign test with unknown teacher. One-sample TV=.6*q/4. Correlated counterexample X1=X2, X3 independent, chi123=X3; even masks allow observing X3 half the time. Exact enumeration TV=.3 under both policies. Thus co-observation necessity is not universal outside independent-product class. Prior statistical matching, marginal problems, Walsh expansion and identifiability overlap; no theorem novelty claim.


<!-- 08_theory/P55R4_THEORY.md -->
# Finite-horizon trainability ambiguity
For L=||Aθ-y||²/2, r=Aθ-y, K=AA^T, full GD yields r_t=(I-ηK)^t r_0. Normalize w_i=(u_i^T r_0)^2/||r_0||². G_t=1-Σw_i(1-ηλ_i)^(2t). OR=||A^T r||²/L=2Σλ_i w_i with reliability=1. G_1=2ηm1-η²m2. Thus same m0,m1,m2 and spectrum imply exact same initial loss (with normalized residual), OR, and G1 but not generally same G_t. For ≥4 distinct eigenvalues a vector v in nullspace of [1;λ;λ²] can change a horizon functional not in its rowspace. Choose strictly positive base weights p and sufficiently small δ with p±δv≥0, preserving moments. Exception: special spectra or horizons where functional lies in rowspace. LP extrema provide maximal gap conditional on grid and moments, not prevalence. Deterministic special case β=λmax, η<1/β: descent lemma gives G1≥η(1−ηβ/2)OR≥η(1−ηβ)OR, so no contradiction with Wang Thm4.6. A minimax absolute error of at least half the matched-pair gap follows for any predictor based only on the matched summary. Classical moment problem/spectral filters; novelty not established.
For scalar nonlinear model on n fixed samples, L=||r||²/(2n), K=JJ^T/n. Freeze J at checkpoint, compute same spectral formula; exact for linearization, approximation for full network. Cost dense J O(nP) memory, K formation O(n²P), eigendecomposition O(n³), not scalable. A 5-step pilot uses actual nonlinear updates, is cheaper here but forecasts using constant geometric decay; no claim against optimized pilot. Nonlinear drift and stochastic noise invalidate exactness. No new optimizer or generalization theorem.


<!-- 08_theory/P55R5_THEORY.md -->
# Additive noise alignment counterexample
For L(theta)=.5 theta^T H theta, stochastic update theta_{t+1}=A theta_t-eta eps_t, A=I-eta H; iid mean-zero eps, covariance C. Then mean A^t theta0, covariance eta^2 sum_{j=0}^{t-1} A^j C (A^j)^T. E L_t=.5 theta0^T A^t H A^t theta0+.5 eta^2 sum_{j=0}^{t-1} tr(H A^j C (A^j)^T). Gradient reliability at theta0 = ||H theta0||^2/(||H theta0||^2+tr C), strength=||H theta0||^2/L0. Equal tr C matches reliability, equal tr(HC) matches expected one-step loss; longer horizons depend on directional noise weighting. For H=diag(a,b,c), a<b<c, choose C1=diag(0,1,0), C2=diag((c-b)/(c-a),0,(b-a)/(c-a)). Both constraints hold exactly; weighted sums at later t generally differ. Numerical control stoch_exact.py. Classical stochastic linear recurrence, not novelty-cleared. Additive independent noise is not generally minibatch SGD noise; no contradiction of one-step theorem.
For fixed J and minibatch index sequence B_t, squared loss residual update r_{t+1}=r_t-eta K[:,B_t] r_t[B_t]/|B_t| with K=JJ^T. Exact for linear model, conditional approximation for nonlinear net. Future batch indices known in screen; not expectation over stochastic draws.


<!-- 08_theory/P55_THEORY.md -->
# Theory (classical identities, not claimed novel)
A: with d distinct columns, one shortcut replaced by k identical columns, D=d-1+k. A uniformly chosen m-subset contains a shortcut with probability 1-C(D-k,m)/C(D,m). This is inclusion probability, not exact tree selection probability (implementations may inspect extra features to find valid splits). For d=10, m=floor(sqrt(D)), k=1 gives 0.3, k=16 gives 1-C(9,5)/C(25,5)≈0.9976. Exact dedup with canonical ordering and same random seeds gives identical input to learner, hence exact predictions under deterministic implementation. Random group representative only has distributional invariance if group membership and independent RNG stream are stable; current implementation couples representative and bootstrap RNG, so pathwise invariance not guaranteed. Approximate replicas are not information-equivalent if independently noisy. Counterexample X1=Z, X2=Z+epsilon E, Y=1(E>0). corr→1 as epsilon→0, yet residual determines Y perfectly; a representative or average loses most information. Hence correlation clustering alone cannot justify sufficiency.
B: for independent draws within H strata, target j mean θ_j=Σw_h μ_hj. Independent main samples after pilot yield conditional unbiasedness and variance Σ w_h² σ_hj²/n_h. Minimize max_j variance subject to Σ n_h=B-pilot, n_h≥1; continuous epigraph convex, integer rounding approximate. For Lagrange weights λ_j≥0, Σ λ_j=1, interior solution n_h ∝ w_h sqrt(Σ λ_j σ_hj²). This is classical multiobjective allocation, not a new estimator. Oracle knows variances; estimated pilot can be noisy/mismatched; normal intervals with tiny n can undercover. Fixed allocation should use full budget, not discard 60 pilot labels. Actual model-pair differences share label constraints; current synthetic independent vector contrasts are a proxy not a complete coherent model-ranking experiment.


<!-- 08_theory/P5_THEORY.md -->
# P5 mathematical notes — no novelty claim
1. Project confidence ellipsoid onto rank-k target coordinates. V=(Phi'Phi)^-1, target block covariance V_S. Group F radius sqrt(k F_{k,n-p}(1-alpha/m))*s gives Bonferroni simultaneous coverage of all m coefficient blocks, hence of norms. For two-dimensional ellipse boundary center+r L u(theta), norm Lipschitz constant <=r||L||op; equally spaced angular grid error <=pi r||L||op / M. Lower=0 if origin inside; otherwise boundary min minus error, max plus error. Classical profile/control, not exact finite grid or high-dimensional algorithm.
2. Joint max pivot: for disjoint fixed blocks, E ~ multivariate t_df(0,V_T); M(E)=max_j ||V_j^-1/2 E_j||/sqrt(k_j F_{k_j,df}(.95)). Under exact Gaussian fixed X, studentized estimate error has same law. 999 independent simulated pivots and actual pivot exchangeable; 950th ordered simulated score covers actual with probability 950/1000 (continuous law). Projection gives norm intervals at least nominal. Conditional on X integrated over simulation RNG; conditional on fixed simulation draws not necessarily exact. Not a replacement for misspecification handling.
3. Hidden signal counterexample: A={|x1-x2|>1}; P Gaussian with corr12=rho, x3/x4 independent and independent of first pair; Q product standard Gaussian. q=Q(A)=2Phi(-1/sqrt2); p=P(A)=2Phi(-1/sqrt(2(1-rho))). f1=f0+I_A x3 x4/q. Integrating under Q yields Pi34(f1-f0)=x3 x4, norm1; f0 has zero pair. Coupling same X and epsilon makes full datasets identical with probability >=(1-p)^n. TV(P0^n,P1^n)<=1-(1-p)^n. For equal priors Bayes error >=(1-p)^n/2. Conditional no hit, the two hypotheses observationally indistinguishable. At rho .99 and n256 ~0.4999999998. Applies to two fixed worlds, not arbitrary smooth or bounded model classes. Conditional mean is not a causal effect.
4. Candidate decomposition for future: write f*=phi'theta+r. A fitted-class confidence interval for ||Pi_S(phi'theta)|| does not bound ||Pi_S f*|| without control of both coefficient bias induced by r on observed P and ||Pi_S r||_Q. Triangle inequality gives amplitude difference <=||Pi_S r||_Q. For sample residual vector r_X, OLS mean bias in block = C_S (Phi'Phi)^-1 Phi' r_X; bounded by ||C_S(Phi'Phi)^-1/2||op ||r_X||. If both envelopes known, enlarge interval by their sum. Known deterministic bounds, not data-driven guarantee. Unknown smoothness/overlap imposes limits; derive realistic envelopes or partial identification, compare prior art before claiming contribution.
5. Directional shrinkage: in orthogonal single direction with observed eigenvalue d and penalty lambda w, expectation of fitted coefficient is d/(d+lambda w)*theta, variance sigma^2 d/[n(d+lambda w)^2] under fixed design. Increasing penalty may reduce variance while increasing structural bias, especially true signal in weak direction. Not novel. C3 controlled comparison supports this mechanism but complex full matrix not identical to single direction formula.


<!-- 09_datasets/REGISTRY.md -->
# Dataset registry
DS-001 ILPD UCI ID225; original Kaggle path /kaggle/input/datasets/vitli22120188/dataset/IndianLiverPatientDataset(ILPD).csv; CSV absent; exact hash, row order, version and exclusion rationale pending. Public UCI may differ, do not assume reproduction. Upstream deleted CSV Nov13; no recovery without provenance. DS-002 synthetic planned only. Other endpoints/cohorts screen rights and comparability P2.

P0 update: UCI DS225 public CC BY 4.0 verified 2026-12-09; no bytes acquired; DS-001 exact Kaggle provenance remains blocked. Toy data for smoke is not DS-002 benchmark.


## P0 data intake update — 2026-12-09
User supplied CSV, preserved byte-for-byte at 09_datasets/raw/IndianLiverPatientDataset(ILPD).csv. P0-DATA-001 executed in existing scoped CPU environment: raw 583 rows, 10 features, labels 416/167 (1/2); 4 A/G missing; 13 duplicate extras (26 rows in duplicate groups), zero feature groups with conflicting labels. Original cell 11: 18 row patterns match 20 indices; hard-coded drop list removes 18 indices (3 positive, 15 negative); matched indices 41 and 69 remain; all dropped indices match patterns. Then 11 duplicate extras removed: 554 rows, labels 403 positive/151 negative. Original preprocessing cells 13,15,17,19 run successfully: 221/222/111 rows, 15 features, finite tensors and disjoint indices; sizes agree with historical cell19. This supports dataset compatibility, not proof of identical historical bytes or exact splits; no historical hash/index fingerprint available. Exclusion rationale and chronology still unresolved. No training, no new test metric, no P1 formal start. Raw file user-supplied; preserve locally; do not publish without provenance/rights verification.

P1: raw IDs retained, 570 exact feature groups without conflicts; 111 historical test held out, 443 common dev; train 332 or 348 with extras, val111. See audit.json, splits.csv. Patient independence unknown; no external test.

P2 DS-002 synthetic benchmark implemented, see synthetic/BENCHMARK_SPEC_V1.md, run_p2.py and split_hashes.csv. Independent test not generated. DS-003 WDBC bundled sklearn, UCI #17 CC BY 4.0 attribution to Wolberg et al., 569x30, 212 malignant; 455 development/114 reserve, exact bytes hashes in wdbc_meta.json; no clinical endpoint transfer. DS-004 BUPA UCI #60 rejected for disease classification (selector is partition). No new ILPD processing.

P3 DS-002 extension: matched copula sweep, 5 tasks including pure pair/triple, 5 seeds, 3 n, 4 rho, 2 independent product references. Additional Gaussian alias, fixed scalar head, fixed projection simulations; all development. DS-001 ILPD P1 include_excluded splits reused only; no new holdout predictions. No WDBC reserve access.

P5.2 synthetic development only: two 4D smooth bounded paired-world DGPs; 7x7 finite uniform Q signed contrast; 512 candidate Gaussian pools. All seed-generated, no new external data or protected evaluation.

P5.3 new synthetic independent binomial 3x3/5x5 factorial grids (counts, teachers, seeds in scripts; no reserved confirmation), binary 2x2 label-shift synthetic with actual target mass and fixed Q. ILPD prior dev memberships only; no new external dataset.

P5.4 synthetic factorial 3x3 and selected 6/10-dimensional contexts, uneven/missing labels, fresh two-context Simpson mixture; generated by seeds in P54/run.py and round2.py, counts/truth saved. ILPD same P1 development splits; no protected holdout access for model fitting/evaluation.

P55 DS-005 synthetic shortcut clone and correlated residual worlds, 6 seeds, plus bundled sklearn digits binary 0–4 vs 5–9 development (3 splits, artificial feature duplication); DS-006 synthetic 8-stratum 4-target vector contrasts (not actual model pairs). No independent confirmation generated; no protected test reuse.


P55R4 synthetic nonlinear teacher shifts and sklearn Digits binary regression permuted inputs, development only, seeds 10000–10007; per-seed fixed probe 64, disjoint Digits history IDs recorded. Not original SCR/P-MNIST; no protected holdouts.


P55R5 development only: sklearn Digits binary regression, 128 probe IDs separated from history pool per seed, generated deterministic by code; synthetic nonlinear teachers; additive Gaussian quadratic simulation. No protected ILPD/WDBC/P7 data used. No independent neural generalization evaluation.


<!-- 11_methods/P4_METHOD_PORTFOLIO.md -->
# P4 proposed designs (all provisional; labels are working names, not claimed published novelty)
Shared: f* is conditional mean (classification: predeclared link or probability, not interchangeable); Q fixed before training, product ANOVA orthogonal projections Pi_S. No causal interpretation. Develop only on fresh development synthetic seeds; keep P1 historical test and WDBC reserve inaccessible. Feature dictionaries learned only in training stage; inference stage disjoint. Compare same estimand, same data and resource; FISC native score reported separately from matched ANOVA analog. Every proposal has strong prior art; reject if standard method does equally well. Theory in 08_theory/P4_THEORY.md.

## M-017 — Reference-Contrast Structural Certificates (RCSC; selected Track A)
Input: training X,y, prespecified reference Q, dictionary phi (centered main splines or orthogonal polynomials and tensor pairs, fixed basis initially), alpha=.05, practical amplitude tau=.10 for standardized target. Fit full OLS on inference fold, not penalized estimate masquerading as unbiased; p<n and full rank or row-space report. Fit optional predictive model separately. Compute B_S on analytic Q or fixed quadrature; do not reuse evaluation targets to choose Q. Compute confidence ellipsoid via T2, block amplitude bounds L_S,U_S. Optional refine via trust-region max/min and certify numerical residual; upper maximization not convex minimization. Return prediction, fitted surface, bounds and decisions present if L>tau, negligible if U<tau, otherwise undetermined. Return a witness pair of observationally close alternative functions for large D_S; witness contrast extremizer exact for linear contrast. For near-null basis with weak directions report wide intervals rather than truncate silently. A learned dictionary extension uses training-only training basis plus independent inference; inference is for best-in-class only unless approximation bound justified. Known noise bias envelope T3 for misspecified synthetic tests. Complexity dense QR O(np²), factorization O(p³), group eigensystems naive O(g p³) but low-rank B_S=A_S^T A_S gives O(p² k+k³) per group rank k after factoring G. Avoid tensor blowup via p budget; no high-dimensional guarantee.
Baseline: ordinary partial F/Bonferroni, Scheffe ellipsoid (exactly equivalent to basic version), bootstrap refit, profile likelihood, ridge/bootstrap, FISC mask + native score and same target range, AISTATS sampler if available, ALE only native support target. Key hypothesis H011–H015. Differentiator required: useful tighter certified block range and localized witness/abstention or explicit approximation-aware reliability at controlled error, not merely renaming classical ellipsoid. Failure: identical baseline utility at matched coverage, undercoverage > .05+MC tolerance, all abstain at moderate rho, misspecification not manageable; narrow to benchmark/negative result. P5 round 1 exact baseline then only one extension at a time. Budget max 8 CPU core-hours initial.

## M-018 — Structural Information Acquisition (SIA; selected Track B)
Input same dictionary/reference plus feasible unlabeled pool, label cost c(v)>0, budget fixed m, fixed weighted target block set. Start initial labeled design with full-rank G. Per step for candidate v, compute change in maximum block variance D_S² or weighted trace by Sherman–Morrison (T4). Greedy choose maximizer of [max_S w_S D_S²(G) - max_S w_S D_S²(G+vv^T)]/cost(v), or trace gain as cheaper fallback; weights fixed in training or covariate-only. Update G, remove v, query label at end (selection covariate-only). For multi-block tie use cost then deterministic index. Recompute exact OLS confidence intervals after fixed number of labels; no outcome-adaptive stopping. For high p or singular start use prespecified full rank seed design; if impossible, report failure, no fake inverse. Dense inverse rank-one O(p²) per selected point, candidate trace scoring O(N p²) or O(N p k) with low-rank factors, worst block eigenscore expensive O(N sum k³ plus updates), batch approximation compare exact. No universal greedy optimality claim. Budget cost-aware equal m and total costs, feasible pools only, same candidate points across policies. Controls random, D-optimal leverage, A-optimal, per-contrast c-optimal, weighted A-optimal on exactly same B_S, T-optimal known model discrimination (oracle labeled), active prediction variance. Hypothesis H016–H018. Reject if weighted A-/c-optimal matches or if benefit only off-support/synthetic oracle, or actual label cost not viable. No patient intervention. P5 budget 6 CPU core-hours.

## M-019 — Multi-Environment Complementary Coverage (deferred, not fourth selected track)
Assume shared f* across e, pooled G=sum G_e. Identical n and noise across policies. For fixed group, if all G_e PSD, kernel(sum G_e)=intersection kernels; complementary nulls may restore estimability. Rank can increase without more total n vs repeated identical environment. Design site weights minimizing max contrast uncertainty with cost, compare standard pooled OLS, stratified allocation, OED; test concept shift f_e!=f as hard negative, diagnostics cannot prove invariance. No causal claims. H019. Complexity O(sum n_e p²+p³). Kill if invariant assumption fails or simply ordinary pooling explains all benefit. Could use as secondary DGP in Track B after screen, not separate implementation.

## M-020 — Reference/Support Dual Reporting (deferred/control)
Define two explicit estimands: Q-product ANOVA amplitude, observed P projection onto complement of additive nuisance (different target). For observed support use projection residual ||f-Proj_A f||_P; do not compare raw amplitudes as same target. Report both with intervals and sensitivity over prespecified Q family, overlap warnings from design eigenvalues, ALE native estimand as baseline. No feature-level causal meaning. Estimate P projector on training/cross-fit, test on held-out synthetic distribution. H020. Complexity O(n p²+p³) per reference. Kill if merely known purification/ALE reporting or instability due to estimated reference dominates. This is an audit/control, not separate track.

## M-021 — Information-Weighted Mixed Basis (IWMB; selected independent challenger Track C)
Dictionary normalized under product Q: per-feature fixed Fourier frequency 1..K and B-spline functions, optional pair products with centered bases. Fit ridge in reference-whitened basis; estimate observable block residual Gram or singular spectrum on training X only. Proposed penalty lambda_b=lambda0*[1+gamma*(lambda_min(G_b/n)+eps)^(-1/2)] clipped to prespecified grid, after residualizing against other blocks or use per-eigendirection weights. Use nested development CV to choose gamma and lambda; gamma=0 plain ridge, ARD/group lasso and spline/Fourier additive/pair mixture with identical span and parameter/FLOP budget as baselines. Prediction MSE and reference pair recovery measured independently; uncertainty penalization is an inductive prior, not an information certificate or guarantee. Alternative select spectral/local basis using validation and penalty same scale; fit parameter count and elapsed optimization cost separately; compare Bloch/MLP fixed scalar only if dependencies permit. H021–H022. Complexity O(np²+p³) plus CV and projection. Kill if plain tuned ridge/ARD matches or systematic recovery loss under true weak directions; use spectral bias control only. This is a genuinely distinct challenger, with high prior-art overlap and no claim replacing Bloch is novel. P5 max 6 CPU core-hours.


<!-- 11_methods/REGISTRY.md -->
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


<!-- 14_findings/REGISTRY.md -->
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


<!-- 15_negative_results/STATUS.md -->
No new empirical negative results yet; observed historical overfit and loss implementation bug are not failed candidate experiments. Preserve all actual failures as they occur.

P0 engineering failures: initial venv lacked scientific stack; remedied locally. Final missing PyKAN/PennyLane, hybrid smoke blocked; no hypothesis rejected. Both attempt logs preserved.

P1: corrected ENS does not improve all metrics; sensitivity and Brier worsen in surrogate; best weighted-loss epoch often nearly all-negative; row inclusion not uniform improvement; pip install target failed. Historical QNode and full hybrid not reproduced. Do not hide nulls.

P2: simple Fourier replacement and additive residual novelty blocked by close prior art; fixed pair model cannot recover pure triple by construction; offset not better than unweighted in low-prevalence pilot and lowers BA at .5. No failed training run after final script; initial command session unavailable and null task string was changed to null_signal to avoid pandas NA parsing, reran full suite.

P3: centered spline not consistently better; correct polynomial basis and OLS do not prevent structural divergence; oracle succeeds only with provided structure; no universal quantum-head superiority; in-band high frequency poorly learned by fixed-budget Bloch; scalar restriction helps linear target but hurts rank2; combined ILPD preprocessing not consistently better than raw. These are scoped negative results, not architecture rejection universally.

P4: naive novelty claims (interaction ambiguity, consensus/abstention alone, Fourier conversion, classical ellipsoid and acquisition identities) overlap prior art; conservative two-group intervals nearly always abstain for true pair at rho .99/.999 (fixed design). No candidate performance results.

P5: RCSC fails strong profile/coordinate controls, bootstrap raw norm has 0 joint coverage, centered variant conservative; joint pivot small utility gain but wider intervals; near-threshold power poor. SIA minimax fails decision utility vs target-A/D, exchange can worsen decisions. IWMB and directional variant fail ARD/group lasso, true weak signal shrunk. Hidden interaction shows fixed-class certification cannot support true Q structural inference without approximation/overlap assumptions. No freeze, no novelty. All raw outputs retained.

P5.2: exact-class bounds often abstain; wrong smoothness creates false certificates, affine cutting plane improves width but not decisions over nearest, optimizer not fully converged, bank disagreement not better than strong discrimination and suffers held-out gate mismatch. No new method advanced.

P5.3: sign-reversal-only misses monotone cancellation; known-logit LRT rejects removable nonlinear ordinal null (not false positive under own null); universal likelihood baseline conservative, maximin selection not consistently better, weak cycles demand thousands of labels per cell. Zero empirical ordinal rejection on selected nulls not universal proof. Weighted correction not superior to unweighted in reported case; affine augmentation not superior to raw ILPD and is metric-equivalent. Direct same-null psychological measurement methods not reproduced, novelty unresolved. Initial tool execution with streaming option failed before file creation; reran without streaming. One logistic LRT fit flagged optimizer non-success; raw output retained. No protected evaluation.

P5.4: M025 fails plausible sample gate; full-data order-union ties weak-cycle power; 20/80 not consistent. Missing cells and 6/10-dimensional selected context sparse signal produce low power. Posterior mass threshold has 53.33% null rejection, not calibrated or BCC. Exact stratified adaptation fails weak/rare; marginal pooling tests wrong estimand when used for conditional conclusion. Direct prior-art reproduction incomplete. No P6.

P5.5-RP: original A timeout (5 seeds no saved metrics), reduced protocol not original gate; group-balanced RF loses strongest full/representative controls and collapses correlated difference signal. B fails 15% gate, rare worsens and intervals undercover; all-budget baseline erases some gains. Direct prior art/repositories not reproduced. No method freeze.

P55R2: M034 misses 15% gate; first Digits calibration bias invalid due constant first pixel; preserved then corrected posthoc. All source fits max-iteration warning, nonlinear optimizer statuses recorded. Pair residual cancellation refutes global-optimality inference. No deep/LLM or prior-art reproduction.

P55R2 followup: 0/150 nonlinear optimizer success flags; all finite-budget iteration-cap outcomes.

P55R3: available-case moment fails 15% gate vs polynomial ridge; correlated bits invalidate universal co-observation necessity; real Wine/ Digits mixed even after exact balancing; initial finite-sample mask rates unequal, preserved; PRIMO/StableMiss not reproduced.


P55R4: genuine plasticity degradation not induced on average; frozen NTK is classical, not cost matched; ranking delta vs exp5 bootstrap crosses zero. Direct official replication blocked, limited full-text/source coverage. No G6/P6.


P55R5: below-fresh plasticity gate fails both regimes; 20-step pilot outranks frozen NTK, full rollout faster in median CPU timing. Official clone DNS, no exact stochastic OR evaluation. No novelty, no G6.


<!-- 16_contributions/STATUS.md -->
Potential directions T1 dequantization; T2 identifiable higher-order interaction; T3 small-data reliability. No established novelty, Q1 contribution or final selection; P2/P3 gate. Mathematical equivalence and chain rule are diagnostic, not new theorems.

P0: no new contribution claim. Initialization findings are engineering evidence only.

P1: methodological audit and exact classical gate identity, no validated novelty or Q1 contribution. Possible Fourier head and attribution decomposition probes, to be investigated P2/P3.

P2 no contribution cleared. Candidate structural recovery under small-data/dependence/composition remains open, not novel by assertion. H001/006/007 basic forms are prior art.

P3: strongest discovery candidate is quantifying weak interaction identifiability and uncertainty-aware structural recovery; generic ambiguity already known (ICLR 2024 Rashomon). Two-point Gaussian illustration and scalar projection bound are diagnostic, not novel theorems. P4 must narrow differentiator and design tests with existing uncertainty/interaction baselines. No Q1 claim.

P4: possible contribution portfolio: certified reference interaction learning under weak identification with demonstrable improvement over exact profile/Scheffe; feasible structural information acquisition beyond OED; challenger mixed functional basis. None cleared novelty or confirmed. Benchmark/negative-result pivot if all fail.

P5: no candidate advanced. Existing discoveries (aliasing, decision/variance mismatch, within-class vs reference ambiguity) are scoped exploratory/theoretical observations, not novelty-cleared contributions. Pivot to approximation/support-aware structural inference only if prior art and strong controls allow; alternative bounded negative-result paper. No Q1/A* acceptance guarantee.

P5.2 smooth bounded hidden-world and finite-grid reference contrast benchmark are reproducible cautionary findings. Coupling bounds and optimal recovery principles known; no novelty-cleared contribution. Consider bounded discovery report only after targeted full-text review, broader benchmarks and explicit independent confirmation protocol.

P5.3 conditional candidate: finite-sample calibration-invariant structural audit with sparse cancellation witnesses, against implemented controls; direct same-null literature threatens novelty and is not yet reproduced. B/C validity controls. No confirmed contributions or P6 freeze.

P5.4: preserve null-closure tie impossibility, stratified versus marginal estimand counterexample, exact conditional context audit, and deterministic learned-model surface witnesses as scoped insights/controls. No confirmed independent novelty or Q1/A* method; M025 not advanced, no frozen contributions.

User approved radical pivot + benchmark reuse. No contribution cleared; do not conflate approval with novelty or G6 pass.

P5.5-RP: no confirmed contribution. Multiplicity, residual-signal and budget-accounting benchmarks scoped exploratory assets; classical identities and targeted prior-art review do not clear novelty.

P55R2: no confirmed contribution. Gauge and cancellation diagnostics classical/limited; M034 misses gate, no freeze.

P55R3: scoped observation-order diagnostic and mathematical counterexample, no novelty clearance or confirmed independent contribution. No freeze.


P55R4: finite-horizon moment-matched ambiguity demonstrated within quadratic GD; classical spectral filtering overlap unresolved. Frozen NTK forecast numerical screen passed but no new method/confirmed contribution, no actual plasticity-loss benchmark or equal-cost advantage. G6 not passed.


P55R5: additive stochastic ambiguity supported in classical model; no confirmed contribution; stop standalone frozen-NTK tuning. G6 NOT PASSED.


<!-- 17_claim_evidence/CLAIM_EVIDENCE.md -->
# Claim-evidence matrix
| Claim | Evidence | Status |
|---|---|---|
| One qubit, no inter-qubit entanglement | cells22/30 | static confirmed |
| ENS after reduction | cells28/38/41 and covariance identity | static confirmed |
| Saved accuracy .8198 | cell43 | historical, unverified reproduction |
| Quantum helps recovery | none | untested |
| Q1 novelty | none | untested |
| Clinical deployment or quantum advantage | none | unsupported |
No stronger claim than evidence permits.

P0: original preprocessing executable on synthetic input and original focal backward finite — smoke_results.json, scoped engineering evidence only. Full model and original performance remain unverified. No new scientific claim.


P0-DATA-001: compatibility of supplied data with legacy preprocessing verified; no exact historical bytes or performance claim. F-020 documents exclusion discrepancy, not causal evidence of bias.

P1: historical table accuracy/F1 not independently reproduced; original protocol no-leakage claim unresolved at patient/exclusion level. F-022–030 supported by P1 report and raw files within stated scope only. Circuit equivalence not quantum advantage; surrogate performance not historical test; interpretation claims require missing scripts and independent validation.

P2 F031–033: literature matrix URLs and access depths; scoped evidence of overlap, not exhaustive absence of novelty. F034–038: synthetic dev scripts/metrics; no matched model superiority, no causal inference, product-grid reference only. F039 WDBC dev only, no clinical claims. G3 conditional.

P3 F040–042 corr_metrics/components/splits, scoped matched simulation only; centered structure total error is centered reference prediction error. F043–044 alias_bounds/alias_fit/counter_metrics/conditional_bayes and theory; two-point testing bound and finite n, not generic impossibility. F045–046 fourier_check/head_metrics; fixed scalar reconstructed gates, no QNode/quantum advantage. F047 width_metrics and Gaussian derivation; fixed linear projection only. F048 ilpd_metrics/predictions, historical holdout not evaluated. F049 P3_PRIOR_ART, targeted abstracts, no novelty clearance. G4 conditional.

P4 F050: P4_PRIOR_ART.tsv access-depth tracked; no exhaustive novelty. F051: analytic Gaussian conditional residual argument and alias_optimized.csv; scope two-point only. F052/F054: P4_THEORY.md and theory_check.json numerical identities, known methods. F053: certificate_sanity.csv fixed design exact model, not real data calibration or candidate gain. M017–021 proposed only, no claim superiority.

P5 F055–057: a_intervals, a2_intervals, a*_binomial_ci, boundary_metrics, common.py; exact assumptions, development only, no RCSC superiority. F058 h011_diagnostic/summary, no advantage beyond standard uncertainty proxy. F059–060 b/b2_metrics/selections,b3_conditional; covariate-only synthetic selection, no patient acquisition or novel OED. F061 c/c2_metrics/arrays,c3_fixed_penalty; equal span/grid count, unequal compute, no universal architecture conclusion. F062–063 P5_THEORY.md, hidden_metrics/summary, exact two-world bound + scoped counterexample; no model-free clinical inference. F064 P5_PRIOR_ART.md, targeted snippets not systematic. No protected confirmation or new method freeze.

P5.2 F065–066 P52_THEORY.md and hidden.csv: scoped two-world smooth bounded proof and OLS counterexample, no clinical inference. F067 intervals.csv, F068 round2.csv/solver/guarded: fixed signed grid contrast, known class/noise; not whole interaction norm; no utility or novelty advancement. F069–070 acquisition.csv/selected/oracle_knapsack: analytic testing error for fixed alternatives, not actual learned predictions or data acquisition. F071 P52_PRIOR_ART.md: targeted access only. No protected confirmation.

P5.3 F072 registry/hash check. F073–075 ordinal_truth.json, ordinal_metrics.csv, ordinal_universal.csv, ordinal_extended.csv, paired_screen.csv, theory: independent binomial grid null, exact rational witness; no causal or continuous-domain inference, no superiority over unreproduced direct prior art. F076–077 transport_population/metrics and theory: exact prior shift with fixed reference, finite ridge pilot. F078 geometry_checks/metrics/predictions: same dev data, affine L2 only. F079 literature audit targeted, candidate conditional, not novelty clearance.

P5.4 F080 prior art access log (not exact reproduction). F081 P54_THEORY proof, finite distinct tuples. F082–083 grid.csv/summary/paired.csv, exact assumptions and 720 nulls; posterior threshold diagnostic only. F084 high.csv/summary, selected contexts. F085 strat_replay/fresh and paired, conditional exact convolution, limited development. F086 P54_THEORY + strat_fresh, marginal vs conditional estimand. F087 model_audit.csv/metrics rational witnesses, fitted score queries only. F088 P54_REPORT, no P6, no protected test, no method novelty.

P55 F089–095: verify manifest, P55_PRIOR_ART.tsv, P55_IDEA_BANK.tsv, P55_THEORY.md, P55_REPORT.md; A a_metrics/a_predictions/a_paired, reduced pilot only; B b_metrics/b_allocations/b_summary and b_all_budget controls; synthetic contrast not coherent model ranking; no general superiority or novelty.

P55R2 F096–102: manifest, P55R2_PRIOR_ART, P55R2_IDEA_BANK, P55R2_THEORY, P55R2_REPORT, 12_experiments/P55R2/{PROTOCOL,metrics,gauge_checks,predictions,splits,warnings,followup/}. Initial biased Digits rows invalid; corrected posthoc only. No deep-net or novelty claim.

P55R3 F103–109: P55R3_PRIOR_ART, IDEA_BANK, THEORY, REPORT and 12_experiments/P55R3/{PROTOCOL,exact.json,synthetic.csv,mask_counts.csv,real.csv,real_balanced.csv,sign_test.csv,splits*.json,FOLLOWUP_PROTOCOL}. Scope MCAR independent bits, artificial masks, posthoc controls; no full PRIMO reproduction/novelty.


P55R4 F110–117: input_read_inventory.tsv, P55R4_PRIOR_ART.tsv, THEORY, REPORT, PROTOCOL_EXACT/NEURAL, exact.csv/exact_pairs.csv/weights.csv, neural.csv/neural_paired.csv/neural_splits.csv, posthoc_* and reproduction/failure ledgers. Scope deterministic GD and small fixed probe MSE; no direct external reproduction or generalization/mitigation claim.


P55R5 F118–124: P55R5_PRIOR_ART, PROTOCOL/STOCH_PROTOCOL, run.py, raw.csv, fresh_pairs.csv, summary.csv, paired_metrics.csv, stoch_exact.py, stoch_exact.csv, stoch_pairs.csv, logs, failure/reproduction ledgers and THEORY/REPORT. No genuine plasticity-loss or expected neural SGD gain claim; conditional batch forecast only, no novelty.


<!-- 18_decision_history/DECISION_LOG.md -->
# Decision log
D-001 INIT: C+D, B early, A after evidence; pending user approval. Revisit P1/P3/P5. D-002 preserve upstream; target 404, no push. D-003 historical test not independent; legacy/corrected pipelines separate. D-004 stop G0 per V3.1. D-005 handoff V1.1 reconstruct prior outputs from conversation and original files, retain plan/no phase advancement, recheck remote main unchanged; fix graph references using exact CSV and F-006 alias ambiguity. No new experiments or budget commitment.

D-006 G0 approved by user 2026-12-09; retain C+D/B/A. D-007 use temporary CPU venv and synthetic smoke only; no unsafe bootstrap, exact lock not claimed. D-008 scoped G1 readiness documented with blockers, no P1 until requested; local RKB snapshot due destination 404. Revisit when exact data/deps/access available. No remote write.


2026-12-09: register user CSV as DS-001 candidate; preserve exact bytes locally; retain legacy code and record mapping discrepancy; do not change exclusions or commence P1 automatically. G1 remains scoped.

D-P1-01: Continue scoped CPU audit, replace unavailable hybrid with explicit MLP control; no upstream edits. D-P1-02: reserve historical holdout, compare inclusion only in shared development train; no independent test claim. D-P1-03: freeze exploratory corrected baseline and preserve negative results, conditional G2; exact hybrid rerun pending dependency and source resolution. No automatic P2.

P2 D-006 Refine: demote generic quantum/Fourier replacement and calibration as novelty; compare prior art and retain controls. D-007 Continue: neutral structure benchmark with fixed product reference, known posterior and separate seeds; choose 4D, 9 nodes, 3 seeds, 3 sizes, no independent test. D-008 Reject BUPA disease-label use; add WDBC generic dev only; no test prediction. D-009 G3 conditional: full-text/citation chain and dependency gaps remain; P3 only on request.

D-P3-01 Continue matched simulation and protect historical/reserved/confirmation tests. D-P3-02 Refine after primary results: run OLS/oracle controls (post-hoc) to isolate shrinkage from weak information. D-P3-03 Demote generic Fourier/quantum and generic interaction ambiguity novelty; prioritize identifiability-aware structural uncertainty with spectral challenger and calibration validity control. D-P3-04 G4 conditional: repeatable signal but no final selection; high-d/noise, dependent references, closest prior art full text, exact hybrid and stronger controls pending. No upstream changes. P4 only on request.

P4 G5 conditional (2026-12-09): select max 3 tracks RCSC/SIA/IWMB, defer M019/020, reject generic novelty; prior art overlaps require exact classical and matched baselines. 36 ideas, 12 hypotheses; no upstream or protected data changes. Cap initial P5 20 CPU core-hours estimated, no GPU; no transition without request.

P5 G6 Pivot/review (2026-12-09): after two rounds, A RCSC fails strong profile, B SIA fails OED, C IWMB fails ARD/group. Reject standalone novelty claims, retain controls. Post-hoc diagnostics/near-threshold and hidden counterexample strengthen scope limitation. H023–025 candidate directions; do not enter P6 without explicit new evidence/approval. Alternative stop method pursuit and report bounded null results. No upstream changes; no protected tests.

P5.2 G6 stop/review: explicitly authorized scoped pivot, replicated smooth bounded ambiguity; exact same-class LP and affine controls, post-hoc cutting plane and oracle DP. H023 scoped mechanism, H024/H025 failed advancement; no candidate selected. Stop automatic method pursuit in this direction. Next user decision: discovery-driven negative-result/benchmark research with genuinely distinct contribution or new pivot. No P6, no protected tests or remote writes.

D-P53-01 User authorized discovery reassessment. Three tracks: ordinal, prior-shift, affine geometry. Preserve all previous negative results. D-P53-02 Add posthoc universal and 3/5 grid extension after first evidence; maximin not advanced. D-P53-03 Keep ordinal witness for targeted direct prior-art comparison only; other two validity controls. G6 conditional research continuation, not P6; reject if direct prior art matches or label budget unrealistic. No upstream writes or protected test scoring.

2026-12-09 P5.4 G6: user authorized targeted reassessment. Verified P53; implement full-data same-null controls; stratified replay added posthoc following weak high-dimensional results; fresh Simpson adversary and ILPD deterministic audit. No advancement; stop SOWT standalone branch, keep stratified conditional control only. Direct reproduction blocked; no P6/P7, no upstream changes. No further tuning without materially distinct gap or direct paper/code access.


## 2026-12-09 — User-approved strategy transition
User agreed to B Radical Method Pivot with reuse of A Discovery & Benchmark, requested cumulative handoff for new chat. Next P5.5-RP (handoff label). G6 remains failed; no method freeze, no protected evaluation, no remote writes. Packaging only.

2026-12-09 P55: Pivot / Reject standalone M032/M033. Both fail strongest controls; A full protocol timeout reduced pilot, B fails prospective gate and budget falsifier. G6 not passed. Preserve benchmark assets, defer TFM until exact direct comparisons/access. No P6 or freeze.

P55R2: user continued; selected one model-merging track before outcomes, 15% gate failed, M034 not advanced. Preserve initial bias bug and posthoc corrected matched-budget + nonlinear controls. No P6/P7, no upstream writes.

P55R3: Continue authorized; discovery-first single track, prospective diagnostic passes but estimator gate fails. Posthoc balanced mask and oracle sign test retained, no independent confirmation. Reject standalone M037; preserve scoped mechanism. G6 not passed, no P6/P7/upstream writes.


## Cập nhật V3.3 — 09/12/2026
User phê duyệt P5.5-RP Round 4 Prior-Art-Driven Scientific Breakthrough Search. Round 3 hoàn tất; 109 findings, 53 hypotheses, 79 ideas. Round 4 chưa bắt đầu; G6 NOT PASSED. V3.3 kế thừa V3.2 và thêm mục 23, không thay đổi kết quả nghiên cứu hay protected splits. Xem RESEARCH_STATE.md và 22_next_actions/NEXT_ACTIONS.md. Tài liệu lịch sử phía trên giữ nguyên. Không có thực nghiệm mới, không remote write. Kaggle dự kiến khoảng 17 × 5 CPU sessions theo V3.2, chưa xác minh quota/token/job; không coi là tài nguyên đang khả dụng.


P55R4: one new optimization track selected after targeted literature. A supported, B numeric screen passed, but novelty/cost/actual plasticity loss not cleared. Refine only via official reproduction and genuinely new evidence, else pivot. No freeze, G6 not passed, no P6/P7. No remote writes.


P55R5: user requested continue. Agent selected two scaled regimes, 8 seeds each and stochastic exact control. Both neural gates fail; additive noise gate scoped pass. Decision Pivot/Pause standalone forecast; official source now visible but clone blocked. No G6 or P6; next direct official source replication only if feasible and scientifically justified, otherwise distinct prior-art gap.


<!-- Round6 current snapshot: 05_research_questions/REGISTRY.md -->
# Open questions
RQ-001 What nontrivial property remains beyond classical equivalent? RQ-002 Where do feature interactions arise in scalar composition? RQ-003 How much historical gain is explained by protocol/objective? RQ-004 Can identifiable interaction recovery improve small-data learning? RQ-005 How do supervised compression and preprocessing alter interpretability? No gap verified yet; P2 full review.

P2 RQ-006: under what conditions does predictive generalization diverge from reference-structure recovery in small correlated data? Distinguish reference extrapolation, regularization, model misspecification, and finite sample effects.

P3 RQ-007: can residualized information/uncertainty intervals identify when interactions are not learnable without extra assumptions? RQ-008: how can acquisition or justified structural prior improve recovery under weak overlap without oracle leakage? Compare Rashomon/FISC and existing concurvity diagnostics.

P4 RQ-009: can certified, narrower block uncertainty give useful abstention beyond classical profile/Scheffe at controlled family error? RQ-010: can cost-constrained contrast acquisition improve structural decisions over optimized OED? RQ-011: can a matched information-aware mixed functional basis improve reference recovery beyond tuned ridge/ARD while preserving predictive error?

P5.2 RQ-007: scoped support/approximation ambiguity supported; open whether a distinctly novel and practically usable estimand-aware certificate exists beyond optimal recovery. Current candidates rejected; no automatic continuation.

P5.3 RQ-012: can calibration-invariant nonremovable structural tests use sparse witnesses, control finite-sample error and scale beyond exact order enumeration while beating direct ACM/monotonic linear model methods? RQ-013: separate risk and logit contrasts under exact prior shift (control). RQ-014: quantify metric changes from affine feature augmentation (control).

P55 RQ-015: schema multiplicity and shortcut reliance under shift; scoped signal, group mitigation rejected. RQ-016: multi-target label-budget allocation; minimax candidate rejected, full-cost control useful.

P55R2 RQ-017: does local functional contribution matching improve fixed-width merge fidelity beyond canonical and activation controls? Scoped improvement below gate; cancellation limits surrogate. RQ-018: does calibration support alter fidelity at fixed budget? Exploratory corrected pilot.

RQ-019: Can observation policies matching low-order marginals differ in higher-order supervised identifiability? Scoped independent product answer yes; empirical utility not universal; novelty unresolved.


RQ-020: Can identical one-step metrics hide distinct finite-horizon trainability, and can residual-aware forecasts outperform strong matched-cost controls in real plasticity-loss regimes? First part scoped yes, latter pending.


P55R5 RQ-020 follow-up: matched additive noise diagnostic supported, long stream below-fresh and practical forecast gates fail. Do not repeat M041/M043 absent new evidence; official SCR reproduction or new question next.


RQ-021: Can unlabeled TTA distinguish correction-beneficial and correction-harmful worlds; can limited labels resolve paired risk? Scoped ambiguity and disagreement auditing supported, both classical; sequential extension unverified.


<!-- Round6 current snapshot: 06_ideas/P55R6_SELECTION.md -->
# Opportunity matrix and decision
1. Adaptation selection with indistinguishable marginals: high significance, tractable falsification, high novelty overlap with Ben-David; tested and retained as diagnostic.
2. Fixed-pair disagreement auditing: low label budget, exact variance, tested; direct prior art Sawade and discordant pair analysis; reject as standalone.
3. Sequential, paired excess-risk monitoring with time-varying challenger under delayed sparse labels: potentially distinct combination but nearest monitoring and active testing work not fully audited; defer until exact assumptions and unresolved gap established.
4. TENT class imbalance: known, tested scoped real-label control; threshold not met. Do not tune to force failure.
5. Multi-model robust adaptation risk under relaxed label shift: RLSbench overlap; defer unless direct full benchmark and new estimand justify.
No independent method candidate clears novelty. No new idea-bank entries counted: these are scoped screening/control directions, not vetted novel proposals.


<!-- Round6 current snapshot: 07_hypotheses/P55R6_HYPOTHESES.tsv -->
ID	Question	Hypothesis	Falsifier	Disposition
H-063	RQ-021	Same target marginal permits opposite correction decisions in both families	<90% opposite or mean excess Brier gap <.005	Supported scoped 48/48; known ambiguity
H-064	RQ-021	EM improves L but harms C	<75% each family/world	Supported 100% each; constructed
H-065	RQ-021	Disagreement sampling improves sign accuracy >=.05 and RMSE >=15% at 32 labels	Either family fails	Supported vs uniform; known active comparison
H-066	RQ-021	TENT loses >=.03 balanced accuracy under .95 real-label shift	Mean reduction <.03	Rejected scoped digits control, +.001244


<!-- Round6 current snapshot: 08_theory/P55R6_THEORY.md -->
# Two-world TTA decision ambiguity and label audits
Let source score s be calibrated under finite source distribution with prior pi_s=E_s[s]. Choose target prior pi_t and density ratio w=pi_t*s/pi_s+(1-pi_t)*(1-s)/(1-pi_s). E_s[w]=1. World L retains P_s(X|Y) and has posterior q=(pi_t*s/pi_s)/w. World C has exactly same P_t(X) and preserves posterior s. Any learner with the same source info, identical target input and shared randomization cannot distinguish worlds from X alone. Excess Brier risks equal E_t[(f-s)^2], E_t[(f-q)^2]. Their average = E_t[(f-(s+q)/2)^2]+E_t[(s-q)^2]/4. The midpoint achieves both equal risks; this proves minimax for these two specified worlds, not general robust shift. This is elementary geometry and classical domain adaptation ambiguity, not cleared novelty.
For fixed binary decisions a,b, paired zero-one loss delta=(b-a)(1-2Y). D=E delta. Set I={a!=b}, m=P_t(I), so D=m E[delta|I]. Conditional sampling estimator m*mean(delta|I) is unbiased with iid sampling and labels; variance=(m^2-D^2)/n versus (m-D^2)/n for uniform. Improvement m(1-m)/n exactly; no benefit at m=1, zero-risk-difference at m=0. This is known stratification/discordant pair analysis, not novel. Cannot infer absolute accuracy or Brier from agreement region without extra labels. Oracle LLR compares known s,q hypotheses; not deployable generally. Monte Carlo replicates with replacement redraw labels, not fixed finite labeled population. No direct confidence-sequence evaluation or official monitoring theorem contradiction.


<!-- Round6 current snapshot: 11_methods/REGISTRY.md -->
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


<!-- Round6 current snapshot: 14_findings/REGISTRY.md -->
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


<!-- Round6 current snapshot: 15_negative_results/STATUS.md -->
No new empirical negative results yet; observed historical overfit and loss implementation bug are not failed candidate experiments. Preserve all actual failures as they occur.

P0 engineering failures: initial venv lacked scientific stack; remedied locally. Final missing PyKAN/PennyLane, hybrid smoke blocked; no hypothesis rejected. Both attempt logs preserved.

P1: corrected ENS does not improve all metrics; sensitivity and Brier worsen in surrogate; best weighted-loss epoch often nearly all-negative; row inclusion not uniform improvement; pip install target failed. Historical QNode and full hybrid not reproduced. Do not hide nulls.

P2: simple Fourier replacement and additive residual novelty blocked by close prior art; fixed pair model cannot recover pure triple by construction; offset not better than unweighted in low-prevalence pilot and lowers BA at .5. No failed training run after final script; initial command session unavailable and null task string was changed to null_signal to avoid pandas NA parsing, reran full suite.

P3: centered spline not consistently better; correct polynomial basis and OLS do not prevent structural divergence; oracle succeeds only with provided structure; no universal quantum-head superiority; in-band high frequency poorly learned by fixed-budget Bloch; scalar restriction helps linear target but hurts rank2; combined ILPD preprocessing not consistently better than raw. These are scoped negative results, not architecture rejection universally.

P4: naive novelty claims (interaction ambiguity, consensus/abstention alone, Fourier conversion, classical ellipsoid and acquisition identities) overlap prior art; conservative two-group intervals nearly always abstain for true pair at rho .99/.999 (fixed design). No candidate performance results.

P5: RCSC fails strong profile/coordinate controls, bootstrap raw norm has 0 joint coverage, centered variant conservative; joint pivot small utility gain but wider intervals; near-threshold power poor. SIA minimax fails decision utility vs target-A/D, exchange can worsen decisions. IWMB and directional variant fail ARD/group lasso, true weak signal shrunk. Hidden interaction shows fixed-class certification cannot support true Q structural inference without approximation/overlap assumptions. No freeze, no novelty. All raw outputs retained.

P5.2: exact-class bounds often abstain; wrong smoothness creates false certificates, affine cutting plane improves width but not decisions over nearest, optimizer not fully converged, bank disagreement not better than strong discrimination and suffers held-out gate mismatch. No new method advanced.

P5.3: sign-reversal-only misses monotone cancellation; known-logit LRT rejects removable nonlinear ordinal null (not false positive under own null); universal likelihood baseline conservative, maximin selection not consistently better, weak cycles demand thousands of labels per cell. Zero empirical ordinal rejection on selected nulls not universal proof. Weighted correction not superior to unweighted in reported case; affine augmentation not superior to raw ILPD and is metric-equivalent. Direct same-null psychological measurement methods not reproduced, novelty unresolved. Initial tool execution with streaming option failed before file creation; reran without streaming. One logistic LRT fit flagged optimizer non-success; raw output retained. No protected evaluation.

P5.4: M025 fails plausible sample gate; full-data order-union ties weak-cycle power; 20/80 not consistent. Missing cells and 6/10-dimensional selected context sparse signal produce low power. Posterior mass threshold has 53.33% null rejection, not calibrated or BCC. Exact stratified adaptation fails weak/rare; marginal pooling tests wrong estimand when used for conditional conclusion. Direct prior-art reproduction incomplete. No P6.

P5.5-RP: original A timeout (5 seeds no saved metrics), reduced protocol not original gate; group-balanced RF loses strongest full/representative controls and collapses correlated difference signal. B fails 15% gate, rare worsens and intervals undercover; all-budget baseline erases some gains. Direct prior art/repositories not reproduced. No method freeze.

P55R2: M034 misses 15% gate; first Digits calibration bias invalid due constant first pixel; preserved then corrected posthoc. All source fits max-iteration warning, nonlinear optimizer statuses recorded. Pair residual cancellation refutes global-optimality inference. No deep/LLM or prior-art reproduction.

P55R2 followup: 0/150 nonlinear optimizer success flags; all finite-budget iteration-cap outcomes.

P55R3: available-case moment fails 15% gate vs polynomial ridge; correlated bits invalidate universal co-observation necessity; real Wine/ Digits mixed even after exact balancing; initial finite-sample mask rates unequal, preserved; PRIMO/StableMiss not reproduced.


P55R4: genuine plasticity degradation not induced on average; frozen NTK is classical, not cost matched; ranking delta vs exp5 bootstrap crosses zero. Direct official replication blocked, limited full-text/source coverage. No G6/P6.


P55R5: below-fresh plasticity gate fails both regimes; 20-step pilot outranks frozen NTK, full rollout faster in median CPU timing. Official clone DNS, no exact stochastic OR evaluation. No novelty, no G6.


P55R6: TENT harm gate fails in near-ceiling digits control; ambiguity and disagreement sampling overlap classical impossibility/active comparison; no official risk monitoring or RLSbench reproduction; no novelty.


<!-- Round6 current snapshot: 16_contributions/STATUS.md -->
Potential directions T1 dequantization; T2 identifiable higher-order interaction; T3 small-data reliability. No established novelty, Q1 contribution or final selection; P2/P3 gate. Mathematical equivalence and chain rule are diagnostic, not new theorems.

P0: no new contribution claim. Initialization findings are engineering evidence only.

P1: methodological audit and exact classical gate identity, no validated novelty or Q1 contribution. Possible Fourier head and attribution decomposition probes, to be investigated P2/P3.

P2 no contribution cleared. Candidate structural recovery under small-data/dependence/composition remains open, not novel by assertion. H001/006/007 basic forms are prior art.

P3: strongest discovery candidate is quantifying weak interaction identifiability and uncertainty-aware structural recovery; generic ambiguity already known (ICLR 2024 Rashomon). Two-point Gaussian illustration and scalar projection bound are diagnostic, not novel theorems. P4 must narrow differentiator and design tests with existing uncertainty/interaction baselines. No Q1 claim.

P4: possible contribution portfolio: certified reference interaction learning under weak identification with demonstrable improvement over exact profile/Scheffe; feasible structural information acquisition beyond OED; challenger mixed functional basis. None cleared novelty or confirmed. Benchmark/negative-result pivot if all fail.

P5: no candidate advanced. Existing discoveries (aliasing, decision/variance mismatch, within-class vs reference ambiguity) are scoped exploratory/theoretical observations, not novelty-cleared contributions. Pivot to approximation/support-aware structural inference only if prior art and strong controls allow; alternative bounded negative-result paper. No Q1/A* acceptance guarantee.

P5.2 smooth bounded hidden-world and finite-grid reference contrast benchmark are reproducible cautionary findings. Coupling bounds and optimal recovery principles known; no novelty-cleared contribution. Consider bounded discovery report only after targeted full-text review, broader benchmarks and explicit independent confirmation protocol.

P5.3 conditional candidate: finite-sample calibration-invariant structural audit with sparse cancellation witnesses, against implemented controls; direct same-null literature threatens novelty and is not yet reproduced. B/C validity controls. No confirmed contributions or P6 freeze.

P5.4: preserve null-closure tie impossibility, stratified versus marginal estimand counterexample, exact conditional context audit, and deterministic learned-model surface witnesses as scoped insights/controls. No confirmed independent novelty or Q1/A* method; M025 not advanced, no frozen contributions.

User approved radical pivot + benchmark reuse. No contribution cleared; do not conflate approval with novelty or G6 pass.

P5.5-RP: no confirmed contribution. Multiplicity, residual-signal and budget-accounting benchmarks scoped exploratory assets; classical identities and targeted prior-art review do not clear novelty.

P55R2: no confirmed contribution. Gauge and cancellation diagnostics classical/limited; M034 misses gate, no freeze.

P55R3: scoped observation-order diagnostic and mathematical counterexample, no novelty clearance or confirmed independent contribution. No freeze.


P55R4: finite-horizon moment-matched ambiguity demonstrated within quadratic GD; classical spectral filtering overlap unresolved. Frozen NTK forecast numerical screen passed but no new method/confirmed contribution, no actual plasticity-loss benchmark or equal-cost advantage. G6 not passed.


P55R5: additive stochastic ambiguity supported in classical model; no confirmed contribution; stop standalone frozen-NTK tuning. G6 NOT PASSED.


P55R6: no cleared contribution. Two-world and paired audit diagnostics retained, not novel. G6 NOT PASSED.


<!-- Round6 current snapshot: 17_claim_evidence/CLAIM_EVIDENCE.md -->
# Claim-evidence matrix
| Claim | Evidence | Status |
|---|---|---|
| One qubit, no inter-qubit entanglement | cells22/30 | static confirmed |
| ENS after reduction | cells28/38/41 and covariance identity | static confirmed |
| Saved accuracy .8198 | cell43 | historical, unverified reproduction |
| Quantum helps recovery | none | untested |
| Q1 novelty | none | untested |
| Clinical deployment or quantum advantage | none | unsupported |
No stronger claim than evidence permits.

P0: original preprocessing executable on synthetic input and original focal backward finite — smoke_results.json, scoped engineering evidence only. Full model and original performance remain unverified. No new scientific claim.


P0-DATA-001: compatibility of supplied data with legacy preprocessing verified; no exact historical bytes or performance claim. F-020 documents exclusion discrepancy, not causal evidence of bias.

P1: historical table accuracy/F1 not independently reproduced; original protocol no-leakage claim unresolved at patient/exclusion level. F-022–030 supported by P1 report and raw files within stated scope only. Circuit equivalence not quantum advantage; surrogate performance not historical test; interpretation claims require missing scripts and independent validation.

P2 F031–033: literature matrix URLs and access depths; scoped evidence of overlap, not exhaustive absence of novelty. F034–038: synthetic dev scripts/metrics; no matched model superiority, no causal inference, product-grid reference only. F039 WDBC dev only, no clinical claims. G3 conditional.

P3 F040–042 corr_metrics/components/splits, scoped matched simulation only; centered structure total error is centered reference prediction error. F043–044 alias_bounds/alias_fit/counter_metrics/conditional_bayes and theory; two-point testing bound and finite n, not generic impossibility. F045–046 fourier_check/head_metrics; fixed scalar reconstructed gates, no QNode/quantum advantage. F047 width_metrics and Gaussian derivation; fixed linear projection only. F048 ilpd_metrics/predictions, historical holdout not evaluated. F049 P3_PRIOR_ART, targeted abstracts, no novelty clearance. G4 conditional.

P4 F050: P4_PRIOR_ART.tsv access-depth tracked; no exhaustive novelty. F051: analytic Gaussian conditional residual argument and alias_optimized.csv; scope two-point only. F052/F054: P4_THEORY.md and theory_check.json numerical identities, known methods. F053: certificate_sanity.csv fixed design exact model, not real data calibration or candidate gain. M017–021 proposed only, no claim superiority.

P5 F055–057: a_intervals, a2_intervals, a*_binomial_ci, boundary_metrics, common.py; exact assumptions, development only, no RCSC superiority. F058 h011_diagnostic/summary, no advantage beyond standard uncertainty proxy. F059–060 b/b2_metrics/selections,b3_conditional; covariate-only synthetic selection, no patient acquisition or novel OED. F061 c/c2_metrics/arrays,c3_fixed_penalty; equal span/grid count, unequal compute, no universal architecture conclusion. F062–063 P5_THEORY.md, hidden_metrics/summary, exact two-world bound + scoped counterexample; no model-free clinical inference. F064 P5_PRIOR_ART.md, targeted snippets not systematic. No protected confirmation or new method freeze.

P5.2 F065–066 P52_THEORY.md and hidden.csv: scoped two-world smooth bounded proof and OLS counterexample, no clinical inference. F067 intervals.csv, F068 round2.csv/solver/guarded: fixed signed grid contrast, known class/noise; not whole interaction norm; no utility or novelty advancement. F069–070 acquisition.csv/selected/oracle_knapsack: analytic testing error for fixed alternatives, not actual learned predictions or data acquisition. F071 P52_PRIOR_ART.md: targeted access only. No protected confirmation.

P5.3 F072 registry/hash check. F073–075 ordinal_truth.json, ordinal_metrics.csv, ordinal_universal.csv, ordinal_extended.csv, paired_screen.csv, theory: independent binomial grid null, exact rational witness; no causal or continuous-domain inference, no superiority over unreproduced direct prior art. F076–077 transport_population/metrics and theory: exact prior shift with fixed reference, finite ridge pilot. F078 geometry_checks/metrics/predictions: same dev data, affine L2 only. F079 literature audit targeted, candidate conditional, not novelty clearance.

P5.4 F080 prior art access log (not exact reproduction). F081 P54_THEORY proof, finite distinct tuples. F082–083 grid.csv/summary/paired.csv, exact assumptions and 720 nulls; posterior threshold diagnostic only. F084 high.csv/summary, selected contexts. F085 strat_replay/fresh and paired, conditional exact convolution, limited development. F086 P54_THEORY + strat_fresh, marginal vs conditional estimand. F087 model_audit.csv/metrics rational witnesses, fitted score queries only. F088 P54_REPORT, no P6, no protected test, no method novelty.

P55 F089–095: verify manifest, P55_PRIOR_ART.tsv, P55_IDEA_BANK.tsv, P55_THEORY.md, P55_REPORT.md; A a_metrics/a_predictions/a_paired, reduced pilot only; B b_metrics/b_allocations/b_summary and b_all_budget controls; synthetic contrast not coherent model ranking; no general superiority or novelty.

P55R2 F096–102: manifest, P55R2_PRIOR_ART, P55R2_IDEA_BANK, P55R2_THEORY, P55R2_REPORT, 12_experiments/P55R2/{PROTOCOL,metrics,gauge_checks,predictions,splits,warnings,followup/}. Initial biased Digits rows invalid; corrected posthoc only. No deep-net or novelty claim.

P55R3 F103–109: P55R3_PRIOR_ART, IDEA_BANK, THEORY, REPORT and 12_experiments/P55R3/{PROTOCOL,exact.json,synthetic.csv,mask_counts.csv,real.csv,real_balanced.csv,sign_test.csv,splits*.json,FOLLOWUP_PROTOCOL}. Scope MCAR independent bits, artificial masks, posthoc controls; no full PRIMO reproduction/novelty.


P55R4 F110–117: input_read_inventory.tsv, P55R4_PRIOR_ART.tsv, THEORY, REPORT, PROTOCOL_EXACT/NEURAL, exact.csv/exact_pairs.csv/weights.csv, neural.csv/neural_paired.csv/neural_splits.csv, posthoc_* and reproduction/failure ledgers. Scope deterministic GD and small fixed probe MSE; no direct external reproduction or generalization/mitigation claim.


P55R5 F118–124: P55R5_PRIOR_ART, PROTOCOL/STOCH_PROTOCOL, run.py, raw.csv, fresh_pairs.csv, summary.csv, paired_metrics.csv, stoch_exact.py, stoch_exact.csv, stoch_pairs.csv, logs, failure/reproduction ledgers and THEORY/REPORT. No genuine plasticity-loss or expected neural SGD gain claim; conditional batch forecast only, no novelty.


P55R6 F125–131: P55R6_PRIOR_ART.tsv, THEORY, PROTOCOL, exact.py/exact.csv/exact.log, audit.csv, neural.py/neural.csv/neural.log, failure/reproduction ledgers and report. Exact two-world theory, simulated audits and independent real-label digit resampling only; no official TTA reproduction or universal claim.


<!-- Round6 current snapshot: 18_decision_history/DECISION_LOG.md -->
# Decision log
D-001 INIT: C+D, B early, A after evidence; pending user approval. Revisit P1/P3/P5. D-002 preserve upstream; target 404, no push. D-003 historical test not independent; legacy/corrected pipelines separate. D-004 stop G0 per V3.1. D-005 handoff V1.1 reconstruct prior outputs from conversation and original files, retain plan/no phase advancement, recheck remote main unchanged; fix graph references using exact CSV and F-006 alias ambiguity. No new experiments or budget commitment.

D-006 G0 approved by user 2026-12-09; retain C+D/B/A. D-007 use temporary CPU venv and synthetic smoke only; no unsafe bootstrap, exact lock not claimed. D-008 scoped G1 readiness documented with blockers, no P1 until requested; local RKB snapshot due destination 404. Revisit when exact data/deps/access available. No remote write.


2026-12-09: register user CSV as DS-001 candidate; preserve exact bytes locally; retain legacy code and record mapping discrepancy; do not change exclusions or commence P1 automatically. G1 remains scoped.

D-P1-01: Continue scoped CPU audit, replace unavailable hybrid with explicit MLP control; no upstream edits. D-P1-02: reserve historical holdout, compare inclusion only in shared development train; no independent test claim. D-P1-03: freeze exploratory corrected baseline and preserve negative results, conditional G2; exact hybrid rerun pending dependency and source resolution. No automatic P2.

P2 D-006 Refine: demote generic quantum/Fourier replacement and calibration as novelty; compare prior art and retain controls. D-007 Continue: neutral structure benchmark with fixed product reference, known posterior and separate seeds; choose 4D, 9 nodes, 3 seeds, 3 sizes, no independent test. D-008 Reject BUPA disease-label use; add WDBC generic dev only; no test prediction. D-009 G3 conditional: full-text/citation chain and dependency gaps remain; P3 only on request.

D-P3-01 Continue matched simulation and protect historical/reserved/confirmation tests. D-P3-02 Refine after primary results: run OLS/oracle controls (post-hoc) to isolate shrinkage from weak information. D-P3-03 Demote generic Fourier/quantum and generic interaction ambiguity novelty; prioritize identifiability-aware structural uncertainty with spectral challenger and calibration validity control. D-P3-04 G4 conditional: repeatable signal but no final selection; high-d/noise, dependent references, closest prior art full text, exact hybrid and stronger controls pending. No upstream changes. P4 only on request.

P4 G5 conditional (2026-12-09): select max 3 tracks RCSC/SIA/IWMB, defer M019/020, reject generic novelty; prior art overlaps require exact classical and matched baselines. 36 ideas, 12 hypotheses; no upstream or protected data changes. Cap initial P5 20 CPU core-hours estimated, no GPU; no transition without request.

P5 G6 Pivot/review (2026-12-09): after two rounds, A RCSC fails strong profile, B SIA fails OED, C IWMB fails ARD/group. Reject standalone novelty claims, retain controls. Post-hoc diagnostics/near-threshold and hidden counterexample strengthen scope limitation. H023–025 candidate directions; do not enter P6 without explicit new evidence/approval. Alternative stop method pursuit and report bounded null results. No upstream changes; no protected tests.

P5.2 G6 stop/review: explicitly authorized scoped pivot, replicated smooth bounded ambiguity; exact same-class LP and affine controls, post-hoc cutting plane and oracle DP. H023 scoped mechanism, H024/H025 failed advancement; no candidate selected. Stop automatic method pursuit in this direction. Next user decision: discovery-driven negative-result/benchmark research with genuinely distinct contribution or new pivot. No P6, no protected tests or remote writes.

D-P53-01 User authorized discovery reassessment. Three tracks: ordinal, prior-shift, affine geometry. Preserve all previous negative results. D-P53-02 Add posthoc universal and 3/5 grid extension after first evidence; maximin not advanced. D-P53-03 Keep ordinal witness for targeted direct prior-art comparison only; other two validity controls. G6 conditional research continuation, not P6; reject if direct prior art matches or label budget unrealistic. No upstream writes or protected test scoring.

2026-12-09 P5.4 G6: user authorized targeted reassessment. Verified P53; implement full-data same-null controls; stratified replay added posthoc following weak high-dimensional results; fresh Simpson adversary and ILPD deterministic audit. No advancement; stop SOWT standalone branch, keep stratified conditional control only. Direct reproduction blocked; no P6/P7, no upstream changes. No further tuning without materially distinct gap or direct paper/code access.


## 2026-12-09 — User-approved strategy transition
User agreed to B Radical Method Pivot with reuse of A Discovery & Benchmark, requested cumulative handoff for new chat. Next P5.5-RP (handoff label). G6 remains failed; no method freeze, no protected evaluation, no remote writes. Packaging only.

2026-12-09 P55: Pivot / Reject standalone M032/M033. Both fail strongest controls; A full protocol timeout reduced pilot, B fails prospective gate and budget falsifier. G6 not passed. Preserve benchmark assets, defer TFM until exact direct comparisons/access. No P6 or freeze.

P55R2: user continued; selected one model-merging track before outcomes, 15% gate failed, M034 not advanced. Preserve initial bias bug and posthoc corrected matched-budget + nonlinear controls. No P6/P7, no upstream writes.

P55R3: Continue authorized; discovery-first single track, prospective diagnostic passes but estimator gate fails. Posthoc balanced mask and oracle sign test retained, no independent confirmation. Reject standalone M037; preserve scoped mechanism. G6 not passed, no P6/P7/upstream writes.


## Cập nhật V3.3 — 09/12/2026
User phê duyệt P5.5-RP Round 4 Prior-Art-Driven Scientific Breakthrough Search. Round 3 hoàn tất; 109 findings, 53 hypotheses, 79 ideas. Round 4 chưa bắt đầu; G6 NOT PASSED. V3.3 kế thừa V3.2 và thêm mục 23, không thay đổi kết quả nghiên cứu hay protected splits. Xem RESEARCH_STATE.md và 22_next_actions/NEXT_ACTIONS.md. Tài liệu lịch sử phía trên giữ nguyên. Không có thực nghiệm mới, không remote write. Kaggle dự kiến khoảng 17 × 5 CPU sessions theo V3.2, chưa xác minh quota/token/job; không coi là tài nguyên đang khả dụng.


P55R4: one new optimization track selected after targeted literature. A supported, B numeric screen passed, but novelty/cost/actual plasticity loss not cleared. Refine only via official reproduction and genuinely new evidence, else pivot. No freeze, G6 not passed, no P6/P7. No remote writes.


P55R5: user requested continue. Agent selected two scaled regimes, 8 seeds each and stochastic exact control. Both neural gates fail; additive noise gate scoped pass. Decision Pivot/Pause standalone forecast; official source now visible but clone blocked. No G6 or P6; next direct official source replication only if feasible and scientifically justified, otherwise distinct prior-art gap.


P55R6: Pivot from plasticity executed. Reject classical ambiguity/disagreement estimator as standalone; TENT harm control fails; defer sequential extension pending nearest-art and source audit, otherwise pivot. G6 NOT PASSED; no protected holdout, no P6/P7.


<!-- Round6 current snapshot: 03_literature/P55R6_PRIOR_ART.tsv -->
Work	Status	URL	Coverage	Disposition
TENT	ICLR 2021	https://github.com/DequanWang/tent	README excerpts and complete raw tent.py lines 0–115 at https://raw.githubusercontent.com/DequanWang/tent/master/tent.py; commit not pinned	Independent small CNN control; not official reproduction
Garg et al MLLS	NeurIPS 2020	https://proceedings.neurips.cc/paper/2020/hash/219e052492f4008818b8adb6366c7ed6-Abstract.html	Abstract and search excerpts	Classical EM baseline
Alexandari et al	ICML 2020	https://proceedings.mlr.press/v119/alexandari20a.html	Abstract	Calibration important; temperature-only control not full BCTS
Ben-David et al	AISTATS 2010	https://proceedings.mlr.press/v9/david10a.html	Abstract and search excerpts	General domain adaptation impossibility predates ambiguity
RLSbench	ICML 2023	https://proceedings.mlr.press/v202/garg23a.html	Abstract/repo search excerpts	Relaxed label shift benchmark, not run
Monitoring Risks in TTA	NeurIPS 2025	https://proceedings.neurips.cc/paper_files/paper/2025/hash/746960ad49ddb47248970a0e1404230c-Abstract-Conference.html	Abstract and indexed excerpts regarding informative proxy assumption, not full-text proof audit	No claim theorem disproven; proxy separability is material
Logit-Adjusted TTA	WACV 2026	https://openaccess.thecvf.com/content/WACV2026/papers/Weerasinghe_Logit-Adjusted_Test-Time_Adaptation_under_Partial_Class_Imbalance_WACV_2026_paper.pdf	Indexed search excerpts	Known imbalance failure, no direct reproduction
Kossen et al Active Testing	ICML 2021	https://proceedings.mlr.press/v139/kossen21a.html	Abstract and indexed excerpts	Label-efficient weighted risk evaluation established
Sawade et al Active Comparison	NeurIPS 2012	https://proceedings.neurips.cc/paper/2012/hash/92fb0c6d1758261f10d052e6e2c1123c-Abstract.html	Abstract	Direct overlap with fixed-budget comparison
Discordant pair analysis	Scientific Reports 2023	https://www.nature.com/articles/s41598-023-48017-4	Indexed excerpts	Direct disagreement sampling overlap; reject novelty
Active model selection	Machine Learning 2024	https://link.springer.com/article/10.1007/s10994-024-06603-1	Indexed excerpts	Direct variance-minimization overlap


## Round7 updates (authoritative current registers in source folders)

<!-- 06_ideas/P55R7_SELECTION.md -->
# Round7 opportunity review
Selected MEE gradient metric stress test from source. Geometry and input invariance have established mathematical foundations. Keep diagnostic only, reject covariance pruning standalone after failed utility screen. Other opportunities: target-subgroup-dependent harm of MEE versus clean rare samples (known data valuation overlap, not tested); train-time representation drift versus physical perturbation scale (no gap yet). No new vetted ideas counted. Avoid relabeling coordinate-invariant norm as new method. Next prioritize official reproduction or broader portfolio with realistic data and nearest-art coverage before new methods.


<!-- 07_hypotheses/P55R7_HYPOTHESES.tsv -->
ID	Question	Hypothesis	Falsifier	Disposition
H-067	RQ-022	Wide anisotropic scaling alters bottom gradient quintile despite function equivalence	Mean Jaccard >.8 in either family or logit error >=1e-9	Supported scoped .539291/.526831
H-068	RQ-022	Uniform and orthogonal controls preserve Euclidean ranking	Mean Jaccard <.99 in either family	Supported all 1
H-069	RQ-022	Covariance quadratic form preserves ranking under affine maps	Jaccard <.99 or max relative error >=1e-8	Supported all 1, max 4.672e-15; classical
H-070	RQ-022	Covariance pruning improves accuracy vs matched alternatives	Mean gain <.01 or lower CI <=0 in either family	Rejected vs random -0.0075/-0.002546; selection precision near zero


<!-- 08_theory/P55R7_THEORY.md -->
# Coordinate dependence of a sample-selection score
For invertible D, z=Dx, f_D(z)=f(D^-1 z), with the first affine weight W_D=WD^-1 and unchanged bias. Logits, noisy CE loss, confidence and predicted labels are identical at corresponding samples. By the chain rule g_z=D^-T g_x. Thus ||g_z||^2=g_x^T D^-1 D^-T g_x; unequal feature scaling can alter rank, though scalar-times-orthogonal D preserves ordering. Example g1=(1,0), g2=(0,2); D=diag(.1,10) changes their norms 1,2 to 10,.2. If both are in a high-loss confidence candidate set, gradient ordering reverses. This concerns fixed function and fixed candidate set, not training-path equivalence or images with a fixed meaningful pixel metric.
For empirical covariance S of reference perturbations, S_z=D S D^T, g_z^T S_z g_z=g_x^T S g_x. This scalar is the first-order expected squared loss change for zero-mean perturbations with covariance S, not actual finite-perturbation robustness or noise probability. S may be singular; proof requires no inverse of S. A diagonal covariance also transforms correctly under coordinate-wise rescaling and permutation but not arbitrary rotations. Full covariance costs O(d^2) storage and naive O(nd^2) scoring, so no efficiency claim. This is classical covariance propagation. Invariance does not imply good noise detection or useful pruning.


<!-- 14_findings/REGISTRY.md -->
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


<!-- 15_negative_results/STATUS.md -->
No new empirical negative results yet; observed historical overfit and loss implementation bug are not failed candidate experiments. Preserve all actual failures as they occur.

P0 engineering failures: initial venv lacked scientific stack; remedied locally. Final missing PyKAN/PennyLane, hybrid smoke blocked; no hypothesis rejected. Both attempt logs preserved.

P1: corrected ENS does not improve all metrics; sensitivity and Brier worsen in surrogate; best weighted-loss epoch often nearly all-negative; row inclusion not uniform improvement; pip install target failed. Historical QNode and full hybrid not reproduced. Do not hide nulls.

P2: simple Fourier replacement and additive residual novelty blocked by close prior art; fixed pair model cannot recover pure triple by construction; offset not better than unweighted in low-prevalence pilot and lowers BA at .5. No failed training run after final script; initial command session unavailable and null task string was changed to null_signal to avoid pandas NA parsing, reran full suite.

P3: centered spline not consistently better; correct polynomial basis and OLS do not prevent structural divergence; oracle succeeds only with provided structure; no universal quantum-head superiority; in-band high frequency poorly learned by fixed-budget Bloch; scalar restriction helps linear target but hurts rank2; combined ILPD preprocessing not consistently better than raw. These are scoped negative results, not architecture rejection universally.

P4: naive novelty claims (interaction ambiguity, consensus/abstention alone, Fourier conversion, classical ellipsoid and acquisition identities) overlap prior art; conservative two-group intervals nearly always abstain for true pair at rho .99/.999 (fixed design). No candidate performance results.

P5: RCSC fails strong profile/coordinate controls, bootstrap raw norm has 0 joint coverage, centered variant conservative; joint pivot small utility gain but wider intervals; near-threshold power poor. SIA minimax fails decision utility vs target-A/D, exchange can worsen decisions. IWMB and directional variant fail ARD/group lasso, true weak signal shrunk. Hidden interaction shows fixed-class certification cannot support true Q structural inference without approximation/overlap assumptions. No freeze, no novelty. All raw outputs retained.

P5.2: exact-class bounds often abstain; wrong smoothness creates false certificates, affine cutting plane improves width but not decisions over nearest, optimizer not fully converged, bank disagreement not better than strong discrimination and suffers held-out gate mismatch. No new method advanced.

P5.3: sign-reversal-only misses monotone cancellation; known-logit LRT rejects removable nonlinear ordinal null (not false positive under own null); universal likelihood baseline conservative, maximin selection not consistently better, weak cycles demand thousands of labels per cell. Zero empirical ordinal rejection on selected nulls not universal proof. Weighted correction not superior to unweighted in reported case; affine augmentation not superior to raw ILPD and is metric-equivalent. Direct same-null psychological measurement methods not reproduced, novelty unresolved. Initial tool execution with streaming option failed before file creation; reran without streaming. One logistic LRT fit flagged optimizer non-success; raw output retained. No protected evaluation.

P5.4: M025 fails plausible sample gate; full-data order-union ties weak-cycle power; 20/80 not consistent. Missing cells and 6/10-dimensional selected context sparse signal produce low power. Posterior mass threshold has 53.33% null rejection, not calibrated or BCC. Exact stratified adaptation fails weak/rare; marginal pooling tests wrong estimand when used for conditional conclusion. Direct prior-art reproduction incomplete. No P6.

P5.5-RP: original A timeout (5 seeds no saved metrics), reduced protocol not original gate; group-balanced RF loses strongest full/representative controls and collapses correlated difference signal. B fails 15% gate, rare worsens and intervals undercover; all-budget baseline erases some gains. Direct prior art/repositories not reproduced. No method freeze.

P55R2: M034 misses 15% gate; first Digits calibration bias invalid due constant first pixel; preserved then corrected posthoc. All source fits max-iteration warning, nonlinear optimizer statuses recorded. Pair residual cancellation refutes global-optimality inference. No deep/LLM or prior-art reproduction.

P55R2 followup: 0/150 nonlinear optimizer success flags; all finite-budget iteration-cap outcomes.

P55R3: available-case moment fails 15% gate vs polynomial ridge; correlated bits invalidate universal co-observation necessity; real Wine/ Digits mixed even after exact balancing; initial finite-sample mask rates unequal, preserved; PRIMO/StableMiss not reproduced.


P55R4: genuine plasticity degradation not induced on average; frozen NTK is classical, not cost matched; ranking delta vs exp5 bootstrap crosses zero. Direct official replication blocked, limited full-text/source coverage. No G6/P6.


P55R5: below-fresh plasticity gate fails both regimes; 20-step pilot outranks frozen NTK, full rollout faster in median CPU timing. Official clone DNS, no exact stochastic OR evaluation. No novelty, no G6.


P55R6: TENT harm gate fails in near-ceiling digits control; ambiguity and disagreement sampling overlap classical impossibility/active comparison; no official risk monitoring or RLSbench reproduction; no novelty.


P55R7: covariance score invariant but matched utility fails in both families, mostly clean samples deleted; no actual MEE filtering reproduction. No standalone method. See failure modes and report.


<!-- 16_contributions/STATUS.md -->
Potential directions T1 dequantization; T2 identifiable higher-order interaction; T3 small-data reliability. No established novelty, Q1 contribution or final selection; P2/P3 gate. Mathematical equivalence and chain rule are diagnostic, not new theorems.

P0: no new contribution claim. Initialization findings are engineering evidence only.

P1: methodological audit and exact classical gate identity, no validated novelty or Q1 contribution. Possible Fourier head and attribution decomposition probes, to be investigated P2/P3.

P2 no contribution cleared. Candidate structural recovery under small-data/dependence/composition remains open, not novel by assertion. H001/006/007 basic forms are prior art.

P3: strongest discovery candidate is quantifying weak interaction identifiability and uncertainty-aware structural recovery; generic ambiguity already known (ICLR 2024 Rashomon). Two-point Gaussian illustration and scalar projection bound are diagnostic, not novel theorems. P4 must narrow differentiator and design tests with existing uncertainty/interaction baselines. No Q1 claim.

P4: possible contribution portfolio: certified reference interaction learning under weak identification with demonstrable improvement over exact profile/Scheffe; feasible structural information acquisition beyond OED; challenger mixed functional basis. None cleared novelty or confirmed. Benchmark/negative-result pivot if all fail.

P5: no candidate advanced. Existing discoveries (aliasing, decision/variance mismatch, within-class vs reference ambiguity) are scoped exploratory/theoretical observations, not novelty-cleared contributions. Pivot to approximation/support-aware structural inference only if prior art and strong controls allow; alternative bounded negative-result paper. No Q1/A* acceptance guarantee.

P5.2 smooth bounded hidden-world and finite-grid reference contrast benchmark are reproducible cautionary findings. Coupling bounds and optimal recovery principles known; no novelty-cleared contribution. Consider bounded discovery report only after targeted full-text review, broader benchmarks and explicit independent confirmation protocol.

P5.3 conditional candidate: finite-sample calibration-invariant structural audit with sparse cancellation witnesses, against implemented controls; direct same-null literature threatens novelty and is not yet reproduced. B/C validity controls. No confirmed contributions or P6 freeze.

P5.4: preserve null-closure tie impossibility, stratified versus marginal estimand counterexample, exact conditional context audit, and deterministic learned-model surface witnesses as scoped insights/controls. No confirmed independent novelty or Q1/A* method; M025 not advanced, no frozen contributions.

User approved radical pivot + benchmark reuse. No contribution cleared; do not conflate approval with novelty or G6 pass.

P5.5-RP: no confirmed contribution. Multiplicity, residual-signal and budget-accounting benchmarks scoped exploratory assets; classical identities and targeted prior-art review do not clear novelty.

P55R2: no confirmed contribution. Gauge and cancellation diagnostics classical/limited; M034 misses gate, no freeze.

P55R3: scoped observation-order diagnostic and mathematical counterexample, no novelty clearance or confirmed independent contribution. No freeze.


P55R4: finite-horizon moment-matched ambiguity demonstrated within quadratic GD; classical spectral filtering overlap unresolved. Frozen NTK forecast numerical screen passed but no new method/confirmed contribution, no actual plasticity-loss benchmark or equal-cost advantage. G6 not passed.


P55R5: additive stochastic ambiguity supported in classical model; no confirmed contribution; stop standalone frozen-NTK tuning. G6 NOT PASSED.


P55R6: no cleared contribution. Two-world and paired audit diagnostics retained, not novel. G6 NOT PASSED.


P55R7: classical chain-rule/covariance geometry confirmed, no novel contribution or practical advantage; G6 NOT PASSED.


<!-- 17_claim_evidence/CLAIM_EVIDENCE.md -->
# Claim-evidence matrix
| Claim | Evidence | Status |
|---|---|---|
| One qubit, no inter-qubit entanglement | cells22/30 | static confirmed |
| ENS after reduction | cells28/38/41 and covariance identity | static confirmed |
| Saved accuracy .8198 | cell43 | historical, unverified reproduction |
| Quantum helps recovery | none | untested |
| Q1 novelty | none | untested |
| Clinical deployment or quantum advantage | none | unsupported |
No stronger claim than evidence permits.

P0: original preprocessing executable on synthetic input and original focal backward finite — smoke_results.json, scoped engineering evidence only. Full model and original performance remain unverified. No new scientific claim.


P0-DATA-001: compatibility of supplied data with legacy preprocessing verified; no exact historical bytes or performance claim. F-020 documents exclusion discrepancy, not causal evidence of bias.

P1: historical table accuracy/F1 not independently reproduced; original protocol no-leakage claim unresolved at patient/exclusion level. F-022–030 supported by P1 report and raw files within stated scope only. Circuit equivalence not quantum advantage; surrogate performance not historical test; interpretation claims require missing scripts and independent validation.

P2 F031–033: literature matrix URLs and access depths; scoped evidence of overlap, not exhaustive absence of novelty. F034–038: synthetic dev scripts/metrics; no matched model superiority, no causal inference, product-grid reference only. F039 WDBC dev only, no clinical claims. G3 conditional.

P3 F040–042 corr_metrics/components/splits, scoped matched simulation only; centered structure total error is centered reference prediction error. F043–044 alias_bounds/alias_fit/counter_metrics/conditional_bayes and theory; two-point testing bound and finite n, not generic impossibility. F045–046 fourier_check/head_metrics; fixed scalar reconstructed gates, no QNode/quantum advantage. F047 width_metrics and Gaussian derivation; fixed linear projection only. F048 ilpd_metrics/predictions, historical holdout not evaluated. F049 P3_PRIOR_ART, targeted abstracts, no novelty clearance. G4 conditional.

P4 F050: P4_PRIOR_ART.tsv access-depth tracked; no exhaustive novelty. F051: analytic Gaussian conditional residual argument and alias_optimized.csv; scope two-point only. F052/F054: P4_THEORY.md and theory_check.json numerical identities, known methods. F053: certificate_sanity.csv fixed design exact model, not real data calibration or candidate gain. M017–021 proposed only, no claim superiority.

P5 F055–057: a_intervals, a2_intervals, a*_binomial_ci, boundary_metrics, common.py; exact assumptions, development only, no RCSC superiority. F058 h011_diagnostic/summary, no advantage beyond standard uncertainty proxy. F059–060 b/b2_metrics/selections,b3_conditional; covariate-only synthetic selection, no patient acquisition or novel OED. F061 c/c2_metrics/arrays,c3_fixed_penalty; equal span/grid count, unequal compute, no universal architecture conclusion. F062–063 P5_THEORY.md, hidden_metrics/summary, exact two-world bound + scoped counterexample; no model-free clinical inference. F064 P5_PRIOR_ART.md, targeted snippets not systematic. No protected confirmation or new method freeze.

P5.2 F065–066 P52_THEORY.md and hidden.csv: scoped two-world smooth bounded proof and OLS counterexample, no clinical inference. F067 intervals.csv, F068 round2.csv/solver/guarded: fixed signed grid contrast, known class/noise; not whole interaction norm; no utility or novelty advancement. F069–070 acquisition.csv/selected/oracle_knapsack: analytic testing error for fixed alternatives, not actual learned predictions or data acquisition. F071 P52_PRIOR_ART.md: targeted access only. No protected confirmation.

P5.3 F072 registry/hash check. F073–075 ordinal_truth.json, ordinal_metrics.csv, ordinal_universal.csv, ordinal_extended.csv, paired_screen.csv, theory: independent binomial grid null, exact rational witness; no causal or continuous-domain inference, no superiority over unreproduced direct prior art. F076–077 transport_population/metrics and theory: exact prior shift with fixed reference, finite ridge pilot. F078 geometry_checks/metrics/predictions: same dev data, affine L2 only. F079 literature audit targeted, candidate conditional, not novelty clearance.

P5.4 F080 prior art access log (not exact reproduction). F081 P54_THEORY proof, finite distinct tuples. F082–083 grid.csv/summary/paired.csv, exact assumptions and 720 nulls; posterior threshold diagnostic only. F084 high.csv/summary, selected contexts. F085 strat_replay/fresh and paired, conditional exact convolution, limited development. F086 P54_THEORY + strat_fresh, marginal vs conditional estimand. F087 model_audit.csv/metrics rational witnesses, fitted score queries only. F088 P54_REPORT, no P6, no protected test, no method novelty.

P55 F089–095: verify manifest, P55_PRIOR_ART.tsv, P55_IDEA_BANK.tsv, P55_THEORY.md, P55_REPORT.md; A a_metrics/a_predictions/a_paired, reduced pilot only; B b_metrics/b_allocations/b_summary and b_all_budget controls; synthetic contrast not coherent model ranking; no general superiority or novelty.

P55R2 F096–102: manifest, P55R2_PRIOR_ART, P55R2_IDEA_BANK, P55R2_THEORY, P55R2_REPORT, 12_experiments/P55R2/{PROTOCOL,metrics,gauge_checks,predictions,splits,warnings,followup/}. Initial biased Digits rows invalid; corrected posthoc only. No deep-net or novelty claim.

P55R3 F103–109: P55R3_PRIOR_ART, IDEA_BANK, THEORY, REPORT and 12_experiments/P55R3/{PROTOCOL,exact.json,synthetic.csv,mask_counts.csv,real.csv,real_balanced.csv,sign_test.csv,splits*.json,FOLLOWUP_PROTOCOL}. Scope MCAR independent bits, artificial masks, posthoc controls; no full PRIMO reproduction/novelty.


P55R4 F110–117: input_read_inventory.tsv, P55R4_PRIOR_ART.tsv, THEORY, REPORT, PROTOCOL_EXACT/NEURAL, exact.csv/exact_pairs.csv/weights.csv, neural.csv/neural_paired.csv/neural_splits.csv, posthoc_* and reproduction/failure ledgers. Scope deterministic GD and small fixed probe MSE; no direct external reproduction or generalization/mitigation claim.


P55R5 F118–124: P55R5_PRIOR_ART, PROTOCOL/STOCH_PROTOCOL, run.py, raw.csv, fresh_pairs.csv, summary.csv, paired_metrics.csv, stoch_exact.py, stoch_exact.csv, stoch_pairs.csv, logs, failure/reproduction ledgers and THEORY/REPORT. No genuine plasticity-loss or expected neural SGD gain claim; conditional batch forecast only, no novelty.


P55R6 F125–131: P55R6_PRIOR_ART.tsv, THEORY, PROTOCOL, exact.py/exact.csv/exact.log, audit.csv, neural.py/neural.csv/neural.log, failure/reproduction ledgers and report. Exact two-world theory, simulated audits and independent real-label digit resampling only; no official TTA reproduction or universal claim.


P55R7 F132–138: P55R7_PRIOR_ART.tsv, THEORY, PROTOCOL, run.py, run.log, invariance.csv, candidate_scores.csv, retrain.csv, summary/bootstrap CSV, reproduction/failure ledgers and report. Fixed-function rank dependence only, no official benchmark or superiority claim.


<!-- 18_decision_history/DECISION_LOG.md -->
# Decision log
D-001 INIT: C+D, B early, A after evidence; pending user approval. Revisit P1/P3/P5. D-002 preserve upstream; target 404, no push. D-003 historical test not independent; legacy/corrected pipelines separate. D-004 stop G0 per V3.1. D-005 handoff V1.1 reconstruct prior outputs from conversation and original files, retain plan/no phase advancement, recheck remote main unchanged; fix graph references using exact CSV and F-006 alias ambiguity. No new experiments or budget commitment.

D-006 G0 approved by user 2026-12-09; retain C+D/B/A. D-007 use temporary CPU venv and synthetic smoke only; no unsafe bootstrap, exact lock not claimed. D-008 scoped G1 readiness documented with blockers, no P1 until requested; local RKB snapshot due destination 404. Revisit when exact data/deps/access available. No remote write.


2026-12-09: register user CSV as DS-001 candidate; preserve exact bytes locally; retain legacy code and record mapping discrepancy; do not change exclusions or commence P1 automatically. G1 remains scoped.

D-P1-01: Continue scoped CPU audit, replace unavailable hybrid with explicit MLP control; no upstream edits. D-P1-02: reserve historical holdout, compare inclusion only in shared development train; no independent test claim. D-P1-03: freeze exploratory corrected baseline and preserve negative results, conditional G2; exact hybrid rerun pending dependency and source resolution. No automatic P2.

P2 D-006 Refine: demote generic quantum/Fourier replacement and calibration as novelty; compare prior art and retain controls. D-007 Continue: neutral structure benchmark with fixed product reference, known posterior and separate seeds; choose 4D, 9 nodes, 3 seeds, 3 sizes, no independent test. D-008 Reject BUPA disease-label use; add WDBC generic dev only; no test prediction. D-009 G3 conditional: full-text/citation chain and dependency gaps remain; P3 only on request.

D-P3-01 Continue matched simulation and protect historical/reserved/confirmation tests. D-P3-02 Refine after primary results: run OLS/oracle controls (post-hoc) to isolate shrinkage from weak information. D-P3-03 Demote generic Fourier/quantum and generic interaction ambiguity novelty; prioritize identifiability-aware structural uncertainty with spectral challenger and calibration validity control. D-P3-04 G4 conditional: repeatable signal but no final selection; high-d/noise, dependent references, closest prior art full text, exact hybrid and stronger controls pending. No upstream changes. P4 only on request.

P4 G5 conditional (2026-12-09): select max 3 tracks RCSC/SIA/IWMB, defer M019/020, reject generic novelty; prior art overlaps require exact classical and matched baselines. 36 ideas, 12 hypotheses; no upstream or protected data changes. Cap initial P5 20 CPU core-hours estimated, no GPU; no transition without request.

P5 G6 Pivot/review (2026-12-09): after two rounds, A RCSC fails strong profile, B SIA fails OED, C IWMB fails ARD/group. Reject standalone novelty claims, retain controls. Post-hoc diagnostics/near-threshold and hidden counterexample strengthen scope limitation. H023–025 candidate directions; do not enter P6 without explicit new evidence/approval. Alternative stop method pursuit and report bounded null results. No upstream changes; no protected tests.

P5.2 G6 stop/review: explicitly authorized scoped pivot, replicated smooth bounded ambiguity; exact same-class LP and affine controls, post-hoc cutting plane and oracle DP. H023 scoped mechanism, H024/H025 failed advancement; no candidate selected. Stop automatic method pursuit in this direction. Next user decision: discovery-driven negative-result/benchmark research with genuinely distinct contribution or new pivot. No P6, no protected tests or remote writes.

D-P53-01 User authorized discovery reassessment. Three tracks: ordinal, prior-shift, affine geometry. Preserve all previous negative results. D-P53-02 Add posthoc universal and 3/5 grid extension after first evidence; maximin not advanced. D-P53-03 Keep ordinal witness for targeted direct prior-art comparison only; other two validity controls. G6 conditional research continuation, not P6; reject if direct prior art matches or label budget unrealistic. No upstream writes or protected test scoring.

2026-12-09 P5.4 G6: user authorized targeted reassessment. Verified P53; implement full-data same-null controls; stratified replay added posthoc following weak high-dimensional results; fresh Simpson adversary and ILPD deterministic audit. No advancement; stop SOWT standalone branch, keep stratified conditional control only. Direct reproduction blocked; no P6/P7, no upstream changes. No further tuning without materially distinct gap or direct paper/code access.


## 2026-12-09 — User-approved strategy transition
User agreed to B Radical Method Pivot with reuse of A Discovery & Benchmark, requested cumulative handoff for new chat. Next P5.5-RP (handoff label). G6 remains failed; no method freeze, no protected evaluation, no remote writes. Packaging only.

2026-12-09 P55: Pivot / Reject standalone M032/M033. Both fail strongest controls; A full protocol timeout reduced pilot, B fails prospective gate and budget falsifier. G6 not passed. Preserve benchmark assets, defer TFM until exact direct comparisons/access. No P6 or freeze.

P55R2: user continued; selected one model-merging track before outcomes, 15% gate failed, M034 not advanced. Preserve initial bias bug and posthoc corrected matched-budget + nonlinear controls. No P6/P7, no upstream writes.

P55R3: Continue authorized; discovery-first single track, prospective diagnostic passes but estimator gate fails. Posthoc balanced mask and oracle sign test retained, no independent confirmation. Reject standalone M037; preserve scoped mechanism. G6 not passed, no P6/P7/upstream writes.


## Cập nhật V3.3 — 09/12/2026
User phê duyệt P5.5-RP Round 4 Prior-Art-Driven Scientific Breakthrough Search. Round 3 hoàn tất; 109 findings, 53 hypotheses, 79 ideas. Round 4 chưa bắt đầu; G6 NOT PASSED. V3.3 kế thừa V3.2 và thêm mục 23, không thay đổi kết quả nghiên cứu hay protected splits. Xem RESEARCH_STATE.md và 22_next_actions/NEXT_ACTIONS.md. Tài liệu lịch sử phía trên giữ nguyên. Không có thực nghiệm mới, không remote write. Kaggle dự kiến khoảng 17 × 5 CPU sessions theo V3.2, chưa xác minh quota/token/job; không coi là tài nguyên đang khả dụng.


P55R4: one new optimization track selected after targeted literature. A supported, B numeric screen passed, but novelty/cost/actual plasticity loss not cleared. Refine only via official reproduction and genuinely new evidence, else pivot. No freeze, G6 not passed, no P6/P7. No remote writes.


P55R5: user requested continue. Agent selected two scaled regimes, 8 seeds each and stochastic exact control. Both neural gates fail; additive noise gate scoped pass. Decision Pivot/Pause standalone forecast; official source now visible but clone blocked. No G6 or P6; next direct official source replication only if feasible and scientifically justified, otherwise distinct prior-art gap.


P55R6: Pivot from plasticity executed. Reject classical ambiguity/disagreement estimator as standalone; TENT harm control fails; defer sequential extension pending nearest-art and source audit, otherwise pivot. G6 NOT PASSED; no protected holdout, no P6/P7.


P55R7: independent noise-label geometry screen chosen by agent. Primary coordinate test passes; matched utility fails; reject standalone M049, retain M048 diagnostic. No G6/P6. Need realistic reproduction and substantive gap, not endless invariance controls.


<!-- P55R8 latest registry updates -->
<!-- 05_research_questions/REGISTRY.md -->

RQ-023: robustness of UCAR moment transport under anchor-dependent underreporting on real-label data. Scoped population violation verified, practical harm not supported; established caveat and no novelty. Pause.


<!-- 14_findings/REGISTRY.md -->

## P55-RP Round 8
F-139: Round7 input 480/480 hashes verified; three candidate topics compared, DAMS code/formula inspected, local DNS failure, independent reproduction only.
F-140: Main screen 360 cells/2520 rows, UCAR paired mean gains -.000362/.004706/.000762/.005649 (bern1/2, diabetes/RAND), H71/72 fail; same-mask controls pass.
F-141: Main real-label anchor-dependent MAR cross-error increase max .01862/.02680; H73 and H74 fail; no meaningful harm to source established.
F-142: Always-observed synthetic anchor trivializes redundant feature benchmark; separate post-screen Figure2a protocol locked before new execution.
F-143: Figure2a 760 cells/3040 rows; eps .10/.90 gains .1914/.2001 and .0195/.0710; qualitative reproduction, strict joint gate fails confounded eps .10; all oracle gaps and null controls pass.
F-144: Fixed empirical population exact UCAR/same moment transport residual <=1.53e-13; MAR cross residual .04758/.05907 and Gram residual .2151-.3039; known assumption violation.
F-145: Population MAR excess relative to oracle diabetes .00427/.00610, RAND .00058/.00023; H76 fails joint gate; all MAR adjustments improve source, no meaningful source harm.
F-146: G6 NOT PASSED; no novel candidate, official run or natural missingness shift validation; pause standalone branch, preserve controls and failures; no protected evaluation or freeze.


<!-- 15_negative_results/STATUS.md -->

P55R8: H71–H74 fail main screen, H75 Fig2a strict joint gate partial/fail, H76 population joint gate partial/fail. First synthetic screen has always-observed anchor confounder; documented and separate reproduction. No natural deployment failure or novelty; official clone DNS blocked.


<!-- 16_contributions/STATUS.md -->

P55R8: bounded independent reproduction, established conditional misspecification; no new contribution. G6 NOT PASSED.


<!-- 17_claim_evidence/CLAIM_EVIDENCE.md -->

P55R8 F139–146: P55R8_PRIOR_ART.tsv, P55R8_THEORY.md, P55R8_REPORT.md, PROTOCOL.md, FIG2A_PROTOCOL.md, POPULATION_PROTOCOL.md, run.py/figure2a.py/population.py, raw.csv, paired.csv, diagnostics.csv, summary.csv, bootstrap.csv, fig2a_raw.csv/fig2a_summary.csv, population.csv and logs, ledgers. Scoped artificial missingness only, no real deployment or novelty claim.


<!-- 18_decision_history/DECISION_LOG.md -->

P55R8: agent selected DAMS over selective classification and harmful shift detection; three independent code batches executed, initial anchor confounder diagnosed. Partial qualitative reproduction but practical and novelty gates fail. Pause this branch absent new evidence; no G6/P6/P7/freeze.


<!-- 11_methods/REGISTRY.md -->

P55R8: M051 existing Zhou closed-form moment transport (source/target/both Gram), M052 existing non-parametric remask, M053 finite-empirical-population diagnostic, all controls only, no proposed/frozen method.


<!-- 09_datasets/REGISTRY.md -->

P55R8: sklearn diabetes (442 real-label rows), statsmodels RAND HIE (20190, log1p physician visits, real labels, possible subject repetition), two published synthetic generators. Artificial masks, repeated random disjoint row splits within each seed; no natural shift or subject-level evaluation. No project protected datasets touched.


<!-- 07_hypotheses/P55R8_HYPOTHESES.tsv -->
ID	Question	Hypothesis	Falsifier	Disposition
H-071	RQ-023	UCAR combined adjustment improves normalized MSE by >=.01 both synthetic regimes	Either mean gain <.01	FAIL -.000362/.004706; always observed anchor trivializes bern1
H-072	RQ-023	UCAR combined adjustment improves nMSE >=.01 both real label datasets	Either mean gain <.01	FAIL .000762/.005649
H-073	RQ-023	At least one MAR direction per real dataset cross-error >UCAR+.05 and gain lower	Any dataset fails joint criterion	FAIL cross error increases max .0186/.0268
H-074	RQ-023	At least one MAR direction in each real dataset gain <=-.01	Any dataset fails	FAIL; no average practical harm at threshold
H-075	RQ-023	Fig2a reproduction at eps .10/.90 each gain >=.05, gap to oracle <=.03, eps .5 difference <=.01	Any of six conditions fail	PARTIAL/FAIL joint; bern2 .10 gain .0195, all other criteria pass
H-076	RQ-023	Population exact UCAR/same moment residual <=1e-10, each real dataset has MAR cross residual >.02 and excess >.001	Any dataset fails joint criterion	PARTIAL/FAIL; exact control and cross residual pass, RAND excess <.001 in both directions


## Round9 update (supersedes old excerpts)
<!-- 05_research_questions/REGISTRY.md -->
# Open questions
RQ-001 What nontrivial property remains beyond classical equivalent? RQ-002 Where do feature interactions arise in scalar composition? RQ-003 How much historical gain is explained by protocol/objective? RQ-004 Can identifiable interaction recovery improve small-data learning? RQ-005 How do supervised compression and preprocessing alter interpretability? No gap verified yet; P2 full review.

P2 RQ-006: under what conditions does predictive generalization diverge from reference-structure recovery in small correlated data? Distinguish reference extrapolation, regularization, model misspecification, and finite sample effects.

P3 RQ-007: can residualized information/uncertainty intervals identify when interactions are not learnable without extra assumptions? RQ-008: how can acquisition or justified structural prior improve recovery under weak overlap without oracle leakage? Compare Rashomon/FISC and existing concurvity diagnostics.

P4 RQ-009: can certified, narrower block uncertainty give useful abstention beyond classical profile/Scheffe at controlled family error? RQ-010: can cost-constrained contrast acquisition improve structural decisions over optimized OED? RQ-011: can a matched information-aware mixed functional basis improve reference recovery beyond tuned ridge/ARD while preserving predictive error?

P5.2 RQ-007: scoped support/approximation ambiguity supported; open whether a distinctly novel and practically usable estimand-aware certificate exists beyond optimal recovery. Current candidates rejected; no automatic continuation.

P5.3 RQ-012: can calibration-invariant nonremovable structural tests use sparse witnesses, control finite-sample error and scale beyond exact order enumeration while beating direct ACM/monotonic linear model methods? RQ-013: separate risk and logit contrasts under exact prior shift (control). RQ-014: quantify metric changes from affine feature augmentation (control).

P55 RQ-015: schema multiplicity and shortcut reliance under shift; scoped signal, group mitigation rejected. RQ-016: multi-target label-budget allocation; minimax candidate rejected, full-cost control useful.

P55R2 RQ-017: does local functional contribution matching improve fixed-width merge fidelity beyond canonical and activation controls? Scoped improvement below gate; cancellation limits surrogate. RQ-018: does calibration support alter fidelity at fixed budget? Exploratory corrected pilot.

RQ-019: Can observation policies matching low-order marginals differ in higher-order supervised identifiability? Scoped independent product answer yes; empirical utility not universal; novelty unresolved.


RQ-020: Can identical one-step metrics hide distinct finite-horizon trainability, and can residual-aware forecasts outperform strong matched-cost controls in real plasticity-loss regimes? First part scoped yes, latter pending.


P55R5 RQ-020 follow-up: matched additive noise diagnostic supported, long stream below-fresh and practical forecast gates fail. Do not repeat M041/M043 absent new evidence; official SCR reproduction or new question next.


RQ-021: Can unlabeled TTA distinguish correction-beneficial and correction-harmful worlds; can limited labels resolve paired risk? Scoped ambiguity and disagreement auditing supported, both classical; sequential extension unverified.


RQ-022: Does a fixed-function coordinate transformation alter Early Cutting gradient selection, and does an invariant covariance metric improve matched pruning? Scoped sensitivity yes, utility no.


RQ-023: robustness of UCAR moment transport under anchor-dependent underreporting on real-label data. Scoped population violation verified, practical harm not supported; established caveat and no novelty. Pause.


RQ-024: Does delayed phase-wise versus shared-state ACI improve finite operational reliability under observed temporal dependence? Scoped invalid-interval issue supported, local concealment and superiority gates fail; known overlap, pause.


<!-- 06_ideas/P55R9_SELECTION.md -->
# Round9 opportunity matrix
Three screened domains: (1) adaptive model selection/evaluation bias (high significance, mature adaptive testing and previous active comparison overlap, no accessible official benchmark); (2) temporal uncertainty calibration beyond exchangeability (important, established methods, real data accessible); (3) multi-horizon delayed feedback (specific alternative recursions in recent source/paper, real time series immediately available, low implementation cost, known local/finite interval issues, high novelty risk). Choose bounded comparison of (3) with (2) controls, no method proposal. No new vetted ideas. H77/81 pass; H78-80 fail. Follow-up H82-84 fail. Known fallback issue directly overlaps Scientific Reports solar audit. Pause branch, not repeated tuning.


<!-- 07_hypotheses/P55R9_HYPOTHESES.tsv -->
ID	Question	Hypothesis	Falsifier	Disposition
H-077	RQ-024	h=1 identical; telescoping residual <1e-10	Any mismatch	PASS exact arrays; max 2.415e-15
H-078	RQ-024	>=8/16 phase runs global operational coverage >=.85 and min30 <=.70 across >=2 datasets	Fewer than either threshold	FAIL 0/16
H-079	RQ-024	Shared state local shortfall improves >=10%, score increase <=2%, >=3 dataset means improve	Any criterion fails	FAIL -3.10% local gain, -1.13% score change, 2 datasets
H-080	RQ-024	Shared state improves selected simple score >=5%, no coverage gap increase, >=3 datasets	Any criterion fails	FAIL .81% score gain, gap -5.73pp, 1 dataset
H-081	RQ-024	Raw invalid rate >5% in >=2 selected phase runs on distinct series	Fewer	PASS 10/16, 4 series
H-082	RQ-024	Projected pooled >=5% score gain vs phase fallback, no gap increase, >=3 datasets	Any criterion fails	FAIL 4.20% gain, gap -.58pp, 4 datasets
H-083	RQ-024	Output-clipped pooled same thresholds as H82	Any criterion fails	FAIL 3.72% gain, gap -2.49pp, 4 datasets
H-084	RQ-024	Validation-selected best finite >=5% gain vs simple, no gap increase, >=3 datasets	Any criterion fails	FAIL .63% gain, gap -1.63pp, 2 datasets


<!-- 08_theory/P55R9_THEORY.md -->
# Delayed conformal recursion and finite output diagnostic
At forecast origin t, let e_t be miscoverage of interval targeting t+h. Phase-wise recursion a_t=a_{t-h}+gamma(alpha-e_{t-h}); pooled recursion a_t=a_{t-1}+gamma(alpha-e_{t-h}). In a phase with m updates, a_end-a_start=gamma(m alpha-sum errors); pooled same identity over all updates. h=1 identical. These are existing mechanisms, no novel theorem. With full-line intervals F and empty intervals E, and a finite fallback preserving all other predictions, raw minus operational coverage = [sum_{t in F}(1-cover_fallback_t)-sum_{t in E}cover_fallback_t]/N. This deterministic bookkeeping identity does not imply an operational coverage guarantee. Projected state and output clipping change the recursion and/or coverage feedback; original proof cannot automatically transfer. A finite bounded interval need not cover arbitrary real outcomes. No scientific novelty claimed.


<!-- 03_literature/P55R9_PRIOR_ART.tsv -->
Work	Status	URL	Coverage	Disposition
Gibbs & Candes ACI	NeurIPS 2021	https://openreview.net/forum?id=6vaActvpcp3	Indexed abstract	Foundational adaptive calibration
Zaffran et al AgACI	ICML 2022	https://proceedings.mlr.press/v162/zaffran22a.html	Abstract and indexed excerpts	Learning-rate aggregation overlap, not reproduced
Barber et al Beyond exchangeability	2023	https://arxiv.org/abs/2202.13415	Abstract	Known temporal shift, candidate uncertainty calibration
Gibbs & Candes FACI	JMLR 2024	https://www.jmlr.org/papers/v25/22-1218.html	Abstract	Adaptive learning rates, not reproduced
Hallberg Szabadvary	COPA 2024	https://proceedings.mlr.press/v230/hallberg-szabadvary24a.html	Abstract	Multi-step finite-sample coverage overlap
El Halabi & Brandt	arXiv preprint 2026-09-07 v1	https://arxiv.org/html/2609.07251v1	Selected HTML sections 3/4 Alg1-2, phase reindex, 5-8 metrics and limitations; no full appendix audit	Phase-wise update independently implemented; local error and delay already known; no official run
Wang & Hyndman	2026 publication page	https://github.com/xqnwang/cpts/blob/main/paper/cpts.qmd	Unpinned manuscript source lines 2495-2676, 3190-3197; formula, not executable implementation	Shared-state MACP-style two-sided adaptation here, AcMCP not implemented
conformalForecast	R package documentation	https://xqnwang.github.io/conformalForecast/articles/conformalForecast.html	Indexed documentation	R unavailable locally; official code execution blocked
Solar irradiance audit	Scientific Reports 2026	https://www.nature.com/articles/s41598-026-81888-x	Indexed excerpt explicitly reports finite fallback coverage cost	Direct overlap with operational invalid interval issue; no novelty clearance
CopulaCPTS	ICLR 2024	https://proceedings.iclr.cc/paper_files/paper/2024/hash/8707924df5e207fa496f729f49069446-Abstract-Conference.html	Abstract	Joint coverage distinct from per-horizon coverage
ConForME	COPA 2024	https://proceedings.mlr.press/v230/galvao-lopes24a.html	Abstract	Joint coverage overlap; no reproduction
statsmodels data	Bundled data documentation	https://www.statsmodels.org/stable/datasets/index.html	Dataset list + local package arrays	Real observations; not official prior-art benchmark


<!-- 14_findings/REGISTRY.md -->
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


<!-- 15_negative_results/STATUS.md -->
No new empirical negative results yet; observed historical overfit and loss implementation bug are not failed candidate experiments. Preserve all actual failures as they occur.

P0 engineering failures: initial venv lacked scientific stack; remedied locally. Final missing PyKAN/PennyLane, hybrid smoke blocked; no hypothesis rejected. Both attempt logs preserved.

P1: corrected ENS does not improve all metrics; sensitivity and Brier worsen in surrogate; best weighted-loss epoch often nearly all-negative; row inclusion not uniform improvement; pip install target failed. Historical QNode and full hybrid not reproduced. Do not hide nulls.

P2: simple Fourier replacement and additive residual novelty blocked by close prior art; fixed pair model cannot recover pure triple by construction; offset not better than unweighted in low-prevalence pilot and lowers BA at .5. No failed training run after final script; initial command session unavailable and null task string was changed to null_signal to avoid pandas NA parsing, reran full suite.

P3: centered spline not consistently better; correct polynomial basis and OLS do not prevent structural divergence; oracle succeeds only with provided structure; no universal quantum-head superiority; in-band high frequency poorly learned by fixed-budget Bloch; scalar restriction helps linear target but hurts rank2; combined ILPD preprocessing not consistently better than raw. These are scoped negative results, not architecture rejection universally.

P4: naive novelty claims (interaction ambiguity, consensus/abstention alone, Fourier conversion, classical ellipsoid and acquisition identities) overlap prior art; conservative two-group intervals nearly always abstain for true pair at rho .99/.999 (fixed design). No candidate performance results.

P5: RCSC fails strong profile/coordinate controls, bootstrap raw norm has 0 joint coverage, centered variant conservative; joint pivot small utility gain but wider intervals; near-threshold power poor. SIA minimax fails decision utility vs target-A/D, exchange can worsen decisions. IWMB and directional variant fail ARD/group lasso, true weak signal shrunk. Hidden interaction shows fixed-class certification cannot support true Q structural inference without approximation/overlap assumptions. No freeze, no novelty. All raw outputs retained.

P5.2: exact-class bounds often abstain; wrong smoothness creates false certificates, affine cutting plane improves width but not decisions over nearest, optimizer not fully converged, bank disagreement not better than strong discrimination and suffers held-out gate mismatch. No new method advanced.

P5.3: sign-reversal-only misses monotone cancellation; known-logit LRT rejects removable nonlinear ordinal null (not false positive under own null); universal likelihood baseline conservative, maximin selection not consistently better, weak cycles demand thousands of labels per cell. Zero empirical ordinal rejection on selected nulls not universal proof. Weighted correction not superior to unweighted in reported case; affine augmentation not superior to raw ILPD and is metric-equivalent. Direct same-null psychological measurement methods not reproduced, novelty unresolved. Initial tool execution with streaming option failed before file creation; reran without streaming. One logistic LRT fit flagged optimizer non-success; raw output retained. No protected evaluation.

P5.4: M025 fails plausible sample gate; full-data order-union ties weak-cycle power; 20/80 not consistent. Missing cells and 6/10-dimensional selected context sparse signal produce low power. Posterior mass threshold has 53.33% null rejection, not calibrated or BCC. Exact stratified adaptation fails weak/rare; marginal pooling tests wrong estimand when used for conditional conclusion. Direct prior-art reproduction incomplete. No P6.

P5.5-RP: original A timeout (5 seeds no saved metrics), reduced protocol not original gate; group-balanced RF loses strongest full/representative controls and collapses correlated difference signal. B fails 15% gate, rare worsens and intervals undercover; all-budget baseline erases some gains. Direct prior art/repositories not reproduced. No method freeze.

P55R2: M034 misses 15% gate; first Digits calibration bias invalid due constant first pixel; preserved then corrected posthoc. All source fits max-iteration warning, nonlinear optimizer statuses recorded. Pair residual cancellation refutes global-optimality inference. No deep/LLM or prior-art reproduction.

P55R2 followup: 0/150 nonlinear optimizer success flags; all finite-budget iteration-cap outcomes.

P55R3: available-case moment fails 15% gate vs polynomial ridge; correlated bits invalidate universal co-observation necessity; real Wine/ Digits mixed even after exact balancing; initial finite-sample mask rates unequal, preserved; PRIMO/StableMiss not reproduced.


P55R4: genuine plasticity degradation not induced on average; frozen NTK is classical, not cost matched; ranking delta vs exp5 bootstrap crosses zero. Direct official replication blocked, limited full-text/source coverage. No G6/P6.


P55R5: below-fresh plasticity gate fails both regimes; 20-step pilot outranks frozen NTK, full rollout faster in median CPU timing. Official clone DNS, no exact stochastic OR evaluation. No novelty, no G6.


P55R6: TENT harm gate fails in near-ceiling digits control; ambiguity and disagreement sampling overlap classical impossibility/active comparison; no official risk monitoring or RLSbench reproduction; no novelty.


P55R7: covariance score invariant but matched utility fails in both families, mostly clean samples deleted; no actual MEE filtering reproduction. No standalone method. See failure modes and report.


P55R8: H71–H74 fail main screen, H75 Fig2a strict joint gate partial/fail, H76 population joint gate partial/fail. First synthetic screen has always-observed anchor confounder; documented and separate reproduction. No natural deployment failure or novelty; official clone DNS blocked.


P55R9: H78/79/80 fail local and superiority gates; H82-84 fail finite operational score gains. Initial CO2 preflight failure retained; no official run or independent confirmation. Known invalid interval caveat, no novelty.


<!-- 16_contributions/STATUS.md -->
Potential directions T1 dequantization; T2 identifiable higher-order interaction; T3 small-data reliability. No established novelty, Q1 contribution or final selection; P2/P3 gate. Mathematical equivalence and chain rule are diagnostic, not new theorems.

P0: no new contribution claim. Initialization findings are engineering evidence only.

P1: methodological audit and exact classical gate identity, no validated novelty or Q1 contribution. Possible Fourier head and attribution decomposition probes, to be investigated P2/P3.

P2 no contribution cleared. Candidate structural recovery under small-data/dependence/composition remains open, not novel by assertion. H001/006/007 basic forms are prior art.

P3: strongest discovery candidate is quantifying weak interaction identifiability and uncertainty-aware structural recovery; generic ambiguity already known (ICLR 2024 Rashomon). Two-point Gaussian illustration and scalar projection bound are diagnostic, not novel theorems. P4 must narrow differentiator and design tests with existing uncertainty/interaction baselines. No Q1 claim.

P4: possible contribution portfolio: certified reference interaction learning under weak identification with demonstrable improvement over exact profile/Scheffe; feasible structural information acquisition beyond OED; challenger mixed functional basis. None cleared novelty or confirmed. Benchmark/negative-result pivot if all fail.

P5: no candidate advanced. Existing discoveries (aliasing, decision/variance mismatch, within-class vs reference ambiguity) are scoped exploratory/theoretical observations, not novelty-cleared contributions. Pivot to approximation/support-aware structural inference only if prior art and strong controls allow; alternative bounded negative-result paper. No Q1/A* acceptance guarantee.

P5.2 smooth bounded hidden-world and finite-grid reference contrast benchmark are reproducible cautionary findings. Coupling bounds and optimal recovery principles known; no novelty-cleared contribution. Consider bounded discovery report only after targeted full-text review, broader benchmarks and explicit independent confirmation protocol.

P5.3 conditional candidate: finite-sample calibration-invariant structural audit with sparse cancellation witnesses, against implemented controls; direct same-null literature threatens novelty and is not yet reproduced. B/C validity controls. No confirmed contributions or P6 freeze.

P5.4: preserve null-closure tie impossibility, stratified versus marginal estimand counterexample, exact conditional context audit, and deterministic learned-model surface witnesses as scoped insights/controls. No confirmed independent novelty or Q1/A* method; M025 not advanced, no frozen contributions.

User approved radical pivot + benchmark reuse. No contribution cleared; do not conflate approval with novelty or G6 pass.

P5.5-RP: no confirmed contribution. Multiplicity, residual-signal and budget-accounting benchmarks scoped exploratory assets; classical identities and targeted prior-art review do not clear novelty.

P55R2: no confirmed contribution. Gauge and cancellation diagnostics classical/limited; M034 misses gate, no freeze.

P55R3: scoped observation-order diagnostic and mathematical counterexample, no novelty clearance or confirmed independent contribution. No freeze.


P55R4: finite-horizon moment-matched ambiguity demonstrated within quadratic GD; classical spectral filtering overlap unresolved. Frozen NTK forecast numerical screen passed but no new method/confirmed contribution, no actual plasticity-loss benchmark or equal-cost advantage. G6 not passed.


P55R5: additive stochastic ambiguity supported in classical model; no confirmed contribution; stop standalone frozen-NTK tuning. G6 NOT PASSED.


P55R6: no cleared contribution. Two-world and paired audit diagnostics retained, not novel. G6 NOT PASSED.


P55R7: classical chain-rule/covariance geometry confirmed, no novel contribution or practical advantage; G6 NOT PASSED.


P55R8: bounded independent reproduction, established conditional misspecification; no new contribution. G6 NOT PASSED.


P55R9: No cleared contribution. Scoped empirical finite-output issue and prior-art comparison, already known. G6 NOT PASSED. No frozen method.


<!-- 17_claim_evidence/CLAIM_EVIDENCE.md -->
# Claim-evidence matrix
| Claim | Evidence | Status |
|---|---|---|
| One qubit, no inter-qubit entanglement | cells22/30 | static confirmed |
| ENS after reduction | cells28/38/41 and covariance identity | static confirmed |
| Saved accuracy .8198 | cell43 | historical, unverified reproduction |
| Quantum helps recovery | none | untested |
| Q1 novelty | none | untested |
| Clinical deployment or quantum advantage | none | unsupported |
No stronger claim than evidence permits.

P0: original preprocessing executable on synthetic input and original focal backward finite — smoke_results.json, scoped engineering evidence only. Full model and original performance remain unverified. No new scientific claim.


P0-DATA-001: compatibility of supplied data with legacy preprocessing verified; no exact historical bytes or performance claim. F-020 documents exclusion discrepancy, not causal evidence of bias.

P1: historical table accuracy/F1 not independently reproduced; original protocol no-leakage claim unresolved at patient/exclusion level. F-022–030 supported by P1 report and raw files within stated scope only. Circuit equivalence not quantum advantage; surrogate performance not historical test; interpretation claims require missing scripts and independent validation.

P2 F031–033: literature matrix URLs and access depths; scoped evidence of overlap, not exhaustive absence of novelty. F034–038: synthetic dev scripts/metrics; no matched model superiority, no causal inference, product-grid reference only. F039 WDBC dev only, no clinical claims. G3 conditional.

P3 F040–042 corr_metrics/components/splits, scoped matched simulation only; centered structure total error is centered reference prediction error. F043–044 alias_bounds/alias_fit/counter_metrics/conditional_bayes and theory; two-point testing bound and finite n, not generic impossibility. F045–046 fourier_check/head_metrics; fixed scalar reconstructed gates, no QNode/quantum advantage. F047 width_metrics and Gaussian derivation; fixed linear projection only. F048 ilpd_metrics/predictions, historical holdout not evaluated. F049 P3_PRIOR_ART, targeted abstracts, no novelty clearance. G4 conditional.

P4 F050: P4_PRIOR_ART.tsv access-depth tracked; no exhaustive novelty. F051: analytic Gaussian conditional residual argument and alias_optimized.csv; scope two-point only. F052/F054: P4_THEORY.md and theory_check.json numerical identities, known methods. F053: certificate_sanity.csv fixed design exact model, not real data calibration or candidate gain. M017–021 proposed only, no claim superiority.

P5 F055–057: a_intervals, a2_intervals, a*_binomial_ci, boundary_metrics, common.py; exact assumptions, development only, no RCSC superiority. F058 h011_diagnostic/summary, no advantage beyond standard uncertainty proxy. F059–060 b/b2_metrics/selections,b3_conditional; covariate-only synthetic selection, no patient acquisition or novel OED. F061 c/c2_metrics/arrays,c3_fixed_penalty; equal span/grid count, unequal compute, no universal architecture conclusion. F062–063 P5_THEORY.md, hidden_metrics/summary, exact two-world bound + scoped counterexample; no model-free clinical inference. F064 P5_PRIOR_ART.md, targeted snippets not systematic. No protected confirmation or new method freeze.

P5.2 F065–066 P52_THEORY.md and hidden.csv: scoped two-world smooth bounded proof and OLS counterexample, no clinical inference. F067 intervals.csv, F068 round2.csv/solver/guarded: fixed signed grid contrast, known class/noise; not whole interaction norm; no utility or novelty advancement. F069–070 acquisition.csv/selected/oracle_knapsack: analytic testing error for fixed alternatives, not actual learned predictions or data acquisition. F071 P52_PRIOR_ART.md: targeted access only. No protected confirmation.

P5.3 F072 registry/hash check. F073–075 ordinal_truth.json, ordinal_metrics.csv, ordinal_universal.csv, ordinal_extended.csv, paired_screen.csv, theory: independent binomial grid null, exact rational witness; no causal or continuous-domain inference, no superiority over unreproduced direct prior art. F076–077 transport_population/metrics and theory: exact prior shift with fixed reference, finite ridge pilot. F078 geometry_checks/metrics/predictions: same dev data, affine L2 only. F079 literature audit targeted, candidate conditional, not novelty clearance.

P5.4 F080 prior art access log (not exact reproduction). F081 P54_THEORY proof, finite distinct tuples. F082–083 grid.csv/summary/paired.csv, exact assumptions and 720 nulls; posterior threshold diagnostic only. F084 high.csv/summary, selected contexts. F085 strat_replay/fresh and paired, conditional exact convolution, limited development. F086 P54_THEORY + strat_fresh, marginal vs conditional estimand. F087 model_audit.csv/metrics rational witnesses, fitted score queries only. F088 P54_REPORT, no P6, no protected test, no method novelty.

P55 F089–095: verify manifest, P55_PRIOR_ART.tsv, P55_IDEA_BANK.tsv, P55_THEORY.md, P55_REPORT.md; A a_metrics/a_predictions/a_paired, reduced pilot only; B b_metrics/b_allocations/b_summary and b_all_budget controls; synthetic contrast not coherent model ranking; no general superiority or novelty.

P55R2 F096–102: manifest, P55R2_PRIOR_ART, P55R2_IDEA_BANK, P55R2_THEORY, P55R2_REPORT, 12_experiments/P55R2/{PROTOCOL,metrics,gauge_checks,predictions,splits,warnings,followup/}. Initial biased Digits rows invalid; corrected posthoc only. No deep-net or novelty claim.

P55R3 F103–109: P55R3_PRIOR_ART, IDEA_BANK, THEORY, REPORT and 12_experiments/P55R3/{PROTOCOL,exact.json,synthetic.csv,mask_counts.csv,real.csv,real_balanced.csv,sign_test.csv,splits*.json,FOLLOWUP_PROTOCOL}. Scope MCAR independent bits, artificial masks, posthoc controls; no full PRIMO reproduction/novelty.


P55R4 F110–117: input_read_inventory.tsv, P55R4_PRIOR_ART.tsv, THEORY, REPORT, PROTOCOL_EXACT/NEURAL, exact.csv/exact_pairs.csv/weights.csv, neural.csv/neural_paired.csv/neural_splits.csv, posthoc_* and reproduction/failure ledgers. Scope deterministic GD and small fixed probe MSE; no direct external reproduction or generalization/mitigation claim.


P55R5 F118–124: P55R5_PRIOR_ART, PROTOCOL/STOCH_PROTOCOL, run.py, raw.csv, fresh_pairs.csv, summary.csv, paired_metrics.csv, stoch_exact.py, stoch_exact.csv, stoch_pairs.csv, logs, failure/reproduction ledgers and THEORY/REPORT. No genuine plasticity-loss or expected neural SGD gain claim; conditional batch forecast only, no novelty.


P55R6 F125–131: P55R6_PRIOR_ART.tsv, THEORY, PROTOCOL, exact.py/exact.csv/exact.log, audit.csv, neural.py/neural.csv/neural.log, failure/reproduction ledgers and report. Exact two-world theory, simulated audits and independent real-label digit resampling only; no official TTA reproduction or universal claim.


P55R7 F132–138: P55R7_PRIOR_ART.tsv, THEORY, PROTOCOL, run.py, run.log, invariance.csv, candidate_scores.csv, retrain.csv, summary/bootstrap CSV, reproduction/failure ledgers and report. Fixed-function rank dependence only, no official benchmark or superiority claim.


P55R8 F139–146: P55R8_PRIOR_ART.tsv, P55R8_THEORY.md, P55R8_REPORT.md, PROTOCOL.md, FIG2A_PROTOCOL.md, POPULATION_PROTOCOL.md, run.py/figure2a.py/population.py, raw.csv, paired.csv, diagnostics.csv, summary.csv, bootstrap.csv, fig2a_raw.csv/fig2a_summary.csv, population.csv and logs, ledgers. Scoped artificial missingness only, no real deployment or novelty claim.


P55R9 F147–154: P55R9_PRIOR_ART.tsv, THEORY/REPORT, original/amended PROTOCOL.md, FOLLOWUP_PROTOCOL.md, attempt1.log, run.py, followup.py, checks.csv, data_splits.csv, raw.csv/metrics.csv/selected.csv/summary.json, followup_raw.csv/followup_metrics.csv/followup_selected.csv/followup_summary.json, fallback_decomposition.csv, logs and ledgers. Scoped observed retrospective series, no official reproduction or novel guarantee.


<!-- 18_decision_history/DECISION_LOG.md -->
# Decision log
D-001 INIT: C+D, B early, A after evidence; pending user approval. Revisit P1/P3/P5. D-002 preserve upstream; target 404, no push. D-003 historical test not independent; legacy/corrected pipelines separate. D-004 stop G0 per V3.1. D-005 handoff V1.1 reconstruct prior outputs from conversation and original files, retain plan/no phase advancement, recheck remote main unchanged; fix graph references using exact CSV and F-006 alias ambiguity. No new experiments or budget commitment.

D-006 G0 approved by user 2026-12-09; retain C+D/B/A. D-007 use temporary CPU venv and synthetic smoke only; no unsafe bootstrap, exact lock not claimed. D-008 scoped G1 readiness documented with blockers, no P1 until requested; local RKB snapshot due destination 404. Revisit when exact data/deps/access available. No remote write.


2026-12-09: register user CSV as DS-001 candidate; preserve exact bytes locally; retain legacy code and record mapping discrepancy; do not change exclusions or commence P1 automatically. G1 remains scoped.

D-P1-01: Continue scoped CPU audit, replace unavailable hybrid with explicit MLP control; no upstream edits. D-P1-02: reserve historical holdout, compare inclusion only in shared development train; no independent test claim. D-P1-03: freeze exploratory corrected baseline and preserve negative results, conditional G2; exact hybrid rerun pending dependency and source resolution. No automatic P2.

P2 D-006 Refine: demote generic quantum/Fourier replacement and calibration as novelty; compare prior art and retain controls. D-007 Continue: neutral structure benchmark with fixed product reference, known posterior and separate seeds; choose 4D, 9 nodes, 3 seeds, 3 sizes, no independent test. D-008 Reject BUPA disease-label use; add WDBC generic dev only; no test prediction. D-009 G3 conditional: full-text/citation chain and dependency gaps remain; P3 only on request.

D-P3-01 Continue matched simulation and protect historical/reserved/confirmation tests. D-P3-02 Refine after primary results: run OLS/oracle controls (post-hoc) to isolate shrinkage from weak information. D-P3-03 Demote generic Fourier/quantum and generic interaction ambiguity novelty; prioritize identifiability-aware structural uncertainty with spectral challenger and calibration validity control. D-P3-04 G4 conditional: repeatable signal but no final selection; high-d/noise, dependent references, closest prior art full text, exact hybrid and stronger controls pending. No upstream changes. P4 only on request.

P4 G5 conditional (2026-12-09): select max 3 tracks RCSC/SIA/IWMB, defer M019/020, reject generic novelty; prior art overlaps require exact classical and matched baselines. 36 ideas, 12 hypotheses; no upstream or protected data changes. Cap initial P5 20 CPU core-hours estimated, no GPU; no transition without request.

P5 G6 Pivot/review (2026-12-09): after two rounds, A RCSC fails strong profile, B SIA fails OED, C IWMB fails ARD/group. Reject standalone novelty claims, retain controls. Post-hoc diagnostics/near-threshold and hidden counterexample strengthen scope limitation. H023–025 candidate directions; do not enter P6 without explicit new evidence/approval. Alternative stop method pursuit and report bounded null results. No upstream changes; no protected tests.

P5.2 G6 stop/review: explicitly authorized scoped pivot, replicated smooth bounded ambiguity; exact same-class LP and affine controls, post-hoc cutting plane and oracle DP. H023 scoped mechanism, H024/H025 failed advancement; no candidate selected. Stop automatic method pursuit in this direction. Next user decision: discovery-driven negative-result/benchmark research with genuinely distinct contribution or new pivot. No P6, no protected tests or remote writes.

D-P53-01 User authorized discovery reassessment. Three tracks: ordinal, prior-shift, affine geometry. Preserve all previous negative results. D-P53-02 Add posthoc universal and 3/5 grid extension after first evidence; maximin not advanced. D-P53-03 Keep ordinal witness for targeted direct prior-art comparison only; other two validity controls. G6 conditional research continuation, not P6; reject if direct prior art matches or label budget unrealistic. No upstream writes or protected test scoring.

2026-12-09 P5.4 G6: user authorized targeted reassessment. Verified P53; implement full-data same-null controls; stratified replay added posthoc following weak high-dimensional results; fresh Simpson adversary and ILPD deterministic audit. No advancement; stop SOWT standalone branch, keep stratified conditional control only. Direct reproduction blocked; no P6/P7, no upstream changes. No further tuning without materially distinct gap or direct paper/code access.


## 2026-12-09 — User-approved strategy transition
User agreed to B Radical Method Pivot with reuse of A Discovery & Benchmark, requested cumulative handoff for new chat. Next P5.5-RP (handoff label). G6 remains failed; no method freeze, no protected evaluation, no remote writes. Packaging only.

2026-12-09 P55: Pivot / Reject standalone M032/M033. Both fail strongest controls; A full protocol timeout reduced pilot, B fails prospective gate and budget falsifier. G6 not passed. Preserve benchmark assets, defer TFM until exact direct comparisons/access. No P6 or freeze.

P55R2: user continued; selected one model-merging track before outcomes, 15% gate failed, M034 not advanced. Preserve initial bias bug and posthoc corrected matched-budget + nonlinear controls. No P6/P7, no upstream writes.

P55R3: Continue authorized; discovery-first single track, prospective diagnostic passes but estimator gate fails. Posthoc balanced mask and oracle sign test retained, no independent confirmation. Reject standalone M037; preserve scoped mechanism. G6 not passed, no P6/P7/upstream writes.


## Cập nhật V3.3 — 09/12/2026
User phê duyệt P5.5-RP Round 4 Prior-Art-Driven Scientific Breakthrough Search. Round 3 hoàn tất; 109 findings, 53 hypotheses, 79 ideas. Round 4 chưa bắt đầu; G6 NOT PASSED. V3.3 kế thừa V3.2 và thêm mục 23, không thay đổi kết quả nghiên cứu hay protected splits. Xem RESEARCH_STATE.md và 22_next_actions/NEXT_ACTIONS.md. Tài liệu lịch sử phía trên giữ nguyên. Không có thực nghiệm mới, không remote write. Kaggle dự kiến khoảng 17 × 5 CPU sessions theo V3.2, chưa xác minh quota/token/job; không coi là tài nguyên đang khả dụng.


P55R4: one new optimization track selected after targeted literature. A supported, B numeric screen passed, but novelty/cost/actual plasticity loss not cleared. Refine only via official reproduction and genuinely new evidence, else pivot. No freeze, G6 not passed, no P6/P7. No remote writes.


P55R5: user requested continue. Agent selected two scaled regimes, 8 seeds each and stochastic exact control. Both neural gates fail; additive noise gate scoped pass. Decision Pivot/Pause standalone forecast; official source now visible but clone blocked. No G6 or P6; next direct official source replication only if feasible and scientifically justified, otherwise distinct prior-art gap.


P55R6: Pivot from plasticity executed. Reject classical ambiguity/disagreement estimator as standalone; TENT harm control fails; defer sequential extension pending nearest-art and source audit, otherwise pivot. G6 NOT PASSED; no protected holdout, no P6/P7.


P55R7: independent noise-label geometry screen chosen by agent. Primary coordinate test passes; matched utility fails; reject standalone M049, retain M048 diagnostic. No G6/P6. Need realistic reproduction and substantive gap, not endless invariance controls.


P55R8: agent selected DAMS over selective classification and harmful shift detection; three independent code batches executed, initial anchor confounder diagnosed. Partial qualitative reproduction but practical and novelty gates fail. Pause this branch absent new evidence; no G6/P6/P7/freeze.


P55R9 decision Pause/Pivot: H77/81 pass but H78–80 and H82–84 fail. Existing finite-output caveat and score improvements below threshold; no novel method. Keep diagnostic and controls. Alternative: reproduce modern multi-horizon benchmark only if exact code/data and unresolved hypothesis accessible; otherwise consolidate or pause. CPU 1224 candidate configs, no pending jobs. G6 NOT PASSED.


<!-- Round10 updates -->
<!-- 19_phase_reports/P55R10_REPORT.md -->
# P55-RP Round10 — novelty-first evidence consolidation
Input 537 files, CRC pass, 536/536 manifest. Registry IDs F001–154 and H001–084 checked (74 TSV plus 10 prose); 87 ideas inherited. DNS and credential blockers persist, official benchmark acquisition not achieved. Selected retrospective audit per NEXT_ACTIONS; no new model fits, no official reproduction or independent confirmation. Prior art covers selection variance, adaptive reuse, benchmarking variability; no novelty claim.

A: 29 paired contrasts, fixed-family seed bootstrap B=20000 each, descriptive only (shared samples, finite seeds and selected settings). R4 kernel absolute MAE gains .25549 digits/.22109 synthetic; rank differences vs actual five-step pilot +.02381/+ .05357; both descriptive intervals cross zero. R5 stochastic NTK rank vs actual 20-step - .06250 digits/- .08333 teacher; mean seed median-time ratio vs 50-step 1.12782/1.08852, not hardware-neutral. Final-fresh gain .36974/.16565 (both positive). R6 TENT-source BA .001244 at prior .95. R7 covariance-random accuracy -.002546/-.0075 digits/Gaussian; R8 UCAR gains <.01 all, Diabetes MAR contrasts near zero and uncertain; RAND gains positive but small. No original gate changes.

B: reconstruct 720 main and 1728 followup segment metrics from 201144 historical raw records (includes gap records; only val/test used). Max discrepancy 1.421085e-14; all 144 selections match historical validation minimum (ties within tolerance) and test score. For h>1, 16 blocks/pool, relative evaluation-oracle regret = selected score / minimum score in pool on evaluation - 1. Means best finite .168333, simple .151555, phase .038884, pooled .041313, project pooled .040467, output pooled .034636. Best finite selected eval best 1/16, simple 7/16; mean within-pool Spearman .198863 and .406250 respectively. Oracle uses evaluation labels and is infeasible as a deployment rule; different candidate pool sizes confound comparison, temporal shifts and selection noise not separated. Descriptive not proof of overfitting or broader superiority. C: leave-one-series-out projected pooled gains .040062–.043877, all below .05 gate. Best finite vs simple changes sign (range -.025441 to .035761); shared-state vs simple range -.028458 to .026860. Four dependent blocks per series, not independent replication. D: R4–9 31 hypotheses: 12 scoped supported/pass, 16 failed/rejected (2 partial/fail), 2 exploratory/descriptive, 1 untested, zero novelty-cleared methods. No additional registered hypotheses or ideas; six audit findings only. Initial parser count correction and syntax error recorded. G6 NOT PASSED; pause low-value screens. Next only pursue executable official code/data with a specific unresolved gap, or consolidate/pause. No protected tests, remote writes, Kaggle or pending jobs.


<!-- 06_ideas/P55R10_SELECTION.md -->
Three options: (1) TableShift natural shift, valuable but official datasets/code inaccessible, gaps unresolved and prior R6/R8 overlap; (2) DomainBed environment selection, valuable but code/data inaccessible and broad prior art; (3) consolidate retrospective validation/selection and uncertainty across R4–9, feasible and actionable for project governance but known prior art. Choose 3 as bounded evidence audit, not a novel research method. No new ideas registered merely for volume. Pause further radical pivots absent executable realistic benchmark, exact nearest-art gap and a precommitted meaningful falsifier.


<!-- 12_experiments/P55R10/REPRODUCTION_LEDGER.md -->
Round9 ZIP CRC pass and 536/536 manifest verified. Latest handoff, section23, gates, registry and R4–9 protocols, selected source scripts inspected. DNS getaddrinfo fails for github.com, raw.githubusercontent.com, api.github.com, www.openml.org, huggingface.co, www.kaggle.com; no Kaggle executable or configured standard credentials detected; no remote submissions. Official TableShift docs, DomainBed README, MLSys/JMLR abstract and related work consulted; no full paper/code or official reproduction. Protocol locked before analysis. First syntax error preserved attempt1.log; corrected parentheses before execution. Initial ID counting omitted markdown-table F001–013 and prose H001–010, corrected parser and reran entire audit. Command OPENBLAS_NUM_THREADS=1 python 12_experiments/P55R10/audit.py. Raw R4–9 development outputs reanalyzed; no new training or independent confirmation; no protected data. 29 paired contrasts, 20000 cluster bootstrap draws each; 2448 metric rows reproduced, 144 historical validation selections checked as members of minimum score sets (ties allowed), 20 leave-one-dataset-out rows incl full estimates. No causal or statistical significance claims. All source data preserved.

<!-- Round11 updates -->
# Latest P55R11 state — 2026-12-10
Master Prompt V3.3 unchanged. 165 findings,84 hypotheses,87 ideas. Source contract audit complete; 93 fixed fits, 3720 permutation records and186 original-label contrasts. Partial source access, no official dataset or full run; no novelty or practical superiority. G6 NOT PASSED. No protected tests/P6/P7/freeze/remote writes/jobs. See P55R11_REPORT and protocol. Historical semantic/full-text audit incomplete.
# P55R11 — bounded official-source contract audit
Round10 input verified 553/553, CRC pass. Partial acquisition progress via GitHub connector (individual source/docs only); no local official dataset or executable full repository. DNS/credentials persist. Reviewed DomainBed, TableShift, TabReD, TabFSBench. Selected TabFSBench ICML 2025 source contract, not a novel method. Upstream Pearson rank uses all rows in single/least/most; intended retrospective stress design can legitimately use labels, but prospective scenario selection differs. Protocol locked before local run. Three bundled real datasets (569 breast cancer,178 wine,442 diabetes), 31 80/20 splits each incl official seed42, 93 fits, 186 full vs train-only mask comparisons; 3720 permutation records. Test-label permutations affect mask ranking in 713/3720, train-only 0/3720. Most/least respectively breast cancer 58/620 and169/620; wine63/620 and195/620; diabetes2/620 and226/620. Original labels: most masks agree 93/93; least differ 21/93. Mean absolute least-mask score gap .001698 cancer accuracy, .004480 wine accuracy, .010625 diabetes NMSE; maximum .017544/.083333/.080946 respectively. No directional superiority. Exact +1 feature exclusion triggers IndexError in single-loop fixture; random degree formula counts target column, e.g. p5,d.5 gives3 not2, d1 gives6 and zero combinations. Static/fixture check only, not evidence official results affected. A/B contract gates pass, C exploratory. No official benchmark reproduced, novelty or realistic practical failure established. No P6/P7/freeze/protected tests; G6 NOT PASSED. 165 findings,84 hypotheses,87 ideas; no new scientific hypotheses registered (source-contract checks only). Pause low-value local screens; acquire exact official data+source in network-enabled runtime and verify scope/nearest art before further method development. Full historical semantic and paper audit incomplete.

