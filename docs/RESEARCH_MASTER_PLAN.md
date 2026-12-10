# Research Master Plan — KQML-Liver-Enhanced

| | |
|---|---|
| Phiên bản | **v0.2** (2026-12-09) — v0.1 duyệt ở D-009 (V3.1); v0.2 = cập nhật V3.2: thực thi tự chủ + overlay song song CPU (D-014..D-018) |
| Master Prompt | V3.2 (`handoff/ORIGINAL_MASTER_PROMPT.pdf`; V3.1 ở `handoff/history/`; khác biệt: `handoff/PROMPT_CHANGES_V3.1_to_V3.2.md`) |
| Chiến lược | **S′ = S + parallel portfolio execution** (`strategies/STRATEGY_S_STAGED_SYNTHESIS.md` + `strategies/STRATEGY_S_PRIME_PARALLEL.md`) |
| Thực thi song song | `KAGGLE_EXECUTION_PLAN.md`, `PARALLEL_EXPERIMENT_PLAN.md`, `configs/experiment_manifest.yaml`, `scripts/orchestration/` |
| Câu hỏi trung tâm | RQ\* — xem §1 |
| Tài liệu đi kèm | ROADMAP, WORKFLOW, QUALITY_CRITERIA, DECISION_GATES, RESOURCE_PLAN, RISK_REGISTER, KNOWLEDGE_MANAGEMENT, HANDOFF_PROTOCOL, DECISION_LOG |

## 0. Cách đọc
- Phase `Pn`, Step `Pn.k`, Substep `Pn.k.j`. Mỗi Phase có **thẻ Phase** (mục tiêu, câu hỏi, lý do, input, phương pháp/công cụ, tài nguyên, output/deliverables, phụ thuộc, rủi ro, quality criteria, completion criteria, decision gate, điều kiện chạy lại, dùng ở đâu sau đó) rồi danh sách Step/Substep có *output* và *điều kiện xong*.
- Phase tham chiếu 0–17 của prompt được ánh xạ ở §3; một số được gộp/tách có lý do.
- Mọi kết quả phải truy xuất về `experiments/Exxx_*/` (code + config + seed + log + results).

## 1. Mục tiêu & câu hỏi trung tâm
> **RQ\***: Trong hybrid KAN–PQC cho dữ liệu dạng bảng ít mẫu, module lượng tử đóng góp lớp hàm/inductive bias nào — nhất là cho tương tác giữa thuộc tính — mà thành phần cổ điển cùng ngân sách không tái tạo được; và có thể thiết kế mạch từ cấu trúc tương tác để biến đóng góp đó thành lợi ích đo được (sample efficiency, interaction recovery, interpretability, calibration) hay không?

Contribution mục tiêu theo kịch bản (quyết định tại G2, tiêu chí định lượng ở `RESEARCH_DECISION_GATES.md`):
- **α** phương pháp *interaction-structured hybrid KAN–PQC* + lý thuyết điều kiện lợi thế + bằng chứng đa dataset;
- **β** lý thuyết/phân tích dequantization của hybrid KAN–PQC + phương pháp quantum-inspired cổ điển;
- **γ** benchmark + protocol + negative results có hệ thống + insight cơ chế.

Không mục tiêu: tối đa hoá accuracy ILPD; tuyên bố quantum advantage không có bằng chứng; claim lâm sàng triển khai.

## 2. Tổng quan quy trình
```mermaid
flowchart TB
P0[P0 Init ✅]-->P1[P1 Deep audit ◐]
P1-->P2[P2 Reproduction & re-baseline]
P1-->P3[P3 Literature & novelty]
P2-->P4[P4 Datasets, protocol, synthetic suite]
P3-->P4
P4-->G1{{G1 Foundation}}
G1-->P5[P5 Questions → Ideas → Hypotheses]
P5-->P6[P6 Mechanism probing & theory<br/>T-MECH · T-INT · T-THEORY]
P6-->P7[P7 Iterative discovery loops]
P7-->P5
P7-->G2{{G2 Mechanism / scenario α β γ}}
G2-->|α, β|P8[P8 Method design & screening]
P8-->P9[P9 Mechanistic understanding]
P9-->P10[P10 Consolidation & protocol lock]
P10-->G3{{G3 Method lock}}
G2-->|γ|P11
G3-->P11[P11 Confirmatory benchmark]
P11-->P12[P12 Claims & adversarial review]
P12-->|critical weakness|P7
P12-->P13[P13 Paper & submission readiness]
P13-->G4{{G4 Submission ready}}
KM[[Continuous: knowledge mgmt + cumulative handoff]]-.-P0 & P5 & P11 & P13
```
Song song được: P2 ∥ P3; trong P6 ba track song song; P9 ∥ phần đầu P11-design; viết Related Work (P13) ∥ P11.
Bắt buộc tuần tự: G1 trước P5; G2 trước P8; G3 trước P11 (không tối ưu trên dữ liệu confirmatory).
Có thể lặp: P5↔P7 (nhiều iteration), P12→P7.
Có thể bỏ tuỳ kịch bản: P8–P10 (γ).

**Overlay song song (v0.2, V3.2 §18):** mọi lưới thí nghiệm khai báo trong `configs/experiment_manifest.yaml` và chạy qua orchestrator (`scripts/orchestration/orch.py`: plan → kernel → schedule → monitor → collect → merge → retry/resume) trên local + Kaggle CPU. Song song thêm so với v0.1: P4.1/P4.2/P4.5 ∥ P2 (agent riêng); thăm dò T-MECH/T-INT (exploratory, chỉ dữ liệu exploratory/synthetic) bắt đầu trước G1. Không song song hoá qua gate: G1→P5 confirmatory, G3→P11 vẫn tuần tự. Wave/DAG/critical path: `PARALLEL_EXPERIMENT_PLAN.md`.

## 3. Ánh xạ với 18 Phase tham khảo
| Prompt Phase | Plan | Ghi chú thay đổi |
|---|---|---|
| 0 | P0 | — |
| 1 | P1 | — |
| 2 | P2 | thêm component ablation rẻ (dequantization 1-qubit) vì PF-02 |
| 3 | P3 | thêm *novelty check có điều kiện* cho RQ\* và proposition |
| 4 | P4 | thêm phân vùng dataset exploratory/dev/confirmatory + pre-registration |
| 5, 6, 7 | P5 | **gộp**: câu hỏi, ý tưởng, giả thuyết sinh lặp trong cùng vòng; tách rời gây trễ và trùng lặp |
| 8 (theory) | P6 | **tách** phần lý thuyết thành track sớm T-THEORY gắn với probing |
| 8 (method), 9 | P8 | method design sau G2, không trước |
| 10 | P7 | — |
| 11 | P9 | — |
| 12 | P10 | thêm protocol lock |
| 13 | P11 | — |
| 14, 15 | P12 | gộp vì claim-evidence và reviewer simulation dùng chung ma trận |
| 16, 17 | P13 | gộp viết + chọn tạp chí + submission package |

---

## P0 — Project Initialization  ✅ (hoàn thành trong nhiệm vụ đầu, trừ P0.4.2)
| Trường | Nội dung |
|---|---|
| Mục tiêu | Repo nghiên cứu tái lập được, KB, trạng thái ban đầu |
| Câu hỏi | Môi trường gốc có tái tạo được không? Tài sản nào đã mất? |
| Input | repo `nhatlong113/KQML-Liver` @ `c49b57f`; notebook người dùng |
| Phương pháp/công cụ | git, uv, pinned env; sha256 |
| Output | `original/`, `data/raw/`, `env/requirements-pinned-py311.txt`, KB skeleton, `reports/PROJECT_INITIALIZATION_REPORT.md` |
| Phụ thuộc | — |
| Rủi ro | môi trường gốc là Python 3.10 (Kaggle) — env hiện tại 3.11 |
| Completion | env cài được + import OK + checksum ghi lại ✅ |
| Chạy lại khi | đổi version thư viện; mất dữ liệu |
- P0.1 Clone & import nguồn gốc ✅ → `original/` (README, PDF, assets, 2 notebook, LICENSE Apache-2.0 từ history).
- P0.2 Khôi phục dataset từ history + checksum ✅ → `data/raw/`, `datasets/DATASET_REGISTRY.md`.
- P0.3 KB & quy ước (registries, ID) ✅ → `docs/RESEARCH_KNOWLEDGE_MANAGEMENT.md`.
- P0.4 Môi trường: P0.4.1 pinned env py3.11 ✅; P0.4.2 thêm `pyproject`/lockfile + script chạy lại notebook gốc dạng `.py` (làm ở P2.1).
- P0.5 Blocker: không có quyền push `main` → làm trên `claude/stoic-thompson-a47ovf` (Q-02).

## P1 — Deep Research Audit  ◐ (sơ bộ xong: `reports/PRELIMINARY_AUDIT.md`)
| Trường | Nội dung |
|---|---|
| Mục tiêu | Hiểu toàn diện contribution, giả định, điểm yếu, cơ hội; reviewer-style assessment |
| Câu hỏi | Framework giải quyết gì? Thành phần nào có tiềm năng độc lập? Điều gì khiến reviewer Q1 từ chối? |
| Input | paper, notebook(s), README, figures |
| Phương pháp | đọc code từng cell; đối chiếu paper↔code; kiểm tra số (E000, E001); reviewer simulation 6 góc |
| Output | Research Audit Report, Reviewer-style Assessment, Weakness Analysis, Contribution Analysis, Architecture Analysis, Research Opportunity Map (`reports/RESEARCH_AUDIT.md`) |
| Phụ thuộc | P0 |
| Rủi ro | thiên kiến phê phán quá mức → luôn ghi "điểm mạnh khai thác được" |
| Quality | mọi nhận định có trích dẫn cell/dòng/trang hoặc số đo |
| Completion | 8 output trên; mỗi PF có trạng thái verified/unverified; Opportunity Map liên kết tới ≥ 10 RQ ứng viên |
| Gate | không gate riêng; input cho G1 |
| Chạy lại khi | nhận thêm code/feature-importance scripts của tác giả (PF-05) |
- P1.1 Paper↔code consistency matrix (mọi phương trình/claim paper ↔ cell) → bảng trong audit. *Xong khi* mọi equation/figure/table có dòng tương ứng.
- P1.2 Kiểm tra pipeline diễn giải (Table 2, Fig. 5): tìm/tái tạo cách tính importance trên feature gốc khi input là PCA/FA/LDA (PF-05). *Output*: kết luận reproducible/không.
- P1.3 Phân tích optimization: loss landscape đơn giản, ảnh hưởng class weights 13:1 + focal α=0.3 lên ngưỡng quyết định (PF-08).
- P1.4 Reviewer simulation 6 góc (ML, QC, KAN, XAI, stats, biomedical) → `reviewers/R0_original_paper.md`.
- P1.5 Opportunity Map: điểm yếu → câu hỏi nghiên cứu → hướng (liên kết `research_gaps/`).

## P2 — Baseline Reproduction & Re-baselining
| Trường | Nội dung |
|---|---|
| Mục tiêu | Tái lập kết quả gốc; định lượng ảnh hưởng của từng lựa chọn; thiết lập baseline tin cậy |
| Câu hỏi | Kết quả gốc có tái lập? Bao nhiêu phần đến từ 18-row removal, split, seed, epochs, threshold? PQC đóng góp gì so với KAN-only và Fourier link? |
| Input | `original/notebooks/kqml-liver.ipynb`, pinned env, ILPD |
| Phương pháp | notebook→script có config; grid nhạy cảm; repeated stratified CV; bootstrap CI; DeLong cho AUC trên cùng test |
| Công cụ | torch, pykan, pennylane, sklearn, interpret (EBM), xgboost/lightgbm/catboost, (tabpfn — kiểm tra license/CPU) |
| Tài nguyên | ~15–40 CPU-giờ (PQC 1 qubit rẻ; nhiều seed) |
| Output | `experiments/E010_*`–`E019_*`; `reports/BASELINE_VERIFICATION_REPORT.md`; bảng baseline đã sửa |
| Phụ thuộc | P0; một phần P1 |
| Rủi ro | không tái lập đúng do khác Python 3.10/3.11 hoặc nondeterminism pykan → chấp nhận sai số, ghi nhận |
| Quality | ≥ 10 seeds × 5 folds cho so sánh; CI 95%; không dùng test cho chọn siêu tham số |
| Completion | (1) bảng "gốc vs tái lập" với giải thích sai lệch; (2) sensitivity report; (3) baseline table có CI trên ILPD |
| Gate | input G1 (F1, F2) |
| Chạy lại khi | Q-01 được trả lời khác giả định; thay đổi protocol P4 |
- **P2.1 Exact reproduction** — P2.1.1 chuyển notebook thành `src/kqml_original/` + `configs/original.yaml` không đổi logic; P2.1.2 chạy với seed 42, so confusion matrix (kỳ vọng TP81/FN0/TN10/FP20, AUC 0.70 ± 0.01); P2.1.3 chạy 2 biến thể (psi 0.5/ep 200 và psi 0.502/ep 223). *Xong khi* khớp hoặc sai lệch được giải thích.
- **P2.2 Sensitivity / artifact analysis** — lưới: {18-row removed, kept} × 20 seeds × {split gốc, 5×5 repeated CV} × {fixed epochs, early stopping theo val} × {threshold 0.5, threshold chọn trên val}. Metrics: AUROC (chính), balanced acc, sens, spec, Brier, ECE. *Output*: phân rã phương sai theo yếu tố.
- **P2.3 Component ablation (rẻ, quan trọng)** — (a) KAN-only + linear head; (b) PQC → Fourier link bậc 14 cổ điển (dequantization chính xác, H-S01); (c) feature gốc vs PCA/FA/LDA; (d) bỏ `x·cos x`; (e) MLP cùng số tham số.
- **P2.4 Strong baselines cùng protocol** — majority, LR (L2), EBM/GA2M, RF, XGBoost, LightGBM, CatBoost, MLP, KAN (pykan), SVM-RBF, TabPFN (nếu khả thi). Ngân sách tuning báo cáo; nested CV.
- **P2.5 Báo cáo** — Baseline Verification Report + "corrected Table 1".

## P3 — Literature & Novelty Landscape (song song P2)
| Trường | Nội dung |
|---|---|
| Mục tiêu | Bản đồ prior art; kiểm tra novelty sớm cho RQ\*, proposition, ý tưởng lõi |
| Câu hỏi | Ai đã phân tích PQC như Fourier series/dequantize? Có Quantum-KAN/variational activation nào tương tự? Interaction-structured circuits đã có? ILPD literature inflation? |
| Input | `literature/LITERATURE_REGISTRY.md` (seed, **chưa xác minh**) |
| Phương pháp | tìm kiếm arXiv/Scholar/Semantic Scholar/OpenAlex; snowballing; đọc toàn văn công trình trọng yếu; prior-art matrix theo trục (function class, encoding, interaction, KAN-quantum, tabular benchmark, clinical ILPD) |
| Output | Literature Database, Prior-art Matrix, Landscape Report, Open Problems, Research Gap Map, Cross-disciplinary Idea Library, Related Repository Registry |
| Phụ thuộc | P1 (cho trục tìm kiếm) |
| Rủi ro | không truy cập toàn văn → ghi rõ "abstract-only"; trích dẫn sai → kiểm tra DOI/arXiv ID |
| Quality | mỗi mục: nguồn, ngày, ID, đã đọc gì (full/abstract), độ tin cậy; không trích dẫn chưa xác minh trong paper |
| Completion | ≥ 40 công trình liên quan được phân loại; ≥ 10 đọc toàn văn có phân tích sâu; novelty verdict cho RQ\*, Prop-1..3, I-01..I-10 |
| Gate | N1 trong G1 |
| Chạy lại khi | mỗi iteration P7 (cập nhật nhẹ); trước P13 (cập nhật đầy đủ) |
- P3.1 Xác minh literature seed (ID, nội dung thực).
- P3.2 Tìm kiếm có hệ thống theo 7 trục; log query + ngày.
- P3.3 Deep reading ~10–15 công trình trọng yếu (template: question, formulation, architecture, assumptions, experiments, strengths, weaknesses, open problems, transferable ideas).
- P3.4 **Novelty check có điều kiện**: với mỗi proposition/ý tưởng lõi → verdict {novel, partially known, known}. Kết quả cập nhật Strategy (trigger T1).
- P3.5 Contrarian search: công trình cho kết quả *trái kỳ vọng* về Quantum-KAN/QML tabular.
- P3.6 ILPD literature table: số báo cáo, protocol, có leakage/resampling trước split không.

## P4 — Datasets, Evaluation Protocol & Synthetic Benchmark
| Trường | Nội dung |
|---|---|
| Mục tiêu | Bộ dữ liệu thật + synthetic có ground truth; protocol thống nhất, pre-registered; phân vùng exploratory/dev/confirmatory |
| Câu hỏi | Dataset nào có tín hiệu interaction thật? Protocol nào cho phép so sánh công bằng và kiểm định? |
| Input | `datasets/DATASET_REGISTRY.md` (ứng viên); P2 kết quả; P3 |
| Phương pháp | data audit (duplicates, leakage, target definition, missingness, license, provenance); interaction screening bằng EBM pairwise/H-statistic; generator synthetic ANOVA |
| Output | Dataset Registry, Dataset Audit Report, Benchmark Specification, Synthetic Benchmark Suite (`benchmarks/synthetic/`), Preprocessing Pipeline (`src/data/`), Evaluation Scripts (`src/eval/`), Data Leakage Audit, `docs/PREREGISTRATION.md` |
| Rủi ro | ít dataset liver chất lượng; license; label ambiguity (vd. BUPA) |
| Completion | ≥ 4 dataset y sinh đạt audit (≥ 2 liver); synthetic generator kiểm thử (oracle recover ground truth); protocol frozen (hash ghi vào Decision Log) |
| Gate | F3, F4 trong G1 |
- P4.1 Thu thập & audit dataset (ứng viên ở registry): ILPD, HCV data, Hepatitis, Cirrhosis (Mayo PBC), BUPA (chỉ dùng có ghi chú target), + y sinh ngoài gan (CKD, heart disease, diabetes, breast cancer WDBC), + OpenML-CC18/tabular benchmark subset cho tổng quát hoá.
- P4.2 Interaction screening mỗi dataset (EBM pairwise gain vs main-effect-only, H-statistic, permutation test) → xếp hạng "interaction richness".
- P4.3 Phân vùng: **exploratory** (synthetic + ILPD + 1 dataset), **development** (2–4 dataset), **confirmatory locked** (≥ 2 dataset + synthetic seeds mới; không chạm tới trước G3).
- P4.4 Protocol: nested CV (outer 5×5 repeated, inner 5-fold), primary metric **AUROC** (đề xuất; khoá tại G1), secondary: balanced acc @ ngưỡng chọn trên inner val, Brier/ECE, interaction recovery (synthetic), sample-efficiency curve (AUC vs n ∈ {50,100,200,400,…}), params/qubits/circuit evals; thống kê: corrected resampled t-test (Nadeau–Bengio) per dataset, Wilcoxon signed-rank + Holm qua dataset, TOST cho equivalence (β).
- P4.5 Synthetic suite: f(x)=Σ main + Σ pairwise + Σ 3-way, tham số: bậc, số term, sparsity, frequency content, correlation giữa feature, noise, irrelevant features, n; ground truth ANOVA terms; logistic link cho classification. Kèm "adversarial tasks" có lợi cho phương pháp cổ điển.
- P4.6 Pre-registration: hypotheses chính, primary metric, phân tích thống kê, tiêu chí gate.

## G1 — Foundation Gate (xem `RESEARCH_DECISION_GATES.md`)
F1 reproduction status; F2 corrected baselines + CI; F3 protocol frozen; F4 synthetic validated; N1 novelty RQ\* not fully answered; U1 Q-01 resolved. Quyết định: Continue / Refine (lặp P2–P4) / Pivot (trigger T1/T2).

## P5 — Question → Idea → Hypothesis Generation (lặp)
| Trường | Nội dung |
|---|---|
| Mục tiêu | Tập RQ có chiều sâu, ý tưởng khác biệt thật, giả thuyết cơ chế có thể bác bỏ |
| Input | audit, baselines, literature gaps, findings P7 |
| Phương pháp | first-principles, analogy, cross-domain, assumption relaxation, mechanism inversion, failure-driven, counterexample; **một lượt divergent ngoài trục RQ\*** bắt buộc mỗi vòng lớn |
| Output | Scientific Question Registry, Research Problem Map, Idea Bank + Novelty Matrix + Ranking, Hypothesis Registry (đủ 20 trường), Priority Matrix, Hypothesis Dependency Graph |
| Quality | xem `RESEARCH_QUALITY_CRITERIA.md` §2–3; ý tưởng không là đổi tên/biến thể nhỏ |
| Completion (vòng đầu) | ≥ 15 RQ; 50–100 ý tưởng (nếu giữ được chiều sâu) → ≤ 10 candidate directions; ≥ 20 hypotheses đủ trường, ≥ 6 cấp cơ chế với giả thuyết cạnh tranh |
- P5.1 RQ registry (mở rộng từ seed RQ-01..RQ-12).
- P5.2 Idea generation (template mục Phase 6 prompt: problem, gap, core idea, motivation, intuition, mechanism, contribution, related work, novelty risk, feasibility, failure conditions, reviewer objections).
- P5.3 Novelty matrix (liên kết P3) + ranking (value × feasibility × info gain); báo cáo loại bỏ ý tưởng.
- P5.4 Hypotheses đầy đủ 20 trường (ID, RQ, statement, theory, mechanism, assumptions, alternatives, null, prediction, setup, baselines/controls, dataset, metrics, accept/reject criteria, confounders, resources, implications ×2, next hypotheses).
- P5.5 Priority matrix + dependency graph → kế hoạch kiểm chứng có thứ tự.

## P6 — Mechanism Probing & Theory (3 track song song)
| Trường | Nội dung |
|---|---|
| Mục tiêu | Trả lời cơ chế: PQC học gì, khi nào không dequantize được, topology ↔ tương tác |
| Phương pháp | experimental funnel tầng 1–2 (sanity, mechanism probing) trên synthetic + ILPD; phân tích Fourier; functional ANOVA; hình thức hoá |
| Tài nguyên | simulator ≤ 10–12 qubit (statevector); ~30–80 CPU-giờ |
| Output | `methods/` probes, `theory/` notes (definitions, propositions, proofs/counterexamples, status), Mechanism probing reports, findings |
| Completion | mỗi hypothesis ưu tiên cao có ≥ 1 thí nghiệm phân biệt đã chạy; mỗi proposition có trạng thái {proved, numerically supported, conjecture, refuted} + novelty verdict |
- **T-MECH**: M1 dequantization ladder 1-qubit (PQC vs Fourier deg-14 vs spline link vs identity) trên ILPD + synthetic; M2 phổ học được & spectral bias (học target có nội dung tần số kiểm soát; tốc độ học theo tần số); M3 m-qubit PQC (m = 2–6) với KAN latent d=m vs surrogate cổ điển: Fourier đa biến cùng tập tần số (exact cho m nhỏ), random Fourier features, MLP cùng tham số; M4 vai trò entanglement (có/không, cố định/học, topology).
- **T-INT**: I1 representability — với encoding + đồ thị entanglement cho trước, đo ANOVA terms khác 0 của output mạch (tham số ngẫu nhiên, Monte-Carlo functional ANOVA); I2 learnability — topology khớp/không khớp đồ thị tương tác thật → sample efficiency, interaction recovery; I3 hai chiều: KAN main effects + PQC residual interaction vs KAN-only (2 tầng) vs EBM/GA2M; I4 real-data check trên dataset giàu interaction (P4.2).
- **T-THEORY**: Th1 (Prop-1) KQML-Liver 1-qubit ≡ KAN + trig-polynomial link (đã có bằng chứng số E001; viết chứng minh); Th2 (Conj-2) bậc tương tác biểu diễn được bị chặn bởi cấu trúc encoding/light-cone của mạch; Th3 so sánh số tham số/bậc tự do với surrogate cổ điển; Th4 điều kiện chi phí dequantize tăng nhanh (tập tần số lớn) và liệu nó có liên quan tới bài toán tabular ít mẫu. Mọi proposition: novelty check (P3.4) + dự đoán kiểm chứng ở T-INT/T-MECH.

## P7 — Iterative Scientific Discovery (vòng lặp trung tâm)
Mỗi iteration `P7.i`: Observation → Hypothesis → Theory → Method → Experiment → Evidence → Analysis → Findings → New hypotheses (chi tiết `RESEARCH_WORKFLOW.md` §3).
- P7.i.1 Chọn thí nghiệm theo information gain (≤ 3 thí nghiệm chính/iteration).
- P7.i.2 Chạy (funnel tầng 2–4), log đầy đủ.
- P7.i.3 Phân tích: cơ chế thành công/thất bại; Skeptic tìm giải thích thay thế; thiết kế thí nghiệm phân biệt.
- P7.i.4 Cập nhật registries (findings, negative results, hypotheses, novelty, contribution assessment).
- P7.i.5 Quyết định per track (Continue/Refine/Expand/Combine/Simplify/Pivot/Pause/Reject); phân bổ lại ngân sách.
- P7.i.6 Mỗi 3 iteration: divergent exploration + portfolio/strategy review.
*Output mỗi iteration*: Experiment Report, Findings, Negative Results, Mechanism Analysis, Updated Hypotheses, Improved Methods, Updated Priorities, Next Experiment Plan, Updated RESEARCH_STATE.
*Dừng khi*: đạt tiêu chí G2 (bất kỳ kịch bản) **hoặc** hết ngân sách Stage II (`RESEARCH_RESOURCE_PLAN.md`) → G2 với bằng chứng hiện có.

## G2 — Mechanism / Scenario Gate
Xác định α/β/γ theo tiêu chí định lượng (`RESEARCH_DECISION_GATES.md` §G2). Báo cáo so sánh + đề xuất cho người dùng nếu đổi mục tiêu.
- **2026-12-10: đạt — kịch bản β** (D-034, `reports/G2_GATE_REVIEW.md`). P8 chỉ giữ M-β1, M-β2 (+ M-x); M-α1/M-α2 bỏ.

## P8 — Method Design & Screening (α, β)
| Trường | Nội dung |
|---|---|
| Mục tiêu | 5–10 candidate methods có cơ chế khác biệt thật, suy ra từ findings P6–P7 |
| Phương pháp | mathematical specification, complexity analysis, expected failure modes; screening đa độ trung thực (small data, few seeds → successive halving) trên exploratory + development datasets |
| Output | Mathematical Specifications, Candidate Method Portfolio, Architecture Designs, Algorithm Descriptions, Theoretical Analysis, Implementation Roadmap; Executable Prototypes, Raw Results, Screening Reports, Updated Ranking, resource decision |
| Completion | ≤ 3 phương pháp qua screening với bằng chứng; ablation sơ bộ |
- Ứng viên dự kiến (sẽ cập nhật theo findings): **M-α1** KAN main-effects + PQC residual có topology từ đồ thị tương tác ước lượng (interaction-structured entanglement); **M-α2** quantum-generated KAN edge functions (PQC làm activation học được) với spectrum control; **M-β1** Fourier/interaction-structured KAN cổ điển (quantum-inspired surrogate); **M-β2** KAN với ANOVA-constrained interaction layer + sparse interaction selection; **M-x** ý tưởng ngoài trục từ P5 divergent.

## P9 — Mechanistic Understanding (của phương pháp được chọn)
Targeted interventions: knock-out module, đổi topology, freeze PQC, thay surrogate; phân tích learned functions, interaction attribution, phổ, gradient/trainability, effective complexity; đối chiếu dự đoán lý thuyết. *Output*: Mechanism report, mechanism-specific experiments, theoretical–empirical analysis, verified scientific claims.

## P10 — Final Method Consolidation & Protocol Lock
Loại module không cần; ưu tiên đơn giản. *Output*: Final method, clean implementation (`src/`, tests), mathematical spec, contribution spec, **confirmatory protocol frozen** (datasets, metrics, baselines, seeds, budget, analysis plan, hash).

## G3 — Method Lock Gate
Spec + code + config hash + protocol frozen + ablation plan + kế hoạch báo cáo kết quả âm.

## P11 — Confirmatory Benchmark
Chạy đúng protocol đã khoá trên confirmatory datasets + development: strong baselines, ablations, sensitivity, robustness (noise, missingness, shift giữa dataset/subgroup), sample efficiency, interpretability eval (faithfulness/stability/interaction recovery), calibration/uncertainty, efficiency (params, qubits, depth, gates, circuit evals, wall-clock), statistical testing, failure case analysis. Nếu kết quả không ủng hộ → báo cáo trung thực; muốn phát triển tiếp phải lập vùng confirmatory mới.
*Output*: Final Benchmark Results, Comprehensive Experimental Report, Statistical Reports, Ablation, Robustness, Reproducibility Package.

## P12 — Claims Verification & Adversarial Review
- P12.1 Claim–Evidence Matrix (mỗi claim: nội dung, phạm vi, evidence lý thuyết/thực nghiệm, dataset, baseline, thống kê, alternative explanations, limitations, bằng chứng trái chiều, confidence; phân loại confirmed-within-scope / partially / preliminary / inconclusive / rejected / untested).
- P12.2 Reviewer simulation: ML, Quantum Computing, KAN, XAI, Math Theory, Statistics, Biomedical AI, Reproducibility, Methodology hunter → Reviewer Reports, Critical Weakness Register (severity), Rebuttal Plan, Additional Experiment Plan.
- P12.3 Nếu weakness nghiêm trọng → quay P7/P11 (không che bằng văn phong).

## P13 — Paper, Journal Selection & Submission Readiness
- P13.1 Research story: Important Problem → Gap → Insight → Mechanism → Method → Evidence → Contribution → Implications.
- P13.2 Manuscript đầy đủ (Title … Supplementary, Mathematical Appendix), figures publication-quality, mỗi thí nghiệm gắn claim.
- P13.3 Journal selection: scope, expectations, related papers, novelty/method depth, reproducibility policy, quartile theo nguồn/năm/ngành; danh sách mục tiêu + phương án.
- P13.4 Quan hệ với paper ACIVS 2026 (under review): xác định overlap, extended-work policy, disclosure (Q-05).
- P13.5 Submission package: code, data availability, code availability, cover letter, checklist (TRIPOD+AI nếu claim lâm sàng).
*Output*: Journal Selection Report, Final Manuscript, Submission Package, Readiness Checklist, Final Research Handoff. Mục tiêu: *sẵn sàng gửi* Q1 phù hợp, không cam kết accept.

## G4 — Submission Readiness Gate (checklist trong `RESEARCH_QUALITY_CRITERIA.md` §7)

---

## 4. Quy trình xuyên suốt
- **Knowledge management** sau mỗi Step quan trọng: cập nhật RESEARCH_STATE, registries, DECISION_LOG (`RESEARCH_KNOWLEDGE_MANAGEMENT.md`).
- **Cumulative handoff** theo yêu cầu (`RESEARCH_HANDOFF_PROTOCOL.md`); repository là bộ nhớ chính.
- **Self-critique** Researcher/Skeptic/Reviewer cho mọi finding quan trọng (`RESEARCH_WORKFLOW.md` §5).
- **Resource tracking** CPU-giờ per experiment (`RESEARCH_RESOURCE_PLAN.md`); job-level qua `experiments/job_registry.jsonl` → `reports/compute_utilization.md` (`orch.py report`).
- **Thực thi tự chủ (V3.2 §2.1)**: Agent tự chạy Phase/Step tiếp theo khi điều kiện vào thoả; chỉ hỏi người dùng khi thiếu quyền/token/dữ liệu/tài nguyên hoặc đổi mục tiêu cốt lõi. Job ID, trạng thái, checkpoint lưu trong repo để resume.

## 5. Trạng thái & việc tiếp theo

### 5.0 Cập nhật 2026-12-10 (trạng thái chính thức: `RESEARCH_STATE.md`; bảng v0.2 bên dưới giữ để truy vết)
| Phase | Trạng thái | Ghi chú |
|---|---|---|
| P1 | ◐ | audit sơ bộ + PF-01..PF-09 (đủ cho kết luận; chưa đóng hình thức) |
| P2 (P2.1–P2.5) | ✅ | E010–E013; `reports/BASELINE_VERIFICATION_REPORT.md` |
| P3 | ✅ phần lõi | 12 deep reads + novelty lý thuyết (L-035/L-036/L-097/L-098) |
| P4 | ✅ | 20 dataset audit, phân vùng cuối D-029 (A2), prereg v1.0 + A1–A4, synthetic suite |
| T-THEORY | ✅ phần chính | review + người đọc thứ hai (D-031, D-033) |
| G1 | ✅ | D-027 |
| P5 vòng 1 | ✅ | D-030 |
| P6–P7 | ✅ | E040–E047 |
| G2 | ✅ β | D-034 |
| P8 vòng 1 | ✅ không ứng viên qua | E050, F-015, D-035 |
| P8 vòng 2 / γ | ⏸ chờ quyết định | `handoff/README_CHUYEN_GIAO.md` §8 |
| P9–P13, G3–G4 | ⏸ | confirmatory khoá tới G3 |

### 5.1′ Bảng v0.2 (2026-12-09, lịch sử)
| Phase | Trạng thái | Ghi chú |
|---|---|---|
| P0 | ✅ | + V3.2 adoption (D-014) |
| P1 | ◐ sơ bộ | `reports/PRELIMINARY_AUDIT.md` |
| P2.1 | ✅ | E010 exact reproduction |
| P2.2–P2.4 | ◐ đang chạy | E011 (C00 xong), E012 qua orchestrator (local 2 slot + Kaggle), E013 strong baselines |
| P2.5 | ☐ | Baseline Verification Report sau khi E011–E013 xong |
| P3 | ◐ agent | xác minh literature + novelty Prop-1/Conj-2 |
| P4.1–4.2 | ◐ agent | dataset audit + E020 interaction screening (exploratory) |
| P4.5 | ◐ agent | synthetic suite + E021 oracle check |
| P4.3/P4.4/P4.6 | ✅ | phân vùng D-026; `docs/PREREGISTRATION.md` v1.0 (D-027) |
| G1 | ✅ | `reports/G1_GATE_REVIEW.md`; T2 kích hoạt → Continue Stage II |
| Hạ tầng V3.2 | ✅ | orchestrator smoke local (E900) + Kaggle; E901 tương đương backend |

Tiếp theo (theo `PARALLEL_EXPERIMENT_PLAN.md` Wave 2–3): (1) P2.5 report; (2) tích hợp P3/P4 agent; (3) P4.3 partition + P4.6 pre-registration ⇒ G1; (4) thăm dò T-MECH M1 (dequantization C01 đã chạy trong E011) & T-INT I1 trên synthetic.

### 5.1 (Lịch sử v0.1) Công việc đầu tiên sau khi được duyệt
1. P2.1 exact reproduction (script hoá notebook, pinned env) — ước lượng 1 session.
2. Song song: P3.1–P3.2 xác minh literature seed + tìm kiếm có hệ thống; P3.4 novelty check cho Prop-1/Conj-2 (sớm vì ảnh hưởng chiến lược).
3. P2.3(b) dequantization 1-qubit (H-S01) — thí nghiệm rẻ, thông tin cao.
4. P2.2 sensitivity grid sau khi Q-01 được trả lời (hoặc chạy cả hai nhánh).
