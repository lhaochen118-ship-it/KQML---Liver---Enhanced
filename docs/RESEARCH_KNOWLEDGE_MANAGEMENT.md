# Research Knowledge Management

Repository là **bộ nhớ nghiên cứu dài hạn**; lịch sử chat không bao giờ là nơi lưu duy nhất.

## 1. Cấu trúc (thư mục chỉ được tạo khi có nội dung thật)
| Thư mục | Nội dung | Trạng thái |
|---|---|---|
| `original/` | mã nguồn, paper, notebook, license gốc — **chỉ đọc** | ✅ |
| `data/raw/` | dữ liệu gốc + checksum (không sửa) | ✅ |
| `docs/` | master plan & tài liệu quy trình; `docs/strategies/` | ✅ |
| `reports/` | báo cáo phase (audit, init, baseline verification, …) | ✅ |
| `literature/` | LITERATURE_REGISTRY, deep-reading notes, prior-art matrix | ✅ seed |
| `research_questions/` | RQ registry | ✅ seed |
| `research_gaps/` | gap map | ✅ seed |
| `ideas/` | idea bank, novelty matrix, ranking | ✅ seed |
| `hypotheses/` | hypothesis registry (+ dependency graph) | ✅ seed |
| `theory/` | definitions, propositions, proofs, status | ✅ seed |
| `datasets/` | dataset registry, audit | ✅ |
| `benchmarks/` | benchmark spec, synthetic suite | P4 |
| `methods/` | method registry, specs | ✅ seed |
| `src/` | code thư viện | P2 |
| `configs/` | config thí nghiệm | P2 |
| `experiments/` | E{NNN}_slug/ + EXPERIMENT_REGISTRY | ✅ |
| `results/` | kết quả tổng hợp | P2 |
| `findings/` | FINDINGS_REGISTRY | ✅ |
| `negative_results/` | NEGATIVE_RESULTS | ✅ |
| `claims/` | CLAIM_EVIDENCE_MATRIX | ✅ (claim của paper gốc) |
| `reviewers/` | reviewer simulations | P1.4 |
| `paper/` | manuscript | P13 |
| `handoff/` | prompt gốc, handoff packages | ✅ |
| `env/` | requirements pinned | ✅ |

## 2. ID và liên kết
| Đối tượng | ID | Ví dụ | Liên kết bắt buộc |
|---|---|---|---|
| Preliminary audit finding | PF-NN | PF-03 | evidence (experiment/cell) |
| Literature | L-NNN | L-004 | DOI/arXiv, verified? |
| Research question | RQ-NN | RQ-03 | gaps, hypotheses |
| Gap | GAP-NN | GAP-02 | RQ, literature |
| Idea | I-NN | I-05 | RQ, novelty |
| Hypothesis | H-NNN (seed: H-Snn) | H-S01 | RQ, experiments, findings |
| Proposition | Prop-N / Conj-N | Conj-2 | hypotheses, experiments |
| Method | M-xx | M-β1 | hypotheses, experiments |
| Experiment | E{NNN} | E001 | hypotheses, config, commit |
| Finding | F-NNN | F-001 | experiments, hypotheses |
| Negative result | NR-NNN | NR-001 | experiments |
| Claim | C-NN (gốc: OC-NN) | OC-03 | evidence |
| Decision | D-NNN | D-006 | evidence, docs |
| Open question to user | Q-NN | Q-01 | decision |

## 3. Vòng đời & trạng thái
- Hypothesis: chưa kiểm chứng → đang kiểm chứng → được hỗ trợ / hỗ trợ một phần / chưa đủ bằng chứng / bị bác bỏ / được thay thế bởi H-xxx.
- Method: Idea only → Mathematical design → Implemented → Tested → Validated → Failed / Under development / Selected as final candidate.
- Finding: preliminary → confirmed (within scope) → revised/refuted (giữ bản gốc + lý do).
- Claim: confirmed-within-scope / partially supported / preliminary / inconclusive / rejected / untested.
Không xoá: hypothesis bị bác bỏ, phương pháp thất bại, hướng bị loại — chỉ đổi trạng thái + lý do.

## 4. Nhịp cập nhật (mục 21.8)
Sau mỗi Phase/Step/iteration quan trọng: `RESEARCH_STATE.md`, findings, hypotheses, experiments, methods, claim-evidence, `DECISION_LOG.md`, next actions, thay đổi chiến lược. Commit với message `[Pn.k] …`, push.
