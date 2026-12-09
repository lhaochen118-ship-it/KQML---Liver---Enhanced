# RESEARCH STATE — nguồn chính thức về trạng thái mới nhất

| | |
|---|---|
| Cập nhật | 2026-12-09 (phiên V3.2) |
| Master Prompt | **V3.2** (D-014; V3.1 ở `handoff/history/`) |
| Research Master Plan | **v0.2** (v0.1 duyệt D-009; v0.2 = overlay V3.2 thực thi tự chủ + song song) |
| Chiến lược | **S′ = S + parallel portfolio execution** (`docs/strategies/STRATEGY_S_PRIME_PARALLEL.md`) |
| Phase hiện tại | **Stage I: P2 ∥ P3 ∥ P4 — đang chạy song song** |
| Phase status | P0 ✅ · P1 ◐ · P2 ✅ (E010–E013; `reports/BASELINE_VERIFICATION_REPORT.md`; keep18 cho C03–C10 chờ D-019) · P3 ✅ phần lõi (P3.1–P3.4, Q-07; 12 deep reads) · T-THEORY ◐ (chứng minh F-009 + Conj-2 nhiều lớp đã viết; review độc lập + novelty L-035/2604.04292 đang chạy, D-022) · P4 ◐ (P4.5 ✅: synthetic suite 13 họ, 80 test, F4 oracle recall 1.00 — E021; P4.1–4.2 agent đang chạy) · P5–P13 ⏸ |
| Branch | `claude/happy-thompson-819fjn` |
| Repo gốc | `nhatlong113/KQML-Liver` @ `c49b57f15581905b861d783fbd653cd25b57d366` |
| Compute | local 4 lõi + Kaggle CPU (1 tài khoản bật, D-017); trạng thái job: `orch.py status`; `reports/compute_utilization.md` |

## Đã hoàn thành
- P0, audit sơ bộ (E000, E001), 5 chiến lược + S, Master Plan v0.1 (D-009), quyết định D-010..D-013.
- P2.1: `src/kqml/`, **E010 tái lập chính xác** (F-005), PF-09 (F-006).
- **V3.2 adoption** (D-014): prompt diff; so sánh lại chiến lược với tiêu chí song song → S′; Master Plan v0.2; `docs/KAGGLE_EXECUTION_PLAN.md`, `docs/PARALLEL_EXPERIMENT_PLAN.md`.
- **Orchestrator** (`scripts/orchestration/`, D-015): smoke local (E900) + Kaggle ✅; **E901**: Kaggle py3.13 ≡ local py3.11 (AUROC trùng 1e-6) (D-016).
- P3.1 xác minh 28 seed (30 đúng, 3 sửa, 0 không tồn tại) + 68 công trình mới (L-029..L-096); P3.4 novelty (F-008); **Q-07 trả lời** (F-007).

## Phát hiện quan trọng nhất
1. PQC thực thi là 1 qubit, tương đương trig-poly bậc 14 (F-001) — kết quả toán học đã biết (F-008).
2. 18 dòng bị loại giàu ca âm khó (F-002); **nguồn của tiêu chí là loại dòng dựa trên lỗi phân loại trên test set** của một paper khác, KQML áp dụng trước split (F-007).
3. LR vượt KQML-Liver trên cùng split (F-003); trần ILPD ≈ AUROC 0.75–0.76 (F-004).
4. Class weighting ENS gần như không hoạt động (F-006).
5. Link 1 qubit = cos φ·E + sin φ·O (E chẵn, O lẻ), ~14 bậc tự do (F-009, E031).
6. Conj-2: 0 vi phạm chiều cần; algebraic light-cone giải thích 2270/2280 mạch (E030). RQ\* tách RQ\*-1q / RQ\*-mq (D-020).
7. CV 5×5: PQC thay/bỏ được không mất AUROC; KQML kém LR −0.06…−0.17 AUROC (F-010).
8. Novelty: RQ\* đã biết một phần; khoảng trống còn lại hẹp hơn (tương tác trong hybrid KAN vs surrogate cổ điển khớp cấu trúc; topology từ đồ thị tương tác của target) (F-008).

## Đang chờ / blockers
| ID | Câu hỏi cho người dùng | Ảnh hưởng |
|---|---|---|
| Q-08 | D-019: đổi cấu hình dữ liệu chính sang **keep-all (570 dòng, chỉ loại trùng)**, drop18 thành nhánh tái lập/sensitivity? (vì F-007) | báo cáo chính, P4.4 protocol; trong lúc chờ chạy cả hai nhánh |
| Q-09 | Xác nhận 15 tài khoản Kaggle còn lại thuộc những người khác nhau đã đồng ý đóng góp compute (điều khoản Kaggle) trước khi bật; khuyến nghị tạo lại token | tốc độ Stage III–IV (D-017) |
| Q-02 | Merge branch vào `main`? | Prompt §1 |

## Hypotheses đang mở
H-S01..H-S08 — chưa kiểm chứng (`hypotheses/HYPOTHESIS_REGISTRY.md`); H-S05 prior nghiêng âm (F-008).

## Phương pháp tốt nhất hiện tại
Chưa có phương pháp mới. Baseline tham chiếu: logistic regression (class-balanced) CV AUROC 0.750 (dedup-only); SVM-RBF 0.775 (drop18, partial).

Đã trả lời: Q-01 (→ D-010, đang xem lại ở D-019), Q-03..Q-06, Q-07 (→ F-007).

## Next actions (chi tiết `docs/PARALLEL_EXPERIMENT_PLAN.md` §3, Master Plan §5)
1. ✅ P2.5: Baseline Verification Report; H-S01, H-S02 được hỗ trợ (F-010).
2. Sau sweep: thêm keep18 cho C03–C10 (D-019) qua manifest.
3. Tích hợp agent P4 (dataset audit, E020), P4.5 (synthetic, E021), P3.3 (deep reads) → P4.3 partition, P4.4 protocol, P4.6 pre-registration → G1.
4. Thăm dò Stage II (exploratory): T-MECH M1, T-INT I1 trên synthetic.
Không làm lại: E000, E001, E010, E901, E030, E031.
