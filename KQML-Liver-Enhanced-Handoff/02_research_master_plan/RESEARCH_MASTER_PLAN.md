# Research Master Plan V1.0 — reconstruction of prior approved-for-review draft, G0 pending
Goal: Q1-quality contribution beyond ILPD, not necessarily quantum or KAN. Reorganize reference 18 phases into 10; P1 and P2 independent parts parallel, P3 before broad ideation; P4/P5 iterative. CPU-first, GPU unconfirmed.

## P0 — Initialization
Dependency/input: G0 approved.
Substeps: Confirm destination, permissions, manuscript/data; hash inventory; safe isolated Python3.10 environment, lock dependencies, import/forward smoke; configure RKB and immutable data.
Outputs: source manifest, env lock, smoke log, init report.
Gate and completion: G1 source and permissions documented, smoke or blocker; no original claims if data absent.
Tools: git, Python, torch, sklearn, pykan/PennyLane as appropriate; literature tools for P2; pytest, raw CSV/JSON, manifests; measure resource needs before scaling. Risk/redo: consult risk registry; log failure and return to earliest affected substep, use new independent data after test exposure. Outputs consumed downstream per dependency.

## P1 — Audit & baseline reproduction
Dependency/input: P0; exact CSV/paper for replication.
Substeps: Read full paper and reconcile code; audit manual exclusions, duplicates, labels and patient grouping; run unchanged seed42 safely; preserve raw scores; factorial weighting/row/checkpoint with 5 dev seeds; exact Bloch surrogate forward/gradients.
Outputs: audit, legacy/corrected baselines, splits, raw logs, discrepancy report.
Gate and completion: G2 reproducible or discrepancy documented; freeze corrected baseline; if original unavailable explicitly non-reproduction.
Tools: git, Python, torch, sklearn, pykan/PennyLane as appropriate; literature tools for P2; pytest, raw CSV/JSON, manifests; measure resource needs before scaling. Risk/redo: consult risk registry; log failure and return to earliest affected substep, use new independent data after test exposure. Outputs consumed downstream per dependency.

## P2 — Literature & benchmark
Dependency/input: P0, parallel P1.
Substeps: Search full text closest papers, citation chains, gaps, dataset rights and endpoints; neutral synthetic additive/pair/high-order/periodic/nonperiodic/correlated tasks; reserve independent test.
Outputs: literature matrix, datasets, benchmark generator/spec, leakage audit.
Gate and completion: G3 closest prior art checked; valid ground truth and protected splits.
Tools: git, Python, torch, sklearn, pykan/PennyLane as appropriate; literature tools for P2; pytest, raw CSV/JSON, manifests; measure resource needs before scaling. Risk/redo: consult risk registry; log failure and return to earliest affected substep, use new independent data after test exposure. Outputs consumed downstream per dependency.

## P3 — Mechanism probes
Dependency/input: P1/P2; synthetic may proceed while P1 blocked.
Substeps: Compare KAN-linear, Fourier, exact Bloch, PQC, MLP; ablate raw/transformed/LDA/trig/ENS/focal/checkpoint; assess interaction recovery, spectra, sample-size curves; generate questions/countertests.
Outputs: probe scripts, findings and negative results, mechanism map.
Gate and completion: G4 repeatable signal with alternatives narrowed; null→challenger/pivot.
Tools: git, Python, torch, sklearn, pykan/PennyLane as appropriate; literature tools for P2; pytest, raw CSV/JSON, manifests; measure resource needs before scaling. Risk/redo: consult risk registry; log failure and return to earliest affected substep, use new independent data after test exposure. Outputs consumed downstream per dependency.

## P4 — Ideas hypotheses theory
Dependency/input: P2/P3.
Substeps: 30–50 distinct ideas, up to 50–100 if quality; closest prior art and falsifiers; 20-field hypotheses; 3–5 designs up to 10 if warranted, proof obligations/complexity; rank portfolio.
Outputs: idea bank, novelty matrix, hypothesis registry, method specs.
Gate and completion: G5 max 3 tracks incl challenger; each has gap/control/failure/budget.
Tools: git, Python, torch, sklearn, pykan/PennyLane as appropriate; literature tools for P2; pytest, raw CSV/JSON, manifests; measure resource needs before scaling. Risk/redo: consult risk registry; log failure and return to earliest affected substep, use new independent data after test exposure. Outputs consumed downstream per dependency.

## P5 — Screening & iterative discovery
Dependency/input: P4; P2 splits.
Substeps: Sanity/gradient/synthetic tests; paired low-fidelity screening 3 seeds→5 if stable; match params and compute separately; analyze confounders; one intervention; update hypotheses; decision after each loop.
Outputs: prototype code, logs, raw and aggregate results, findings, next experiments.
Gate and completion: G6 mechanism replicated ≥2 distinct synthetic regimes or justified alternative; two uninformative loops review; stop at budget.
Tools: git, Python, torch, sklearn, pykan/PennyLane as appropriate; literature tools for P2; pytest, raw CSV/JSON, manifests; measure resource needs before scaling. Risk/redo: consult risk registry; log failure and return to earliest affected substep, use new independent data after test exposure. Outputs consumed downstream per dependency.

## P6 — Consolidate mechanism & final method
Dependency/input: P5.
Substeps: Targeted interventions/counterexamples; theory; simplify unnecessary modules; explanation faithfulness and generalization; freeze configs/metrics/stat plan and test.
Outputs: mechanism report, clean method, mathematical appendix, preregistration hash.
Gate and completion: G7 every claim mapped to evidence; no critical confounder; discovery-only if stronger.
Tools: git, Python, torch, sklearn, pykan/PennyLane as appropriate; literature tools for P2; pytest, raw CSV/JSON, manifests; measure resource needs before scaling. Risk/redo: consult risk registry; log failure and return to earliest affected substep, use new independent data after test exposure. Outputs consumed downstream per dependency.

## P7 — Independent confirmation
Dependency/input: P6 freeze; independent data.
Substeps: Locked nested CV/reserved test; strong matched baselines; paired uncertainty, multiplicity, robustness/calibration/cost; compatible external cohorts only.
Outputs: confirmatory benchmark, statistical report, failure cases, reproducibility.
Gate and completion: G8 criteria supported or bounded null report; new independent evaluation after redesign.
Tools: git, Python, torch, sklearn, pykan/PennyLane as appropriate; literature tools for P2; pytest, raw CSV/JSON, manifests; measure resource needs before scaling. Risk/redo: consult risk registry; log failure and return to earliest affected substep, use new independent data after test exposure. Outputs consumed downstream per dependency.

## P8 — Adversarial claim review
Dependency/input: P7.
Substeps: Claim-evidence map, ML/QML/math/stats/biomed/XAI reviewer simulation; address critical objections; exploratory additions labeled.
Outputs: claims, reviewer reports, rebuttal/evidence gap.
Gate and completion: G9 zero unresolved critical validity issues; downgrade uncertain claims.
Tools: git, Python, torch, sklearn, pykan/PennyLane as appropriate; literature tools for P2; pytest, raw CSV/JSON, manifests; measure resource needs before scaling. Risk/redo: consult risk registry; log failure and return to earliest affected substep, use new independent data after test exposure. Outputs consumed downstream per dependency.

## P9 — Paper and readiness
Dependency/input: P8.
Substeps: Write coherent story; verify citations and figures; clean rerun; verify Q1 journal scope/year, overlap, submission and disclosure policies.
Outputs: manuscript, supplement, reproducibility package, journal report.
Gate and completion: G10 author approval; no submission without explicit permission.
Tools: git, Python, torch, sklearn, pykan/PennyLane as appropriate; literature tools for P2; pytest, raw CSV/JSON, manifests; measure resource needs before scaling. Risk/redo: consult risk registry; log failure and return to earliest affected substep, use new independent data after test exposure. Outputs consumed downstream per dependency.


## Cập nhật V3.3 — 09/12/2026
User phê duyệt P5.5-RP Round 4 Prior-Art-Driven Scientific Breakthrough Search. Round 3 hoàn tất; 109 findings, 53 hypotheses, 79 ideas. Round 4 chưa bắt đầu; G6 NOT PASSED. V3.3 kế thừa V3.2 và thêm mục 23, không thay đổi kết quả nghiên cứu hay protected splits. Xem RESEARCH_STATE.md và 22_next_actions/NEXT_ACTIONS.md. Tài liệu lịch sử phía trên giữ nguyên. Không có thực nghiệm mới, không remote write. Kaggle dự kiến khoảng 17 × 5 CPU sessions theo V3.2, chưa xác minh quota/token/job; không coi là tài nguyên đang khả dụng.


Active substep P5.5-RP Round 4: follow Strategy E and Next Actions, with existing G6 unchanged. Phase mapping remains historical; no re-initialization.
