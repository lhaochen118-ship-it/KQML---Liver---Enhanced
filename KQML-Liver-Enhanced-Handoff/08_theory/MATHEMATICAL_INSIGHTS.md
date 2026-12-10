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


Round6: see P55R6_THEORY.md; two-world midpoint and disagreement variance are classical diagnostics, not cleared novelty.


P55R8: existing nonzero-ratio moment transport and conditional expectation diagnostic, see P55R8_THEORY.md. No novel theorem.


Round9: existing delayed recursions and exact raw-versus-fallback coverage decomposition; see P55R9_THEORY.md. No novel theorem.
