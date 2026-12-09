# RESEARCH STATE — nguồn chính thức về trạng thái mới nhất

| | |
|---|---|
| Cập nhật | 2026-12-09 |
| Master Prompt | V3.2 (`handoff/MASTER_PROMPT_V3.2.pdf`) |
| Research Master Plan | v0.1 **ĐÃ DUYỆT** (D-009); v0.2 (= v0.1 + §6 Orchestration) **ĐỀ XUẤT, chờ duyệt** (D-016) |
| Chiến lược | S — đã duyệt |
| Phase status | P0 ✅ · P1 ◐ · **P2 ✅ (P2.5 report xong)** · **P3 ◐ (P3.1, P3.4 Prop-1, P3.6 Q-07 xong)** · P4 ◐ (P4.1 ✅, P4.5 synthetic ✅, P4.2 E021 chưa chạy) · P5–P13 ⏸ |
| Trạng thái chạy | **Dừng theo yêu cầu người dùng** sau khi chạy nốt các job đã khởi tạo (E011–E014). Không có job nào đang chạy |
| Branch | `claude/jolly-franklin-3h0uyo` → merge vào `main` |

## Đã hoàn thành (phiên này)
- Tích hợp V3.2; Experiment Orchestrator (`tools/experiment_orchestrator/`, local + Kaggle executor, test offline pass); Kaggle executor **tắt**.
- P2: E011/E012 (C00–C10), E013 (9 baselines × 2 nhánh), E014 (link-degree ladder) → `reports/BASELINE_VERIFICATION_REPORT.md`.
- P3: 25/27 seed verified, 2 corrected; Q-07 giải quyết (F-007..F-009); Prop-1 = partially known → Observation/Corollary.
- P4.1 (E020: 8 dataset UCI + audit), P4.5 (`src/kqml/synthetic.py` + tests), loader `src/kqml/datasets_ext.py`, E021 script/jobset (chưa chạy).

## Phát hiện quan trọng nhất
1. Protocol gốc: KQML kém LR −0.141 AUROC (p_Holm 0.010); checkpoint theo val +0.085 (F-010).
2. Quantum không đóng góp: Fourier14 ≈ PQC, bỏ PQC ≈/tốt hơn, 2–3 qubit ≈ 1 qubit (F-011).
3. Overfit epoch cuối do link tuần hoàn, không theo bậc r (F-012).
4. 18 dòng bị loại = Table 8 Donaire et al. 2026 (test-set misclassification, không phải khuyến nghị); code Donaire có overlap train/test 100/146 (F-007, F-008).

## Đang chờ người dùng
| ID | Nội dung |
|---|---|
| D-016 | Duyệt Master Plan v0.2 (orchestration) |
| D-019 | Đảo nhánh chính sang `keep18` cho claim mới |
| B-K1 | Credential 1 tài khoản Kaggle của chính người dùng (D-017/D-017a: không dùng token của người khác) |
| Q-07c | Có báo lỗi overlap cho tác giả Donaire không |

## Next actions (khi người dùng cho chạy tiếp)
1. E021: `python -m tools.experiment_orchestrator run experiments/registry/jobsets/P4_E021_interaction_screening.yaml --executor local` → `reports/p4/e021_analysis.py` (H-S06).
2. P4.3–P4.4 pre-registration + dataset partition; P5 hypotheses đủ 20 trường; Conj-2 novelty.
Không làm lại: E000, E001, E010–E014, E020.
