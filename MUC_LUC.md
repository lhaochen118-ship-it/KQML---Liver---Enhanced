# MỤC LỤC — Nhánh handoff ZIP (P5.5-RP Round 11, Master Prompt V3.3)

Tổng số file trong gói: **569** (568 file có SHA-256 trong `HANDOFF_MANIFEST.json` + chính file manifest). Mục lục này sinh tự động bởi `tools/gen_index.py` và được kiểm tra: mọi file đều xuất hiện trong Phần 2.

Gói được giữ **nguyên vẹn byte-by-byte** trong thư mục `KQML-Liver-Enhanced-Handoff/` để `23_transfer/verify_handoff.py` vẫn chạy được (`python KQML-Liver-Enhanced-Handoff/23_transfer/verify_handoff.py` → `Verified 568/568`). Việc sắp xếp được thể hiện qua mục lục này, không di chuyển file.

## Phần 1 — Lộ trình đọc đề xuất

1. [`README_CHUYEN_GIAO.md`](KQML-Liver-Enhanced-Handoff/README_CHUYEN_GIAO.md) — Điểm bắt đầu của gói
2. [`RESEARCH_STATE.md`](KQML-Liver-Enhanced-Handoff/RESEARCH_STATE.md) — Trạng thái hiện hành (P55R11) + lịch sử trạng thái
3. [`EXECUTIVE_SUMMARY.md`](KQML-Liver-Enhanced-Handoff/EXECUTIVE_SUMMARY.md) — Tóm tắt điều hành
4. [`PROMPT_TIEP_TUC.md`](KQML-Liver-Enhanced-Handoff/PROMPT_TIEP_TUC.md) — Prompt để tiếp tục ở chat mới
5. [`00_project_context/V3.3_NEW_SECTION_23.md`](KQML-Liver-Enhanced-Handoff/00_project_context/V3.3_NEW_SECTION_23.md) — Mục 23 mới của Master Prompt V3.3
6. [`02_research_master_plan/RESEARCH_MASTER_PLAN.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/RESEARCH_MASTER_PLAN.md) — Kế hoạch tổng
7. [`23_transfer/HO_SO_CHUYEN_GIAO.md`](KQML-Liver-Enhanced-Handoff/23_transfer/HO_SO_CHUYEN_GIAO.md) — Hồ sơ chuyển giao
8. [`19_phase_reports/P55R11_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R11_REPORT.md) — Báo cáo round mới nhất
9. [`14_findings/REGISTRY.md`](KQML-Liver-Enhanced-Handoff/14_findings/REGISTRY.md) — Findings
10. [`17_claim_evidence/CLAIM_EVIDENCE.md`](KQML-Liver-Enhanced-Handoff/17_claim_evidence/CLAIM_EVIDENCE.md) — Claim ↔ evidence
11. [`22_next_actions/NEXT_ACTIONS.md`](KQML-Liver-Enhanced-Handoff/22_next_actions/NEXT_ACTIONS.md) — Việc tiếp theo

## Phần 2 — Toàn bộ file theo lớp thư mục

### (gốc) — Điểm vào & trạng thái hiện hành của gói chuyển giao (8 file)

| File | Phase | Kích thước |
|---|---|---|
| [`AGENTS.md`](KQML-Liver-Enhanced-Handoff/AGENTS.md) | — | 1.9 kB |
| [`CHANGELOG.md`](KQML-Liver-Enhanced-Handoff/CHANGELOG.md) | — | 4.8 kB |
| [`EXECUTIVE_SUMMARY.md`](KQML-Liver-Enhanced-Handoff/EXECUTIVE_SUMMARY.md) | — | 6.3 kB |
| [`HANDOFF_MANIFEST.json`](KQML-Liver-Enhanced-Handoff/HANDOFF_MANIFEST.json) | — | 70.2 kB |
| [`ORIGINAL_MASTER_PROMPT.md`](KQML-Liver-Enhanced-Handoff/ORIGINAL_MASTER_PROMPT.md) | — | 124.5 kB |
| [`PROMPT_TIEP_TUC.md`](KQML-Liver-Enhanced-Handoff/PROMPT_TIEP_TUC.md) | — | 446 B |
| [`README_CHUYEN_GIAO.md`](KQML-Liver-Enhanced-Handoff/README_CHUYEN_GIAO.md) | — | 289 B |
| [`RESEARCH_STATE.md`](KQML-Liver-Enhanced-Handoff/RESEARCH_STATE.md) | — | 8.4 kB |

### 00_project_context — Bối cảnh dự án, Master Prompt (V3.1/V3.2/V3.3), mục 23 mới (5 file)

| File | Phase | Kích thước |
|---|---|---|
| [`00_project_context/KQML_Liver_Enhanced_Research_Master_Prompt.pdf`](KQML-Liver-Enhanced-Handoff/00_project_context/KQML_Liver_Enhanced_Research_Master_Prompt.pdf) | — | 1.1 MB |
| [`00_project_context/KQML_Liver_Enhanced_Research_Master_Prompt_V3.2.pdf`](KQML-Liver-Enhanced-Handoff/00_project_context/KQML_Liver_Enhanced_Research_Master_Prompt_V3.2.pdf) | — | 215.1 kB |
| [`00_project_context/KQML_Liver_Enhanced_Research_Master_Prompt_V3.3.pdf`](KQML-Liver-Enhanced-Handoff/00_project_context/KQML_Liver_Enhanced_Research_Master_Prompt_V3.3.pdf) | — | 1.1 MB |
| [`00_project_context/PROJECT_CONTEXT.md`](KQML-Liver-Enhanced-Handoff/00_project_context/PROJECT_CONTEXT.md) | — | 1.2 kB |
| [`00_project_context/V3.3_NEW_SECTION_23.md`](KQML-Liver-Enhanced-Handoff/00_project_context/V3.3_NEW_SECTION_23.md) | — | 7.6 kB |

### 01_original_research — Audit ban đầu bài báo gốc (1 file)

| File | Phase | Kích thước |
|---|---|---|
| [`01_original_research/INITIAL_AUDIT.md`](KQML-Liver-Enhanced-Handoff/01_original_research/INITIAL_AUDIT.md) | — | 2.1 kB |

### 02_research_master_plan — Research Master Plan, gate, chiến lược A–E (18 file)

| File | Phase | Kích thước |
|---|---|---|
| [`02_research_master_plan/RESEARCH_DECISION_GATES.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/RESEARCH_DECISION_GATES.md) | — | 3.9 kB |
| [`02_research_master_plan/RESEARCH_HANDOFF_PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/RESEARCH_HANDOFF_PROTOCOL.md) | — | 465 B |
| [`02_research_master_plan/RESEARCH_KNOWLEDGE_MANAGEMENT.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/RESEARCH_KNOWLEDGE_MANAGEMENT.md) | — | 766 B |
| [`02_research_master_plan/RESEARCH_MASTER_PLAN.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/RESEARCH_MASTER_PLAN.md) | — | 9.0 kB |
| [`02_research_master_plan/RESEARCH_QUALITY_CRITERIA.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/RESEARCH_QUALITY_CRITERIA.md) | — | 1.3 kB |
| [`02_research_master_plan/RESEARCH_RESOURCE_PLAN.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/RESEARCH_RESOURCE_PLAN.md) | — | 1.2 kB |
| [`02_research_master_plan/RESEARCH_RISK_REGISTER.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/RESEARCH_RISK_REGISTER.md) | — | 1.1 kB |
| [`02_research_master_plan/RESEARCH_ROADMAP.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/RESEARCH_ROADMAP.md) | — | 1.4 kB |
| [`02_research_master_plan/RESEARCH_STRATEGY_COMPARISON.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/RESEARCH_STRATEGY_COMPARISON.md) | — | 1.5 kB |
| [`02_research_master_plan/RESEARCH_STRATEGY_EVOLUTION.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/RESEARCH_STRATEGY_EVOLUTION.md) | — | 908 B |
| [`02_research_master_plan/RESEARCH_STRATEGY_REVIEW.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/RESEARCH_STRATEGY_REVIEW.md) | — | 638 B |
| [`02_research_master_plan/RESEARCH_STRATEGY_SELECTION.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/RESEARCH_STRATEGY_SELECTION.md) | — | 658 B |
| [`02_research_master_plan/RESEARCH_WORKFLOW.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/RESEARCH_WORKFLOW.md) | — | 541 B |
| [`02_research_master_plan/strategies/STRATEGY_A_METHOD_DRIVEN.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/strategies/STRATEGY_A_METHOD_DRIVEN.md) | — | 715 B |
| [`02_research_master_plan/strategies/STRATEGY_B_DISCOVERY_DRIVEN.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/strategies/STRATEGY_B_DISCOVERY_DRIVEN.md) | — | 781 B |
| [`02_research_master_plan/strategies/STRATEGY_C_HYBRID_ADAPTIVE.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/strategies/STRATEGY_C_HYBRID_ADAPTIVE.md) | — | 746 B |
| [`02_research_master_plan/strategies/STRATEGY_D_VALIDITY_FIRST.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/strategies/STRATEGY_D_VALIDITY_FIRST.md) | — | 753 B |
| [`02_research_master_plan/strategies/STRATEGY_E_PRIOR_ART_DRIVEN.md`](KQML-Liver-Enhanced-Handoff/02_research_master_plan/strategies/STRATEGY_E_PRIOR_ART_DRIVEN.md) | — | 10.2 kB |

### 03_literature — Literature triage, prior-art theo từng phase (20 file)

| File | Phase | Kích thước |
|---|---|---|
| [`03_literature/INITIAL_TRIAGE.md`](KQML-Liver-Enhanced-Handoff/03_literature/INITIAL_TRIAGE.md) | — | 1.2 kB |
| [`03_literature/P2_LITERATURE_MATRIX.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P2_LITERATURE_MATRIX.tsv) | P2 | 5.3 kB |
| [`03_literature/P2_NOVELTY_REVIEW.md`](KQML-Liver-Enhanced-Handoff/03_literature/P2_NOVELTY_REVIEW.md) | P2 | 3.9 kB |
| [`03_literature/P3_PRIOR_ART.md`](KQML-Liver-Enhanced-Handoff/03_literature/P3_PRIOR_ART.md) | P3 | 2.6 kB |
| [`03_literature/P4_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P4_PRIOR_ART.tsv) | P4 | 4.7 kB |
| [`03_literature/P5_PRIOR_ART.md`](KQML-Liver-Enhanced-Handoff/03_literature/P5_PRIOR_ART.md) | P5 | 2.5 kB |
| [`03_literature/P52_PRIOR_ART.md`](KQML-Liver-Enhanced-Handoff/03_literature/P52_PRIOR_ART.md) | P52 | 3.0 kB |
| [`03_literature/P53_PRIOR_ART.md`](KQML-Liver-Enhanced-Handoff/03_literature/P53_PRIOR_ART.md) | P53 | 3.8 kB |
| [`03_literature/P54_PRIOR_ART.md`](KQML-Liver-Enhanced-Handoff/03_literature/P54_PRIOR_ART.md) | P54 | 2.9 kB |
| [`03_literature/P55_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55_PRIOR_ART.tsv) | P55 | 2.6 kB |
| [`03_literature/P55R2_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R2_PRIOR_ART.tsv) | P55R2 | 2.0 kB |
| [`03_literature/P55R3_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R3_PRIOR_ART.tsv) | P55R3 | 2.1 kB |
| [`03_literature/P55R4_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R4_PRIOR_ART.tsv) | P55R4 | 2.7 kB |
| [`03_literature/P55R5_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R5_PRIOR_ART.tsv) | P55R5 | 938 B |
| [`03_literature/P55R6_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R6_PRIOR_ART.tsv) | P55R6 | 2.2 kB |
| [`03_literature/P55R7_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R7_PRIOR_ART.tsv) | P55R7 | 2.4 kB |
| [`03_literature/P55R8_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R8_PRIOR_ART.tsv) | P55R8 | 2.0 kB |
| [`03_literature/P55R9_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R9_PRIOR_ART.tsv) | P55R9 | 2.2 kB |
| [`03_literature/P55R10_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R10_PRIOR_ART.tsv) | P55R10 | 1.0 kB |
| [`03_literature/P55R11_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R11_PRIOR_ART.tsv) | P55R11 | 1.0 kB |

### 04_initialization — Khởi tạo môi trường, smoke test, chính sách dữ liệu/split (17 file)

| File | Phase | Kích thước |
|---|---|---|
| [`04_initialization/DATA_AND_SPLIT_POLICY.md`](KQML-Liver-Enhanced-Handoff/04_initialization/DATA_AND_SPLIT_POLICY.md) | — | 2.7 kB |
| [`04_initialization/PROVENANCE.md`](KQML-Liver-Enhanced-Handoff/04_initialization/PROVENANCE.md) | — | 1.4 kB |
| [`04_initialization/REPRODUCE_SMOKE.md`](KQML-Liver-Enhanced-Handoff/04_initialization/REPRODUCE_SMOKE.md) | — | 953 B |
| [`04_initialization/dataset_check.log`](KQML-Liver-Enhanced-Handoff/04_initialization/dataset_check.log) | — | 3.6 kB |
| [`04_initialization/dataset_check.py`](KQML-Liver-Enhanced-Handoff/04_initialization/dataset_check.py) | — | 2.8 kB |
| [`04_initialization/dataset_check_results.json`](KQML-Liver-Enhanced-Handoff/04_initialization/dataset_check_results.json) | — | 3.5 kB |
| [`04_initialization/environment_attempt1.txt`](KQML-Liver-Enhanced-Handoff/04_initialization/environment_attempt1.txt) | — | 578 B |
| [`04_initialization/environment_observed.txt`](KQML-Liver-Enhanced-Handoff/04_initialization/environment_observed.txt) | — | 10.7 kB |
| [`04_initialization/manuscript_download.log`](KQML-Liver-Enhanced-Handoff/04_initialization/manuscript_download.log) | — | 57 B |
| [`04_initialization/pip_check.txt`](KQML-Liver-Enhanced-Handoff/04_initialization/pip_check.txt) | — | 341 B |
| [`04_initialization/requirements_historical_candidate.txt`](KQML-Liver-Enhanced-Handoff/04_initialization/requirements_historical_candidate.txt) | — | 283 B |
| [`04_initialization/smoke.log`](KQML-Liver-Enhanced-Handoff/04_initialization/smoke.log) | — | 5.6 kB |
| [`04_initialization/smoke_attempt1.json`](KQML-Liver-Enhanced-Handoff/04_initialization/smoke_attempt1.json) | — | 6.6 kB |
| [`04_initialization/smoke_attempt1.log`](KQML-Liver-Enhanced-Handoff/04_initialization/smoke_attempt1.log) | — | 6.7 kB |
| [`04_initialization/smoke_results.json`](KQML-Liver-Enhanced-Handoff/04_initialization/smoke_results.json) | — | 5.3 kB |
| [`04_initialization/smoke_test.py`](KQML-Liver-Enhanced-Handoff/04_initialization/smoke_test.py) | — | 3.9 kB |
| [`04_initialization/source_manifest.json`](KQML-Liver-Enhanced-Handoff/04_initialization/source_manifest.json) | — | 5.8 kB |

### 05_research_questions — Registry câu hỏi nghiên cứu (1 file)

| File | Phase | Kích thước |
|---|---|---|
| [`05_research_questions/REGISTRY.md`](KQML-Liver-Enhanced-Handoff/05_research_questions/REGISTRY.md) | — | 4.2 kB |

### 06_ideas — Idea bank và quyết định chọn ý tưởng theo phase (17 file)

| File | Phase | Kích thước |
|---|---|---|
| [`06_ideas/P4_IDEA_BANK.tsv`](KQML-Liver-Enhanced-Handoff/06_ideas/P4_IDEA_BANK.tsv) | P4 | 8.6 kB |
| [`06_ideas/P4_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P4_SELECTION.md) | P4 | 1.5 kB |
| [`06_ideas/P53_REASSESSMENT.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P53_REASSESSMENT.md) | P53 | 2.0 kB |
| [`06_ideas/P55_IDEA_BANK.tsv`](KQML-Liver-Enhanced-Handoff/06_ideas/P55_IDEA_BANK.tsv) | P55 | 2.4 kB |
| [`06_ideas/P55_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55_SELECTION.md) | P55 | 674 B |
| [`06_ideas/P55R2_IDEA_BANK.tsv`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R2_IDEA_BANK.tsv) | P55R2 | 2.4 kB |
| [`06_ideas/P55R2_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R2_SELECTION.md) | P55R2 | 505 B |
| [`06_ideas/P55R3_IDEA_BANK.tsv`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R3_IDEA_BANK.tsv) | P55R3 | 1.5 kB |
| [`06_ideas/P55R3_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R3_SELECTION.md) | P55R3 | 448 B |
| [`06_ideas/P55R4_IDEA_BANK.tsv`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R4_IDEA_BANK.tsv) | P55R4 | 942 B |
| [`06_ideas/P55R4_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R4_SELECTION.md) | P55R4 | 881 B |
| [`06_ideas/P55R6_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R6_SELECTION.md) | P55R6 | 1.0 kB |
| [`06_ideas/P55R7_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R7_SELECTION.md) | P55R7 | 664 B |
| [`06_ideas/P55R8_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R8_SELECTION.md) | P55R8 | 1.0 kB |
| [`06_ideas/P55R9_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R9_SELECTION.md) | P55R9 | 793 B |
| [`06_ideas/P55R10_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R10_SELECTION.md) | P55R10 | 619 B |
| [`06_ideas/P55R11_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R11_SELECTION.md) | P55R11 | 349 B |

### 07_hypotheses — Hypotheses theo phase (15 file)

| File | Phase | Kích thước |
|---|---|---|
| [`07_hypotheses/SEED_HYPOTHESES.md`](KQML-Liver-Enhanced-Handoff/07_hypotheses/SEED_HYPOTHESES.md) | — | 4.7 kB |
| [`07_hypotheses/P4_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P4_HYPOTHESES.tsv) | P4 | 10.9 kB |
| [`07_hypotheses/P5_PIVOT_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P5_PIVOT_HYPOTHESES.tsv) | P5 | 3.0 kB |
| [`07_hypotheses/P52_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P52_HYPOTHESES.tsv) | P52 | 1.8 kB |
| [`07_hypotheses/P53_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P53_HYPOTHESES.tsv) | P53 | 3.0 kB |
| [`07_hypotheses/P54_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P54_HYPOTHESES.tsv) | P54 | 2.1 kB |
| [`07_hypotheses/P55_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55_HYPOTHESES.tsv) | P55 | 2.0 kB |
| [`07_hypotheses/P55R2_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55R2_HYPOTHESES.tsv) | P55R2 | 2.2 kB |
| [`07_hypotheses/P55R3_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55R3_HYPOTHESES.tsv) | P55R3 | 1.9 kB |
| [`07_hypotheses/P55R4_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55R4_HYPOTHESES.tsv) | P55R4 | 853 B |
| [`07_hypotheses/P55R5_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55R5_HYPOTHESES.tsv) | P55R5 | 773 B |
| [`07_hypotheses/P55R6_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55R6_HYPOTHESES.tsv) | P55R6 | 608 B |
| [`07_hypotheses/P55R7_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55R7_HYPOTHESES.tsv) | P55R7 | 705 B |
| [`07_hypotheses/P55R8_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55R8_HYPOTHESES.tsv) | P55R8 | 1.1 kB |
| [`07_hypotheses/P55R9_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55R9_HYPOTHESES.tsv) | P55R9 | 1.2 kB |

### 08_theory — Phân tích toán/lý thuyết theo phase (17 file)

| File | Phase | Kích thước |
|---|---|---|
| [`08_theory/MATHEMATICAL_INSIGHTS.md`](KQML-Liver-Enhanced-Handoff/08_theory/MATHEMATICAL_INSIGHTS.md) | — | 4.7 kB |
| [`08_theory/P4_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P4_THEORY.md) | P4 | 5.9 kB |
| [`08_theory/P5_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P5_THEORY.md) | P5 | 3.0 kB |
| [`08_theory/P52_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P52_THEORY.md) | P52 | 4.3 kB |
| [`08_theory/P53_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P53_THEORY.md) | P53 | 5.9 kB |
| [`08_theory/P54_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P54_THEORY.md) | P54 | 5.0 kB |
| [`08_theory/P55_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55_THEORY.md) | P55 | 1.9 kB |
| [`08_theory/P55R2_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R2_THEORY.md) | P55R2 | 1.4 kB |
| [`08_theory/P55R3_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R3_THEORY.md) | P55R3 | 2.5 kB |
| [`08_theory/P55R4_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R4_THEORY.md) | P55R4 | 1.6 kB |
| [`08_theory/P55R5_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R5_THEORY.md) | P55R5 | 1.2 kB |
| [`08_theory/P55R6_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R6_THEORY.md) | P55R6 | 1.5 kB |
| [`08_theory/P55R7_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R7_THEORY.md) | P55R7 | 1.3 kB |
| [`08_theory/P55R8_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R8_THEORY.md) | P55R8 | 1.0 kB |
| [`08_theory/P55R9_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R9_THEORY.md) | P55R9 | 930 B |
| [`08_theory/P55R10_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R10_THEORY.md) | P55R10 | 455 B |
| [`08_theory/P55R11_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R11_THEORY.md) | P55R11 | 633 B |

### 09_datasets — Dữ liệu ILPD gốc, đặc tả benchmark tổng hợp (3 file)

| File | Phase | Kích thước |
|---|---|---|
| [`09_datasets/REGISTRY.md`](KQML-Liver-Enhanced-Handoff/09_datasets/REGISTRY.md) | — | 5.0 kB |
| [`09_datasets/raw/IndianLiverPatientDataset(ILPD).csv`](KQML-Liver-Enhanced-Handoff/09_datasets/raw/IndianLiverPatientDataset%28ILPD%29.csv) | — | 23.8 kB |
| [`09_datasets/synthetic/BENCHMARK_SPEC_V1.md`](KQML-Liver-Enhanced-Handoff/09_datasets/synthetic/BENCHMARK_SPEC_V1.md) | — | 3.5 kB |

### 11_methods — Registry phương pháp, method portfolio (2 file)

| File | Phase | Kích thước |
|---|---|---|
| [`11_methods/REGISTRY.md`](KQML-Liver-Enhanced-Handoff/11_methods/REGISTRY.md) | — | 5.0 kB |
| [`11_methods/P4_METHOD_PORTFOLIO.md`](KQML-Liver-Enhanced-Handoff/11_methods/P4_METHOD_PORTFOLIO.md) | P4 | 7.6 kB |

### 12_experiments — Toàn bộ thí nghiệm: protocol, script, log, kết quả thô (theo phase/round) (383 file)

#### 12_experiments/(chung) — Tài liệu chung cho các thí nghiệm (1 file)

| File | Kích thước |
|---|---|
| [`12_experiments/NEXT_EXPERIMENTS.md`](KQML-Liver-Enhanced-Handoff/12_experiments/NEXT_EXPERIMENTS.md) | 8.3 kB |

#### 12_experiments/P1 — P1 — Audit & tái lập (surrogate) bài báo gốc KQML-Liver (12 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P1/audit.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P1/audit.json) | 1.4 kB |
| [`12_experiments/P1/circuit_errors.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P1/circuit_errors.csv) | 3.2 kB |
| [`12_experiments/P1/epochs.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P1/epochs.csv) | 354.0 kB |
| [`12_experiments/P1/install_attempt.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P1/install_attempt.log) | 417 B |
| [`12_experiments/P1/loss_check.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P1/loss_check.json) | 309 B |
| [`12_experiments/P1/metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P1/metrics.csv) | 11.0 kB |
| [`12_experiments/P1/predictions.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P1/predictions.csv) | 402.0 kB |
| [`12_experiments/P1/protocol.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P1/protocol.md) | 705 B |
| [`12_experiments/P1/run.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P1/run.log) | 4.3 kB |
| [`12_experiments/P1/run_p1.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P1/run_p1.py) | 7.6 kB |
| [`12_experiments/P1/splits.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P1/splits.csv) | 121.1 kB |
| [`12_experiments/P1/summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P1/summary.csv) | 4.3 kB |

#### 12_experiments/P2 — P2 — Literature & synthetic structure benchmark, WDBC dev (17 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P2/classification_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/classification_metrics.csv) | 10.2 kB |
| [`12_experiments/P2/classification_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/classification_summary.csv) | 4.1 kB |
| [`12_experiments/P2/component_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/component_metrics.csv) | 640.9 kB |
| [`12_experiments/P2/ground_truth_components.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/ground_truth_components.csv) | 5.5 kB |
| [`12_experiments/P2/regression_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/regression_metrics.csv) | 130.1 kB |
| [`12_experiments/P2/regression_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/regression_summary.csv) | 44.9 kB |
| [`12_experiments/P2/run.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/run.log) | 1.3 kB |
| [`12_experiments/P2/run_meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/run_meta.json) | 459 B |
| [`12_experiments/P2/run_p2.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/run_p2.py) | 7.2 kB |
| [`12_experiments/P2/run_wdbc.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/run_wdbc.py) | 2.3 kB |
| [`12_experiments/P2/split_hashes.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/split_hashes.csv) | 22.4 kB |
| [`12_experiments/P2/wdbc.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/wdbc.log) | 0 B |
| [`12_experiments/P2/wdbc_dev_predictions.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/wdbc_dev_predictions.csv) | 44.5 kB |
| [`12_experiments/P2/wdbc_dev_splits.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/wdbc_dev_splits.csv) | 31.0 kB |
| [`12_experiments/P2/wdbc_meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/wdbc_meta.json) | 391 B |
| [`12_experiments/P2/wdbc_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/wdbc_metrics.csv) | 1.4 kB |
| [`12_experiments/P2/wdbc_reserved_ids.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P2/wdbc_reserved_ids.csv) | 440 B |

#### 12_experiments/P3 — P3 — Mechanism probes (CORR/ALIAS/HEAD/WIDTH/ILPD) (26 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P3/PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/PROTOCOL.md) | 1.5 kB |
| [`12_experiments/P3/RUN_META.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/RUN_META.json) | 547 B |
| [`12_experiments/P3/alias_bounds.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/alias_bounds.csv) | 1.4 kB |
| [`12_experiments/P3/alias_fit.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/alias_fit.csv) | 19.5 kB |
| [`12_experiments/P3/conditional_bayes.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/conditional_bayes.csv) | 4.3 kB |
| [`12_experiments/P3/corr.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/corr.log) | 622 B |
| [`12_experiments/P3/corr_components.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/corr_components.csv) | 2.9 MB |
| [`12_experiments/P3/corr_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/corr_metrics.csv) | 829.3 kB |
| [`12_experiments/P3/corr_splits.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/corr_splits.csv) | 12.4 kB |
| [`12_experiments/P3/corr_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/corr_summary.csv) | 171.5 kB |
| [`12_experiments/P3/counter.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/counter.log) | 18 B |
| [`12_experiments/P3/counter_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/counter_metrics.csv) | 24.2 kB |
| [`12_experiments/P3/fourier_check.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/fourier_check.csv) | 1.6 kB |
| [`12_experiments/P3/head.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/head.log) | 606 B |
| [`12_experiments/P3/head_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/head_metrics.csv) | 17.0 kB |
| [`12_experiments/P3/head_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/head_summary.csv) | 3.6 kB |
| [`12_experiments/P3/ilpd_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/ilpd_metrics.csv) | 2.8 kB |
| [`12_experiments/P3/ilpd_predictions.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/ilpd_predictions.csv) | 118.4 kB |
| [`12_experiments/P3/input_manifest_check.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/input_manifest_check.json) | 46 B |
| [`12_experiments/P3/other.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/other.log) | 62 B |
| [`12_experiments/P3/other_meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/other_meta.json) | 163 B |
| [`12_experiments/P3/run_alias_width_ilpd.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/run_alias_width_ilpd.py) | 5.3 kB |
| [`12_experiments/P3/run_corr.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/run_corr.py) | 4.9 kB |
| [`12_experiments/P3/run_counter.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/run_counter.py) | 1.5 kB |
| [`12_experiments/P3/run_head.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/run_head.py) | 3.4 kB |
| [`12_experiments/P3/width_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P3/width_metrics.csv) | 7.7 kB |

#### 12_experiments/P4 — P4 — Idea bank, lý thuyết, chọn 3 track RCSC/SIA/IWMB (6 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P4/P5_SCREENING_PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P4/P5_SCREENING_PROTOCOL.md) | 4.7 kB |
| [`12_experiments/P4/alias_optimized.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P4/alias_optimized.csv) | 780 B |
| [`12_experiments/P4/certificate_sanity.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P4/certificate_sanity.csv) | 347 B |
| [`12_experiments/P4/check_theory.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P4/check_theory.py) | 3.7 kB |
| [`12_experiments/P4/theory_check.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P4/theory_check.json) | 405 B |
| [`12_experiments/P4/theory_check.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P4/theory_check.log) | 3.0 kB |

#### 12_experiments/P5 — P5 — Screen RCSC/SIA/IWMB, hidden-world counterexample (FAIL) (59 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P5/PROTOCOL_ADDENDUM.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/PROTOCOL_ADDENDUM.md) | 3.9 kB |
| [`12_experiments/P5/a.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/a.log) | 359 B |
| [`12_experiments/P5/a2.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/a2.log) | 477 B |
| [`12_experiments/P5/a2_binomial_ci.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/a2_binomial_ci.csv) | 9.4 kB |
| [`12_experiments/P5/a2_intervals.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/a2_intervals.csv) | 8.5 MB |
| [`12_experiments/P5/a2_meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/a2_meta.json) | 78 B |
| [`12_experiments/P5/a2_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/a2_summary.csv) | 5.9 kB |
| [`12_experiments/P5/a_binomial_ci.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/a_binomial_ci.csv) | 7.5 kB |
| [`12_experiments/P5/a_design.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/a_design.csv) | 241.0 kB |
| [`12_experiments/P5/a_intervals.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/a_intervals.csv) | 7.3 MB |
| [`12_experiments/P5/a_meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/a_meta.json) | 150 B |
| [`12_experiments/P5/a_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/a_summary.csv) | 4.8 kB |
| [`12_experiments/P5/b.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/b.log) | 30 B |
| [`12_experiments/P5/b2.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/b2.log) | 29 B |
| [`12_experiments/P5/b2_meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/b2_meta.json) | 43 B |
| [`12_experiments/P5/b2_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/b2_metrics.csv) | 146.1 kB |
| [`12_experiments/P5/b2_selections.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/b2_selections.json) | 199.6 kB |
| [`12_experiments/P5/b2_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/b2_summary.csv) | 14.4 kB |
| [`12_experiments/P5/b3_conditional.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/b3_conditional.csv) | 490.5 kB |
| [`12_experiments/P5/b3_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/b3_summary.csv) | 1.1 kB |
| [`12_experiments/P5/b_meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/b_meta.json) | 44 B |
| [`12_experiments/P5/b_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/b_metrics.csv) | 107.6 kB |
| [`12_experiments/P5/b_selections.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/b_selections.json) | 147.9 kB |
| [`12_experiments/P5/b_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/b_summary.csv) | 10.6 kB |
| [`12_experiments/P5/boundary.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/boundary.log) | 322 B |
| [`12_experiments/P5/boundary_meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/boundary_meta.json) | 66 B |
| [`12_experiments/P5/boundary_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/boundary_metrics.csv) | 4.9 MB |
| [`12_experiments/P5/boundary_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/boundary_summary.csv) | 2.9 kB |
| [`12_experiments/P5/c.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/c.log) | 362 B |
| [`12_experiments/P5/c2.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/c2.log) | 30 B |
| [`12_experiments/P5/c2_arrays.npz`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/c2_arrays.npz) | 3.2 MB |
| [`12_experiments/P5/c2_meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/c2_meta.json) | 101 B |
| [`12_experiments/P5/c2_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/c2_metrics.csv) | 100.6 kB |
| [`12_experiments/P5/c2_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/c2_summary.csv) | 9.6 kB |
| [`12_experiments/P5/c3_fixed_penalty.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/c3_fixed_penalty.csv) | 16.7 kB |
| [`12_experiments/P5/c3_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/c3_summary.csv) | 1.2 kB |
| [`12_experiments/P5/c_arrays.npz`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/c_arrays.npz) | 2.6 MB |
| [`12_experiments/P5/c_meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/c_meta.json) | 101 B |
| [`12_experiments/P5/c_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/c_metrics.csv) | 80.7 kB |
| [`12_experiments/P5/c_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/c_summary.csv) | 7.7 kB |
| [`12_experiments/P5/common.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/common.py) | 1.5 kB |
| [`12_experiments/P5/diagnostics.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/diagnostics.log) | 24 B |
| [`12_experiments/P5/diagnostics_meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/diagnostics_meta.json) | 108 B |
| [`12_experiments/P5/environment.txt`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/environment.txt) | 226 B |
| [`12_experiments/P5/h011_diagnostic.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/h011_diagnostic.csv) | 1.5 MB |
| [`12_experiments/P5/h011_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/h011_summary.csv) | 706 B |
| [`12_experiments/P5/hidden.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/hidden.log) | 1.9 kB |
| [`12_experiments/P5/hidden_meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/hidden_meta.json) | 100 B |
| [`12_experiments/P5/hidden_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/hidden_metrics.csv) | 490.6 kB |
| [`12_experiments/P5/hidden_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/hidden_summary.csv) | 1.7 kB |
| [`12_experiments/P5/run_a.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/run_a.py) | 3.2 kB |
| [`12_experiments/P5/run_a2.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/run_a2.py) | 3.4 kB |
| [`12_experiments/P5/run_b.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/run_b.py) | 3.4 kB |
| [`12_experiments/P5/run_b2.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/run_b2.py) | 4.5 kB |
| [`12_experiments/P5/run_boundary.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/run_boundary.py) | 2.2 kB |
| [`12_experiments/P5/run_c.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/run_c.py) | 6.0 kB |
| [`12_experiments/P5/run_c2.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/run_c2.py) | 6.3 kB |
| [`12_experiments/P5/run_diagnostics.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/run_diagnostics.py) | 4.1 kB |
| [`12_experiments/P5/run_hidden.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P5/run_hidden.py) | 1.4 kB |

#### 12_experiments/P52 — P5.2 — Smooth hidden worlds, support-aware LP intervals, acquisition (FAIL) (18 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P52/PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/PROTOCOL.md) | 1.8 kB |
| [`12_experiments/P52/acquisition.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/acquisition.csv) | 180.2 kB |
| [`12_experiments/P52/audit.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/audit.log) | 1.1 kB |
| [`12_experiments/P52/audit.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/audit.py) | 1.6 kB |
| [`12_experiments/P52/guarded.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/guarded.csv) | 88.4 kB |
| [`12_experiments/P52/hidden.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/hidden.csv) | 454.9 kB |
| [`12_experiments/P52/intervals.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/intervals.csv) | 869.2 kB |
| [`12_experiments/P52/meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/meta.json) | 460 B |
| [`12_experiments/P52/oracle_knapsack.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/oracle_knapsack.csv) | 21.9 kB |
| [`12_experiments/P52/round2.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/round2.csv) | 279.1 kB |
| [`12_experiments/P52/round2.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/round2.log) | 48 B |
| [`12_experiments/P52/round2_solver.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/round2_solver.csv) | 19.8 kB |
| [`12_experiments/P52/round2_weights.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/round2_weights.csv) | 244.3 kB |
| [`12_experiments/P52/run.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/run.log) | 865 B |
| [`12_experiments/P52/run.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/run.py) | 7.7 kB |
| [`12_experiments/P52/run_round2.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/run_round2.py) | 4.4 kB |
| [`12_experiments/P52/selected.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/selected.csv) | 69.2 kB |
| [`12_experiments/P52/weights.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P52/weights.csv) | 60.6 kB |

#### 12_experiments/P53 — P5.3 — Ordinal witness, prior-shift transport, affine geometry ILPD (30 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P53/PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/PROTOCOL.md) | 2.6 kB |
| [`12_experiments/P53/environment.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/environment.json) | 113 B |
| [`12_experiments/P53/geometry.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/geometry.log) | 1.7 kB |
| [`12_experiments/P53/geometry_checks.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/geometry_checks.csv) | 1.5 kB |
| [`12_experiments/P53/geometry_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/geometry_metrics.csv) | 3.1 kB |
| [`12_experiments/P53/geometry_predictions.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/geometry_predictions.csv) | 197.0 kB |
| [`12_experiments/P53/geometry_singular_values.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/geometry_singular_values.csv) | 3.5 kB |
| [`12_experiments/P53/geometry_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/geometry_summary.csv) | 1.2 kB |
| [`12_experiments/P53/ordinal.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/ordinal.log) | 358 B |
| [`12_experiments/P53/ordinal_extended.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/ordinal_extended.csv) | 234.8 kB |
| [`12_experiments/P53/ordinal_extended.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/ordinal_extended.log) | 436 B |
| [`12_experiments/P53/ordinal_extended_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/ordinal_extended_summary.csv) | 909 B |
| [`12_experiments/P53/ordinal_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/ordinal_metrics.csv) | 314.3 kB |
| [`12_experiments/P53/ordinal_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/ordinal_summary.csv) | 1.1 kB |
| [`12_experiments/P53/ordinal_truth.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/ordinal_truth.json) | 3.8 kB |
| [`12_experiments/P53/ordinal_universal.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/ordinal_universal.csv) | 129.9 kB |
| [`12_experiments/P53/ordinal_universal.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/ordinal_universal.log) | 31 B |
| [`12_experiments/P53/ordinal_universal_meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/ordinal_universal_meta.json) | 180 B |
| [`12_experiments/P53/ordinal_universal_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/ordinal_universal_summary.csv) | 598 B |
| [`12_experiments/P53/paired_screen.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/paired_screen.csv) | 3.1 kB |
| [`12_experiments/P53/run_geometry.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/run_geometry.py) | 3.8 kB |
| [`12_experiments/P53/run_ordinal.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/run_ordinal.py) | 4.5 kB |
| [`12_experiments/P53/run_ordinal_control.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/run_ordinal_control.py) | 2.8 kB |
| [`12_experiments/P53/run_ordinal_extended.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/run_ordinal_extended.py) | 2.6 kB |
| [`12_experiments/P53/run_transport.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/run_transport.py) | 2.9 kB |
| [`12_experiments/P53/transport.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/transport.log) | 27 B |
| [`12_experiments/P53/transport_meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/transport_meta.json) | 96 B |
| [`12_experiments/P53/transport_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/transport_metrics.csv) | 1.2 MB |
| [`12_experiments/P53/transport_population.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/transport_population.csv) | 7.6 kB |
| [`12_experiments/P53/transport_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P53/transport_summary.csv) | 29.3 kB |

#### 12_experiments/P54 — P5.4 — Ordinal grid/high-dim/stratified (đóng nhánh ordinal) (21 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P54/PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/PROTOCOL.md) | 1.9 kB |
| [`12_experiments/P54/audit_results.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/audit_results.py) | 1.1 kB |
| [`12_experiments/P54/grid.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/grid.csv) | 447.9 kB |
| [`12_experiments/P54/grid.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/grid.log) | 1.3 kB |
| [`12_experiments/P54/grid_meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/grid_meta.json) | 49 B |
| [`12_experiments/P54/grid_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/grid_summary.csv) | 4.9 kB |
| [`12_experiments/P54/high.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/high.csv) | 325.9 kB |
| [`12_experiments/P54/high.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/high.log) | 375 B |
| [`12_experiments/P54/high_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/high_summary.csv) | 1.1 kB |
| [`12_experiments/P54/model_audit.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/model_audit.csv) | 59.1 kB |
| [`12_experiments/P54/model_audit_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/model_audit_summary.csv) | 192 B |
| [`12_experiments/P54/model_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/model_metrics.csv) | 726 B |
| [`12_experiments/P54/paired.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/paired.csv) | 19.7 kB |
| [`12_experiments/P54/round2.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/round2.log) | 168 B |
| [`12_experiments/P54/round2.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/round2.py) | 5.9 kB |
| [`12_experiments/P54/round2_fast.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/round2_fast.log) | 236 B |
| [`12_experiments/P54/run.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/run.py) | 6.4 kB |
| [`12_experiments/P54/strat_fresh.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/strat_fresh.csv) | 80.5 kB |
| [`12_experiments/P54/strat_fresh_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/strat_fresh_summary.csv) | 552 B |
| [`12_experiments/P54/strat_replay.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/strat_replay.csv) | 10.3 kB |
| [`12_experiments/P54/strat_replay_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P54/strat_replay_summary.csv) | 945 B |

#### 12_experiments/P55 — P5.5-RP R1 — RF chống duplicate shortcut, minimax pilot allocation (21 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P55/PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/PROTOCOL.md) | 1.5 kB |
| [`12_experiments/P55/a.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/a.log) | 1.3 kB |
| [`12_experiments/P55/a_attempt1.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/a_attempt1.log) | 60 B |
| [`12_experiments/P55/a_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/a_metrics.csv) | 63.4 kB |
| [`12_experiments/P55/a_paired.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/a_paired.csv) | 967 B |
| [`12_experiments/P55/a_predictions.npz`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/a_predictions.npz) | 37.3 kB |
| [`12_experiments/P55/a_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/a_summary.csv) | 6.4 kB |
| [`12_experiments/P55/audit_and_budget_control.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/audit_and_budget_control.py) | 3.2 kB |
| [`12_experiments/P55/b.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/b.log) | 124 B |
| [`12_experiments/P55/b_all_budget.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/b_all_budget.csv) | 1.4 MB |
| [`12_experiments/P55/b_all_budget_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/b_all_budget_summary.csv) | 1.3 kB |
| [`12_experiments/P55/b_allocations.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/b_allocations.csv) | 434.1 kB |
| [`12_experiments/P55/b_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/b_metrics.csv) | 4.2 MB |
| [`12_experiments/P55/b_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/b_summary.csv) | 3.7 kB |
| [`12_experiments/P55/b_target_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/b_target_summary.csv) | 18.7 kB |
| [`12_experiments/P55/environment.txt`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/environment.txt) | 161.4 kB |
| [`12_experiments/P55/input_inventory.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/input_inventory.csv) | 39.6 kB |
| [`12_experiments/P55/master_pdf_extraction_check.txt`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/master_pdf_extraction_check.txt) | 113 B |
| [`12_experiments/P55/run_a.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/run_a.py) | 3.9 kB |
| [`12_experiments/P55/run_a_full.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/run_a_full.py) | 3.7 kB |
| [`12_experiments/P55/run_b.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55/run_b.py) | 2.5 kB |

#### 12_experiments/P55R2 — P5.5-RP R2 — Model merging (local matching + ridge) (20 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P55R2/PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/PROTOCOL.md) | 2.6 kB |
| [`12_experiments/P55R2/environment.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/environment.json) | 157 B |
| [`12_experiments/P55R2/followup/PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/followup/PROTOCOL.md) | 705 B |
| [`12_experiments/P55R2/followup/environment.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/followup/environment.json) | 157 B |
| [`12_experiments/P55R2/followup/gauge_checks.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/followup/gauge_checks.csv) | 544 B |
| [`12_experiments/P55R2/followup/metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/followup/metrics.csv) | 61.5 kB |
| [`12_experiments/P55R2/followup/predictions.npz`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/followup/predictions.npz) | 12.9 MB |
| [`12_experiments/P55R2/followup/run.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/followup/run.log) | 213 B |
| [`12_experiments/P55R2/followup/run.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/followup/run.py) | 7.2 kB |
| [`12_experiments/P55R2/followup/splits.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/followup/splits.csv) | 3.6 kB |
| [`12_experiments/P55R2/followup/summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/followup/summary.csv) | 9.8 kB |
| [`12_experiments/P55R2/followup/warnings.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/followup/warnings.json) | 36.9 kB |
| [`12_experiments/P55R2/gauge_checks.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/gauge_checks.csv) | 2.8 kB |
| [`12_experiments/P55R2/metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/metrics.csv) | 106.9 kB |
| [`12_experiments/P55R2/predictions.npz`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/predictions.npz) | 23.7 MB |
| [`12_experiments/P55R2/run.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/run.log) | 214 B |
| [`12_experiments/P55R2/run.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/run.py) | 6.2 kB |
| [`12_experiments/P55R2/splits.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/splits.csv) | 3.6 kB |
| [`12_experiments/P55R2/summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/summary.csv) | 16.7 kB |
| [`12_experiments/P55R2/warnings.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R2/warnings.json) | 3.7 kB |

#### 12_experiments/P55R3 — P5.5-RP R3 — Mask observation-order dưới MCAR (19 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P55R3/FOLLOWUP_PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/FOLLOWUP_PROTOCOL.md) | 726 B |
| [`12_experiments/P55R3/PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/PROTOCOL.md) | 2.3 kB |
| [`12_experiments/P55R3/balanced.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/balanced.log) | 44 B |
| [`12_experiments/P55R3/balanced.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/balanced.py) | 3.2 kB |
| [`12_experiments/P55R3/exact.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/exact.json) | 708 B |
| [`12_experiments/P55R3/mask_counts.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/mask_counts.csv) | 16.3 kB |
| [`12_experiments/P55R3/meta.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/meta.json) | 144 B |
| [`12_experiments/P55R3/real.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/real.csv) | 12.4 kB |
| [`12_experiments/P55R3/real_balanced.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/real_balanced.csv) | 10.0 kB |
| [`12_experiments/P55R3/real_balanced_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/real_balanced_summary.csv) | 2.4 kB |
| [`12_experiments/P55R3/real_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/real_summary.csv) | 3.2 kB |
| [`12_experiments/P55R3/run.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/run.log) | 66 B |
| [`12_experiments/P55R3/run.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/run.py) | 5.9 kB |
| [`12_experiments/P55R3/sign_test.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/sign_test.csv) | 954 B |
| [`12_experiments/P55R3/sign_test.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/sign_test.py) | 592 B |
| [`12_experiments/P55R3/splits.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/splits.json) | 9.4 kB |
| [`12_experiments/P55R3/splits_balanced.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/splits_balanced.json) | 9.4 kB |
| [`12_experiments/P55R3/synthetic.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/synthetic.csv) | 110.2 kB |
| [`12_experiments/P55R3/synthetic_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R3/synthetic_summary.csv) | 7.7 kB |

#### 12_experiments/P55R4 — P5.5-RP R4 — Finite-horizon GD ambiguity, frozen-NTK (22 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P55R4/FAILURE_MODES.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/FAILURE_MODES.md) | 1.1 kB |
| [`12_experiments/P55R4/PROTOCOL_EXACT.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/PROTOCOL_EXACT.md) | 844 B |
| [`12_experiments/P55R4/PROTOCOL_NEURAL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/PROTOCOL_NEURAL.md) | 1.5 kB |
| [`12_experiments/P55R4/REPRODUCTION_LEDGER.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/REPRODUCTION_LEDGER.md) | 1.3 kB |
| [`12_experiments/P55R4/environment.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/environment.json) | 129 B |
| [`12_experiments/P55R4/exact.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/exact.csv) | 21.4 kB |
| [`12_experiments/P55R4/exact.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/exact.log) | 584 B |
| [`12_experiments/P55R4/exact.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/exact.py) | 1.7 kB |
| [`12_experiments/P55R4/exact_pairs.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/exact_pairs.csv) | 6.5 kB |
| [`12_experiments/P55R4/input_read_inventory.tsv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/input_read_inventory.tsv) | 28.2 kB |
| [`12_experiments/P55R4/neural.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/neural.csv) | 34.5 kB |
| [`12_experiments/P55R4/neural.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/neural.log) | 1.5 kB |
| [`12_experiments/P55R4/neural.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/neural.py) | 3.8 kB |
| [`12_experiments/P55R4/neural_paired.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/neural_paired.csv) | 4.4 kB |
| [`12_experiments/P55R4/neural_splits.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/neural_splits.csv) | 29.2 kB |
| [`12_experiments/P55R4/neural_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/neural_summary.csv) | 920 B |
| [`12_experiments/P55R4/posthoc.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/posthoc.log) | 860 B |
| [`12_experiments/P55R4/posthoc.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/posthoc.py) | 1.3 kB |
| [`12_experiments/P55R4/posthoc_paired_ci.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/posthoc_paired_ci.csv) | 532 B |
| [`12_experiments/P55R4/posthoc_trained_only.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/posthoc_trained_only.csv) | 2.4 kB |
| [`12_experiments/P55R4/repo_access.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/repo_access.log) | 115 B |
| [`12_experiments/P55R4/weights.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R4/weights.csv) | 42.8 kB |

#### 12_experiments/P55R5 — P5.5-RP R5 — Plasticity dài hạn, stochastic quadratic (18 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P55R5/FAILURE_MODES.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/FAILURE_MODES.md) | 867 B |
| [`12_experiments/P55R5/PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/PROTOCOL.md) | 1.6 kB |
| [`12_experiments/P55R5/REPRODUCTION_LEDGER.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/REPRODUCTION_LEDGER.md) | 782 B |
| [`12_experiments/P55R5/STOCH_PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/STOCH_PROTOCOL.md) | 727 B |
| [`12_experiments/P55R5/clone.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/clone.log) | 163 B |
| [`12_experiments/P55R5/environment.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/environment.json) | 244 B |
| [`12_experiments/P55R5/fresh_pairs.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/fresh_pairs.csv) | 1.2 kB |
| [`12_experiments/P55R5/paired_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/paired_metrics.csv) | 7.8 kB |
| [`12_experiments/P55R5/raw.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/raw.csv) | 33.5 kB |
| [`12_experiments/P55R5/run.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/run.log) | 991 B |
| [`12_experiments/P55R5/run.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/run.py) | 3.8 kB |
| [`12_experiments/P55R5/stoch.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/stoch.log) | 301 B |
| [`12_experiments/P55R5/stoch_exact.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/stoch_exact.csv) | 14.2 kB |
| [`12_experiments/P55R5/stoch_exact.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/stoch_exact.py) | 1.3 kB |
| [`12_experiments/P55R5/stoch_pairs.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/stoch_pairs.csv) | 3.8 kB |
| [`12_experiments/P55R5/summarize.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/summarize.py) | 1.5 kB |
| [`12_experiments/P55R5/summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/summary.csv) | 1.0 kB |
| [`12_experiments/P55R5/summary.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R5/summary.log) | 2.0 kB |

#### 12_experiments/P55R6 — P5.5-RP R6 — TTA two-world ambiguity, TENT (11 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P55R6/FAILURE_MODES.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R6/FAILURE_MODES.md) | 1.0 kB |
| [`12_experiments/P55R6/PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R6/PROTOCOL.md) | 2.9 kB |
| [`12_experiments/P55R6/REPRODUCTION_LEDGER.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R6/REPRODUCTION_LEDGER.md) | 845 B |
| [`12_experiments/P55R6/audit.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R6/audit.csv) | 68.5 kB |
| [`12_experiments/P55R6/environment.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R6/environment.json) | 300 B |
| [`12_experiments/P55R6/exact.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R6/exact.csv) | 21.2 kB |
| [`12_experiments/P55R6/exact.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R6/exact.log) | 1.7 kB |
| [`12_experiments/P55R6/exact.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R6/exact.py) | 3.3 kB |
| [`12_experiments/P55R6/neural.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R6/neural.csv) | 7.4 kB |
| [`12_experiments/P55R6/neural.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R6/neural.log) | 674 B |
| [`12_experiments/P55R6/neural.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R6/neural.py) | 3.1 kB |

#### 12_experiments/P55R7 — P5.5-RP R7 — Noisy-label sample selection (MEE) (12 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P55R7/FAILURE_MODES.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R7/FAILURE_MODES.md) | 1.2 kB |
| [`12_experiments/P55R7/PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R7/PROTOCOL.md) | 1.5 kB |
| [`12_experiments/P55R7/REPRODUCTION_LEDGER.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R7/REPRODUCTION_LEDGER.md) | 1.0 kB |
| [`12_experiments/P55R7/bootstrap.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R7/bootstrap.csv) | 197 B |
| [`12_experiments/P55R7/candidate_scores.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R7/candidate_scores.csv) | 2.1 MB |
| [`12_experiments/P55R7/environment.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R7/environment.json) | 244 B |
| [`12_experiments/P55R7/invariance.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R7/invariance.csv) | 9.8 kB |
| [`12_experiments/P55R7/invariance_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R7/invariance_summary.csv) | 1.6 kB |
| [`12_experiments/P55R7/retrain.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R7/retrain.csv) | 5.5 kB |
| [`12_experiments/P55R7/retrain_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R7/retrain_summary.csv) | 832 B |
| [`12_experiments/P55R7/run.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R7/run.log) | 2.7 kB |
| [`12_experiments/P55R7/run.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R7/run.py) | 5.0 kB |

#### 12_experiments/P55R8 — P5.5-RP R8 — Tái lập missingness-shift (Zhou 2023) (21 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P55R8/FAILURE_MODES.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/FAILURE_MODES.md) | 1.0 kB |
| [`12_experiments/P55R8/FIG2A_PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/FIG2A_PROTOCOL.md) | 1.2 kB |
| [`12_experiments/P55R8/POPULATION_PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/POPULATION_PROTOCOL.md) | 942 B |
| [`12_experiments/P55R8/PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/PROTOCOL.md) | 2.5 kB |
| [`12_experiments/P55R8/REPRODUCTION_LEDGER.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/REPRODUCTION_LEDGER.md) | 1.0 kB |
| [`12_experiments/P55R8/bootstrap.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/bootstrap.csv) | 1.1 kB |
| [`12_experiments/P55R8/diagnostics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/diagnostics.csv) | 49.5 kB |
| [`12_experiments/P55R8/environment.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/environment.json) | 114 B |
| [`12_experiments/P55R8/fig2a.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/fig2a.log) | 1.3 kB |
| [`12_experiments/P55R8/fig2a_raw.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/fig2a_raw.csv) | 130.4 kB |
| [`12_experiments/P55R8/fig2a_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/fig2a_summary.csv) | 5.0 kB |
| [`12_experiments/P55R8/figure2a.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/figure2a.py) | 1.7 kB |
| [`12_experiments/P55R8/paired.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/paired.csv) | 61.5 kB |
| [`12_experiments/P55R8/population.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/population.csv) | 1.2 kB |
| [`12_experiments/P55R8/population.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/population.log) | 1.0 kB |
| [`12_experiments/P55R8/population.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/population.py) | 1.6 kB |
| [`12_experiments/P55R8/raw.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/raw.csv) | 147.9 kB |
| [`12_experiments/P55R8/run.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/run.log) | 3.2 kB |
| [`12_experiments/P55R8/run.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/run.py) | 4.4 kB |
| [`12_experiments/P55R8/splits.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/splits.csv) | 3.6 kB |
| [`12_experiments/P55R8/summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R8/summary.csv) | 3.2 kB |

#### 12_experiments/P55R9 — P5.5-RP R9 — Conformal với delayed feedback (25 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P55R9/FAILURE_MODES.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/FAILURE_MODES.md) | 1.4 kB |
| [`12_experiments/P55R9/FOLLOWUP_PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/FOLLOWUP_PROTOCOL.md) | 1.8 kB |
| [`12_experiments/P55R9/PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/PROTOCOL.md) | 3.9 kB |
| [`12_experiments/P55R9/PROTOCOL_ORIGINAL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/PROTOCOL_ORIGINAL.md) | 3.5 kB |
| [`12_experiments/P55R9/REPRODUCTION_LEDGER.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/REPRODUCTION_LEDGER.md) | 1.4 kB |
| [`12_experiments/P55R9/attempt1.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/attempt1.log) | 267 B |
| [`12_experiments/P55R9/checks.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/checks.csv) | 17.4 kB |
| [`12_experiments/P55R9/data_splits.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/data_splits.csv) | 193 B |
| [`12_experiments/P55R9/environment.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/environment.json) | 114 B |
| [`12_experiments/P55R9/fallback_decomposition.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/fallback_decomposition.csv) | 4.0 kB |
| [`12_experiments/P55R9/followup.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/followup.log) | 822 B |
| [`12_experiments/P55R9/followup.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/followup.py) | 5.9 kB |
| [`12_experiments/P55R9/followup_metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/followup_metrics.csv) | 213.6 kB |
| [`12_experiments/P55R9/followup_protocol.sha256`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/followup_protocol.sha256) | 87 B |
| [`12_experiments/P55R9/followup_raw.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/followup_raw.csv) | 18.0 MB |
| [`12_experiments/P55R9/followup_selected.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/followup_selected.csv) | 11.0 kB |
| [`12_experiments/P55R9/followup_summary.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/followup_summary.json) | 614 B |
| [`12_experiments/P55R9/metrics.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/metrics.csv) | 97.1 kB |
| [`12_experiments/P55R9/protocol.sha256`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/protocol.sha256) | 87 B |
| [`12_experiments/P55R9/protocol_amended.sha256`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/protocol_amended.sha256) | 78 B |
| [`12_experiments/P55R9/raw.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/raw.csv) | 11.2 MB |
| [`12_experiments/P55R9/run.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/run.log) | 1.7 kB |
| [`12_experiments/P55R9/run.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/run.py) | 6.6 kB |
| [`12_experiments/P55R9/selected.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/selected.csv) | 9.8 kB |
| [`12_experiments/P55R9/summary.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R9/summary.json) | 532 B |

#### 12_experiments/P55R10 — P5.5-RP R10 — Audit hồi cứu (không fit mới) (13 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P55R10/FAILURE_MODES.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R10/FAILURE_MODES.md) | 533 B |
| [`12_experiments/P55R10/PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R10/PROTOCOL.md) | 2.0 kB |
| [`12_experiments/P55R10/REPRODUCTION_LEDGER.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R10/REPRODUCTION_LEDGER.md) | 1.2 kB |
| [`12_experiments/P55R10/attempt1.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R10/attempt1.log) | 453 B |
| [`12_experiments/P55R10/audit.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R10/audit.log) | 5.4 kB |
| [`12_experiments/P55R10/audit.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R10/audit.py) | 7.0 kB |
| [`12_experiments/P55R10/leave_dataset_out.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R10/leave_dataset_out.csv) | 901 B |
| [`12_experiments/P55R10/metric_reconstruction.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R10/metric_reconstruction.csv) | 99 B |
| [`12_experiments/P55R10/paired_audit.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R10/paired_audit.csv) | 3.1 kB |
| [`12_experiments/P55R10/paired_clusters.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R10/paired_clusters.csv) | 25.6 kB |
| [`12_experiments/P55R10/protocol.sha256`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R10/protocol.sha256) | 100 B |
| [`12_experiments/P55R10/selection_audit.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R10/selection_audit.csv) | 19.1 kB |
| [`12_experiments/P55R10/selection_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R10/selection_summary.csv) | 623 B |

#### 12_experiments/P55R11 — P5.5-RP R11 — Source contract audit TabFSBench (mới nhất) (11 file)

| File | Kích thước |
|---|---|
| [`12_experiments/P55R11/FAILURE_MODES.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R11/FAILURE_MODES.md) | 647 B |
| [`12_experiments/P55R11/PROTOCOL.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R11/PROTOCOL.md) | 1.6 kB |
| [`12_experiments/P55R11/REPRODUCTION_LEDGER.md`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R11/REPRODUCTION_LEDGER.md) | 958 B |
| [`12_experiments/P55R11/audit.log`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R11/audit.log) | 1.5 kB |
| [`12_experiments/P55R11/audit.py`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R11/audit.py) | 4.7 kB |
| [`12_experiments/P55R11/contract_checks.json`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R11/contract_checks.json) | 291 B |
| [`12_experiments/P55R11/effect_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R11/effect_summary.csv) | 505 B |
| [`12_experiments/P55R11/mask_effects.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R11/mask_effects.csv) | 14.4 kB |
| [`12_experiments/P55R11/permutation_audit.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R11/permutation_audit.csv) | 137.1 kB |
| [`12_experiments/P55R11/permutation_summary.csv`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R11/permutation_summary.csv) | 313 B |
| [`12_experiments/P55R11/protocol.sha256`](KQML-Liver-Enhanced-Handoff/12_experiments/P55R11/protocol.sha256) | 78 B |

### 13_results — Kết quả của notebook gốc (test metrics, training log) (2 file)

| File | Phase | Kích thước |
|---|---|---|
| [`13_results/test_metrics.json`](KQML-Liver-Enhanced-Handoff/13_results/test_metrics.json) | — | 368 B |
| [`13_results/training_log.csv`](KQML-Liver-Enhanced-Handoff/13_results/training_log.csv) | — | 4.1 kB |

### 14_findings — Registry findings (F001–F165) (1 file)

| File | Phase | Kích thước |
|---|---|---|
| [`14_findings/REGISTRY.md`](KQML-Liver-Enhanced-Handoff/14_findings/REGISTRY.md) | — | 27.9 kB |

### 15_negative_results — Negative results (1 file)

| File | Phase | Kích thước |
|---|---|---|
| [`15_negative_results/STATUS.md`](KQML-Liver-Enhanced-Handoff/15_negative_results/STATUS.md) | — | 6.8 kB |

### 16_contributions — Trạng thái đóng góp (contribution) (1 file)

| File | Phase | Kích thước |
|---|---|---|
| [`16_contributions/STATUS.md`](KQML-Liver-Enhanced-Handoff/16_contributions/STATUS.md) | — | 4.4 kB |

### 17_claim_evidence — Ma trận claim ↔ evidence (1 file)

| File | Phase | Kích thước |
|---|---|---|
| [`17_claim_evidence/CLAIM_EVIDENCE.md`](KQML-Liver-Enhanced-Handoff/17_claim_evidence/CLAIM_EVIDENCE.md) | — | 8.5 kB |

### 18_decision_history — Decision log (1 file)

| File | Phase | Kích thước |
|---|---|---|
| [`18_decision_history/DECISION_LOG.md`](KQML-Liver-Enhanced-Handoff/18_decision_history/DECISION_LOG.md) | — | 8.9 kB |

### 19_phase_reports — Báo cáo từng phase/round (21 file)

| File | Phase | Kích thước |
|---|---|---|
| [`19_phase_reports/INIT_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/INIT_REPORT.md) | INIT | 509 B |
| [`19_phase_reports/P0_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P0_REPORT.md) | P0 | 3.4 kB |
| [`19_phase_reports/P1_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P1_REPORT.md) | P1 | 8.3 kB |
| [`19_phase_reports/P2_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P2_REPORT.md) | P2 | 4.1 kB |
| [`19_phase_reports/P3_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P3_REPORT.md) | P3 | 6.2 kB |
| [`19_phase_reports/P4_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P4_REPORT.md) | P4 | 3.5 kB |
| [`19_phase_reports/P5_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P5_REPORT.md) | P5 | 11.7 kB |
| [`19_phase_reports/P52_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P52_REPORT.md) | P52 | 5.5 kB |
| [`19_phase_reports/P53_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P53_REPORT.md) | P53 | 6.1 kB |
| [`19_phase_reports/P54_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P54_REPORT.md) | P54 | 3.9 kB |
| [`19_phase_reports/P55_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55_REPORT.md) | P55 | 3.1 kB |
| [`19_phase_reports/P55R2_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R2_REPORT.md) | P55R2 | 3.4 kB |
| [`19_phase_reports/P55R3_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R3_REPORT.md) | P55R3 | 3.1 kB |
| [`19_phase_reports/P55R4_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R4_REPORT.md) | P55R4 | 2.5 kB |
| [`19_phase_reports/P55R5_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R5_REPORT.md) | P55R5 | 4.0 kB |
| [`19_phase_reports/P55R6_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R6_REPORT.md) | P55R6 | 2.7 kB |
| [`19_phase_reports/P55R7_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R7_REPORT.md) | P55R7 | 2.1 kB |
| [`19_phase_reports/P55R8_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R8_REPORT.md) | P55R8 | 2.8 kB |
| [`19_phase_reports/P55R9_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R9_REPORT.md) | P55R9 | 2.4 kB |
| [`19_phase_reports/P55R10_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R10_REPORT.md) | P55R10 | 2.8 kB |
| [`19_phase_reports/P55R11_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R11_REPORT.md) | P55R11 | 1.9 kB |

### 20_source_code — Notebook mã nguồn gốc KQML-Liver (1 file)

| File | Phase | Kích thước |
|---|---|---|
| [`20_source_code/kqml-liver(1).ipynb`](KQML-Liver-Enhanced-Handoff/20_source_code/kqml-liver%281%29.ipynb) | — | 68.1 kB |

### 22_next_actions — Việc tiếp theo (1 file)

| File | Phase | Kích thước |
|---|---|---|
| [`22_next_actions/NEXT_ACTIONS.md`](KQML-Liver-Enhanced-Handoff/22_next_actions/NEXT_ACTIONS.md) | — | 5.0 kB |

### 23_transfer — Hồ sơ chuyển giao, snapshot lịch sử, script kiểm tra toàn vẹn (32 file)

| File | Phase | Kích thước |
|---|---|---|
| [`23_transfer/ALL_PHASE_REPORTS.md`](KQML-Liver-Enhanced-Handoff/23_transfer/ALL_PHASE_REPORTS.md) | — | 85.0 kB |
| [`23_transfer/ALL_REGISTRIES.md`](KQML-Liver-Enhanced-Handoff/23_transfer/ALL_REGISTRIES.md) | — | 341.1 kB |
| [`23_transfer/EXPERIMENT_FILE_INDEX.tsv`](KQML-Liver-Enhanced-Handoff/23_transfer/EXPERIMENT_FILE_INDEX.tsv) | — | 15.5 kB |
| [`23_transfer/HO_SO_CHUYEN_GIAO.md`](KQML-Liver-Enhanced-Handoff/23_transfer/HO_SO_CHUYEN_GIAO.md) | — | 16.6 kB |
| [`23_transfer/P54_snapshot/12_experiments/NEXT_EXPERIMENTS.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P54_snapshot/12_experiments/NEXT_EXPERIMENTS.md) | — | 3.3 kB |
| [`23_transfer/P54_snapshot/16_contributions/STATUS.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P54_snapshot/16_contributions/STATUS.md) | — | 2.7 kB |
| [`23_transfer/P54_snapshot/18_decision_history/DECISION_LOG.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P54_snapshot/18_decision_history/DECISION_LOG.md) | — | 4.8 kB |
| [`23_transfer/P54_snapshot/22_next_actions/NEXT_ACTIONS.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P54_snapshot/22_next_actions/NEXT_ACTIONS.md) | — | 719 B |
| [`23_transfer/P54_snapshot/AGENTS.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P54_snapshot/AGENTS.md) | — | 431 B |
| [`23_transfer/P54_snapshot/CHANGELOG.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P54_snapshot/CHANGELOG.md) | — | 2.2 kB |
| [`23_transfer/P54_snapshot/EXECUTIVE_SUMMARY.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P54_snapshot/EXECUTIVE_SUMMARY.md) | — | 723 B |
| [`23_transfer/P54_snapshot/HANDOFF_MANIFEST.json`](KQML-Liver-Enhanced-Handoff/23_transfer/P54_snapshot/HANDOFF_MANIFEST.json) | — | 34.4 kB |
| [`23_transfer/P54_snapshot/PROMPT_TIEP_TUC.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P54_snapshot/PROMPT_TIEP_TUC.md) | — | 768 B |
| [`23_transfer/P54_snapshot/README_CHUYEN_GIAO.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P54_snapshot/README_CHUYEN_GIAO.md) | — | 397 B |
| [`23_transfer/P54_snapshot/RESEARCH_STATE.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P54_snapshot/RESEARCH_STATE.md) | — | 856 B |
| [`23_transfer/P55R3_pre_V33_snapshot/00_project_context/KQML_Liver_Enhanced_Research_Master_Prompt.pdf`](KQML-Liver-Enhanced-Handoff/23_transfer/P55R3_pre_V33_snapshot/00_project_context/KQML_Liver_Enhanced_Research_Master_Prompt.pdf) | — | 211.5 kB |
| [`23_transfer/P55R3_pre_V33_snapshot/00_project_context/PROJECT_CONTEXT.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P55R3_pre_V33_snapshot/00_project_context/PROJECT_CONTEXT.md) | — | 595 B |
| [`23_transfer/P55R3_pre_V33_snapshot/02_research_master_plan/RESEARCH_MASTER_PLAN.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P55R3_pre_V33_snapshot/02_research_master_plan/RESEARCH_MASTER_PLAN.md) | — | 8.2 kB |
| [`23_transfer/P55R3_pre_V33_snapshot/02_research_master_plan/RESEARCH_RESOURCE_PLAN.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P55R3_pre_V33_snapshot/02_research_master_plan/RESEARCH_RESOURCE_PLAN.md) | — | 582 B |
| [`23_transfer/P55R3_pre_V33_snapshot/02_research_master_plan/RESEARCH_STRATEGY_EVOLUTION.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P55R3_pre_V33_snapshot/02_research_master_plan/RESEARCH_STRATEGY_EVOLUTION.md) | — | 269 B |
| [`23_transfer/P55R3_pre_V33_snapshot/18_decision_history/DECISION_LOG.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P55R3_pre_V33_snapshot/18_decision_history/DECISION_LOG.md) | — | 5.8 kB |
| [`23_transfer/P55R3_pre_V33_snapshot/22_next_actions/NEXT_ACTIONS.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P55R3_pre_V33_snapshot/22_next_actions/NEXT_ACTIONS.md) | — | 510 B |
| [`23_transfer/P55R3_pre_V33_snapshot/23_transfer/HO_SO_CHUYEN_GIAO.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P55R3_pre_V33_snapshot/23_transfer/HO_SO_CHUYEN_GIAO.md) | — | 11.8 kB |
| [`23_transfer/P55R3_pre_V33_snapshot/CHANGELOG.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P55R3_pre_V33_snapshot/CHANGELOG.md) | — | 2.8 kB |
| [`23_transfer/P55R3_pre_V33_snapshot/EXECUTIVE_SUMMARY.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P55R3_pre_V33_snapshot/EXECUTIVE_SUMMARY.md) | — | 1.5 kB |
| [`23_transfer/P55R3_pre_V33_snapshot/HANDOFF_MANIFEST.json`](KQML-Liver-Enhanced-Handoff/23_transfer/P55R3_pre_V33_snapshot/HANDOFF_MANIFEST.json) | — | 45.6 kB |
| [`23_transfer/P55R3_pre_V33_snapshot/ORIGINAL_MASTER_PROMPT.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P55R3_pre_V33_snapshot/ORIGINAL_MASTER_PROMPT.md) | — | 110.8 kB |
| [`23_transfer/P55R3_pre_V33_snapshot/PROMPT_TIEP_TUC.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P55R3_pre_V33_snapshot/PROMPT_TIEP_TUC.md) | — | 2.8 kB |
| [`23_transfer/P55R3_pre_V33_snapshot/README_CHUYEN_GIAO.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P55R3_pre_V33_snapshot/README_CHUYEN_GIAO.md) | — | 1.8 kB |
| [`23_transfer/P55R3_pre_V33_snapshot/RESEARCH_STATE.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P55R3_pre_V33_snapshot/RESEARCH_STATE.md) | — | 2.5 kB |
| [`23_transfer/verify_handoff.py`](KQML-Liver-Enhanced-Handoff/23_transfer/verify_handoff.py) | — | 666 B |
| [`23_transfer/P55_RADICAL_PIVOT_PLAN.md`](KQML-Liver-Enhanced-Handoff/23_transfer/P55_RADICAL_PIVOT_PLAN.md) | P55 | 4.7 kB |

## Phần 3 — Dòng thời gian: mỗi phase/round gồm những file nào

Thứ tự đúng theo thời gian (lưu ý tên file sắp xếp theo chữ cái sẽ đặt P55R10/R11 trước P55R2 — bảng này sửa lại thứ tự đó). Snapshot lịch sử trong `23_transfer/` không tính vào đây.

| # | Phase/Round | Báo cáo | Lý thuyết | Prior-art | Ideas | Hypotheses | Thí nghiệm |
|---|---|---|---|---|---|---|---|
| 1 | **INIT** — Khởi tạo: audit ban đầu, smoke test, provenance | [`19_phase_reports/INIT_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/INIT_REPORT.md) | — | — | — | — | — |
| 2 | **P0** — P0 — Research Master Plan, chọn chiến lược | [`19_phase_reports/P0_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P0_REPORT.md) | — | — | — | — | — |
| 3 | **P1** — P1 — Audit & tái lập (surrogate) bài báo gốc KQML-Liver | [`19_phase_reports/P1_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P1_REPORT.md) | — | — | — | — | `12_experiments/P1/` (12 file) |
| 4 | **P2** — P2 — Literature & synthetic structure benchmark, WDBC dev | [`19_phase_reports/P2_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P2_REPORT.md) | — | [`03_literature/P2_LITERATURE_MATRIX.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P2_LITERATURE_MATRIX.tsv)<br>[`03_literature/P2_NOVELTY_REVIEW.md`](KQML-Liver-Enhanced-Handoff/03_literature/P2_NOVELTY_REVIEW.md) | — | — | `12_experiments/P2/` (17 file) |
| 5 | **P3** — P3 — Mechanism probes (CORR/ALIAS/HEAD/WIDTH/ILPD) | [`19_phase_reports/P3_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P3_REPORT.md) | — | [`03_literature/P3_PRIOR_ART.md`](KQML-Liver-Enhanced-Handoff/03_literature/P3_PRIOR_ART.md) | — | — | `12_experiments/P3/` (26 file) |
| 6 | **P4** — P4 — Idea bank, lý thuyết, chọn 3 track RCSC/SIA/IWMB | [`19_phase_reports/P4_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P4_REPORT.md) | [`08_theory/P4_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P4_THEORY.md) | [`03_literature/P4_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P4_PRIOR_ART.tsv) | [`06_ideas/P4_IDEA_BANK.tsv`](KQML-Liver-Enhanced-Handoff/06_ideas/P4_IDEA_BANK.tsv)<br>[`06_ideas/P4_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P4_SELECTION.md) | [`07_hypotheses/P4_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P4_HYPOTHESES.tsv) | `12_experiments/P4/` (6 file) |
| 7 | **P5** — P5 — Screen RCSC/SIA/IWMB, hidden-world counterexample (FAIL) | [`19_phase_reports/P5_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P5_REPORT.md) | [`08_theory/P5_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P5_THEORY.md) | [`03_literature/P5_PRIOR_ART.md`](KQML-Liver-Enhanced-Handoff/03_literature/P5_PRIOR_ART.md) | — | [`07_hypotheses/P5_PIVOT_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P5_PIVOT_HYPOTHESES.tsv) | `12_experiments/P5/` (59 file) |
| 8 | **P52** — P5.2 — Smooth hidden worlds, support-aware LP intervals, acquisition (FAIL) | [`19_phase_reports/P52_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P52_REPORT.md) | [`08_theory/P52_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P52_THEORY.md) | [`03_literature/P52_PRIOR_ART.md`](KQML-Liver-Enhanced-Handoff/03_literature/P52_PRIOR_ART.md) | — | [`07_hypotheses/P52_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P52_HYPOTHESES.tsv) | `12_experiments/P52/` (18 file) |
| 9 | **P53** — P5.3 — Ordinal witness, prior-shift transport, affine geometry ILPD | [`19_phase_reports/P53_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P53_REPORT.md) | [`08_theory/P53_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P53_THEORY.md) | [`03_literature/P53_PRIOR_ART.md`](KQML-Liver-Enhanced-Handoff/03_literature/P53_PRIOR_ART.md) | [`06_ideas/P53_REASSESSMENT.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P53_REASSESSMENT.md) | [`07_hypotheses/P53_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P53_HYPOTHESES.tsv) | `12_experiments/P53/` (30 file) |
| 10 | **P54** — P5.4 — Ordinal grid/high-dim/stratified (đóng nhánh ordinal) | [`19_phase_reports/P54_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P54_REPORT.md) | [`08_theory/P54_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P54_THEORY.md) | [`03_literature/P54_PRIOR_ART.md`](KQML-Liver-Enhanced-Handoff/03_literature/P54_PRIOR_ART.md) | — | [`07_hypotheses/P54_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P54_HYPOTHESES.tsv) | `12_experiments/P54/` (21 file) |
| 11 | **P55** — P5.5-RP R1 — RF chống duplicate shortcut, minimax pilot allocation | [`19_phase_reports/P55_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55_REPORT.md) | [`08_theory/P55_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55_THEORY.md) | [`03_literature/P55_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55_PRIOR_ART.tsv) | [`06_ideas/P55_IDEA_BANK.tsv`](KQML-Liver-Enhanced-Handoff/06_ideas/P55_IDEA_BANK.tsv)<br>[`06_ideas/P55_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55_SELECTION.md) | [`07_hypotheses/P55_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55_HYPOTHESES.tsv) | `12_experiments/P55/` (21 file) |
| 12 | **P55R2** — P5.5-RP R2 — Model merging (local matching + ridge) | [`19_phase_reports/P55R2_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R2_REPORT.md) | [`08_theory/P55R2_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R2_THEORY.md) | [`03_literature/P55R2_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R2_PRIOR_ART.tsv) | [`06_ideas/P55R2_IDEA_BANK.tsv`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R2_IDEA_BANK.tsv)<br>[`06_ideas/P55R2_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R2_SELECTION.md) | [`07_hypotheses/P55R2_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55R2_HYPOTHESES.tsv) | `12_experiments/P55R2/` (20 file) |
| 13 | **P55R3** — P5.5-RP R3 — Mask observation-order dưới MCAR | [`19_phase_reports/P55R3_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R3_REPORT.md) | [`08_theory/P55R3_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R3_THEORY.md) | [`03_literature/P55R3_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R3_PRIOR_ART.tsv) | [`06_ideas/P55R3_IDEA_BANK.tsv`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R3_IDEA_BANK.tsv)<br>[`06_ideas/P55R3_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R3_SELECTION.md) | [`07_hypotheses/P55R3_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55R3_HYPOTHESES.tsv) | `12_experiments/P55R3/` (19 file) |
| 14 | **P55R4** — P5.5-RP R4 — Finite-horizon GD ambiguity, frozen-NTK | [`19_phase_reports/P55R4_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R4_REPORT.md) | [`08_theory/P55R4_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R4_THEORY.md) | [`03_literature/P55R4_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R4_PRIOR_ART.tsv) | [`06_ideas/P55R4_IDEA_BANK.tsv`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R4_IDEA_BANK.tsv)<br>[`06_ideas/P55R4_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R4_SELECTION.md) | [`07_hypotheses/P55R4_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55R4_HYPOTHESES.tsv) | `12_experiments/P55R4/` (22 file) |
| 15 | **P55R5** — P5.5-RP R5 — Plasticity dài hạn, stochastic quadratic | [`19_phase_reports/P55R5_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R5_REPORT.md) | [`08_theory/P55R5_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R5_THEORY.md) | [`03_literature/P55R5_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R5_PRIOR_ART.tsv) | — | [`07_hypotheses/P55R5_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55R5_HYPOTHESES.tsv) | `12_experiments/P55R5/` (18 file) |
| 16 | **P55R6** — P5.5-RP R6 — TTA two-world ambiguity, TENT | [`19_phase_reports/P55R6_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R6_REPORT.md) | [`08_theory/P55R6_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R6_THEORY.md) | [`03_literature/P55R6_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R6_PRIOR_ART.tsv) | [`06_ideas/P55R6_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R6_SELECTION.md) | [`07_hypotheses/P55R6_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55R6_HYPOTHESES.tsv) | `12_experiments/P55R6/` (11 file) |
| 17 | **P55R7** — P5.5-RP R7 — Noisy-label sample selection (MEE) | [`19_phase_reports/P55R7_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R7_REPORT.md) | [`08_theory/P55R7_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R7_THEORY.md) | [`03_literature/P55R7_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R7_PRIOR_ART.tsv) | [`06_ideas/P55R7_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R7_SELECTION.md) | [`07_hypotheses/P55R7_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55R7_HYPOTHESES.tsv) | `12_experiments/P55R7/` (12 file) |
| 18 | **P55R8** — P5.5-RP R8 — Tái lập missingness-shift (Zhou 2023) | [`19_phase_reports/P55R8_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R8_REPORT.md) | [`08_theory/P55R8_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R8_THEORY.md) | [`03_literature/P55R8_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R8_PRIOR_ART.tsv) | [`06_ideas/P55R8_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R8_SELECTION.md) | [`07_hypotheses/P55R8_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55R8_HYPOTHESES.tsv) | `12_experiments/P55R8/` (21 file) |
| 19 | **P55R9** — P5.5-RP R9 — Conformal với delayed feedback | [`19_phase_reports/P55R9_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R9_REPORT.md) | [`08_theory/P55R9_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R9_THEORY.md) | [`03_literature/P55R9_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R9_PRIOR_ART.tsv) | [`06_ideas/P55R9_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R9_SELECTION.md) | [`07_hypotheses/P55R9_HYPOTHESES.tsv`](KQML-Liver-Enhanced-Handoff/07_hypotheses/P55R9_HYPOTHESES.tsv) | `12_experiments/P55R9/` (25 file) |
| 20 | **P55R10** — P5.5-RP R10 — Audit hồi cứu (không fit mới) | [`19_phase_reports/P55R10_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R10_REPORT.md) | [`08_theory/P55R10_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R10_THEORY.md) | [`03_literature/P55R10_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R10_PRIOR_ART.tsv) | [`06_ideas/P55R10_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R10_SELECTION.md) | — | `12_experiments/P55R10/` (13 file) |
| 21 | **P55R11** — P5.5-RP R11 — Source contract audit TabFSBench (mới nhất) | [`19_phase_reports/P55R11_REPORT.md`](KQML-Liver-Enhanced-Handoff/19_phase_reports/P55R11_REPORT.md) | [`08_theory/P55R11_THEORY.md`](KQML-Liver-Enhanced-Handoff/08_theory/P55R11_THEORY.md) | [`03_literature/P55R11_PRIOR_ART.tsv`](KQML-Liver-Enhanced-Handoff/03_literature/P55R11_PRIOR_ART.tsv) | [`06_ideas/P55R11_SELECTION.md`](KQML-Liver-Enhanced-Handoff/06_ideas/P55R11_SELECTION.md) | — | `12_experiments/P55R11/` (11 file) |

## Phần 4 — Thông tin manifest

- **version**: P55-RP Round11 / Master Prompt V3.3
- **date**: 2026-12-10
- **master_prompt**: V3.3
- **strategy**: Prior-Art-Driven Scientific Breakthrough Search + Radical Pivot & Discovery/Benchmark Reuse; adaptive validity-first
- **phase**: Round11 bounded source-contract audit complete
- **gate**: G6 NOT PASSED; no P6
- **findings**: 165
- **hypotheses**: 84
- **ideas**: 87

