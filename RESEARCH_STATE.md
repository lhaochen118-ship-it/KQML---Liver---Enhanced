# RESEARCH STATE — nguồn chính thức về trạng thái mới nhất

| | |
|---|---|
| Cập nhật | 2026-12-09 |
| Master Prompt | V3.1 |
| Research Master Plan | v0.1 — **ĐÃ DUYỆT** (D-009) |
| Chiến lược | S — đã duyệt |
| Phase hiện tại | **P2 (baseline reproduction & re-baselining) ∥ P3 (literature & novelty) — đang chạy** |
| Phase status | P0 ✅ · P1 ◐ (audit sơ bộ) · P2 ◐ (P2.1 ✅; P2.2–P2.4 đang chạy) · P3 ◐ · P4–P13 ⏸ |
| Branch | `claude/stoic-thompson-a47ovf` (không có quyền push `main` — D-001) |
| Repo gốc | `nhatlong113/KQML-Liver` @ `c49b57f15581905b861d783fbd653cd25b57d366` |

## Đã hoàn thành
- Import công trình gốc (`original/`), khôi phục ILPD + notebook + LICENSE từ git history, checksum.
- Môi trường pinned Python 3.11 (torch 2.9.1+cpu, pykan 0.2.8, pennylane 0.42.3, sklearn 1.7.1) cài và import OK.
- Audit sơ bộ + 2 thí nghiệm kiểm tra (E000, E001) → PF-01..PF-08, F-001..F-004.
- 5 chiến lược (A–E) + so sánh 24 tiêu chí + sensitivity + adversarial review + tổng hợp S.
- Research Master Plan + 13 tài liệu quy trình + registries seed.
- Người dùng duyệt S + plan (D-009); quyết định loại 18 dòng (D-010), simulator only (D-011), venue mở (D-012), cho phép thử nhiều cấu hình (D-013).
- P2.1: package `src/kqml/` (data, features, models, train, metrics, cv_runner); **E010 tái lập chính xác** bản gốc (F-005); phát hiện PF-09 (F-006); chế độ tăng tốc đã kiểm chứng (KAN fast + `PQCSim`).

## Phát hiện quan trọng nhất (chi tiết: `reports/PRELIMINARY_AUDIT.md`)
1. PQC thực thi là **1 qubit, không entanglement**; tương đương trig-poly bậc 14 của scalar KAN output (F-001).
2. **18 dòng bị loại thủ công**, 15/18 là ca âm, phần lớn là ca khó; không báo cáo trong paper (F-002).
3. Trên cùng test split: **LR AUC 0.815 > KQML-Liver 0.700**; specificity gốc 0.33; recall 100% là artifact ngưỡng (F-003).
4. Trần ILPD ≈ AUROC 0.75–0.76 dưới CV (F-004).
5. Bản gốc tái lập chính xác (F-005); class weighting ENS gần như không hoạt động do lỗi `reduction` (PF-09/F-006).

## Đang chờ / blockers
| ID | Câu hỏi cho người dùng | Ảnh hưởng |
|---|---|---|
| Q-07 | Trích dẫn + tiêu chí của paper Q1 khuyến nghị loại 18 dòng (D-010) | báo cáo, P13 |
| Q-02 | Có muốn merge branch này vào `main` (tôi không có quyền push `main`)? | Prompt §1 |

## Hypotheses đang mở
H-S01..H-S08 — tất cả *chưa kiểm chứng* (`hypotheses/HYPOTHESIS_REGISTRY.md`).

## Phương pháp tốt nhất hiện tại
Chưa có phương pháp mới. Baseline tham chiếu mạnh nhất đã đo: logistic regression (class-balanced) — CV AUROC 0.750 (ILPD dedup-only).

Đã trả lời: Q-01 (→ D-010), Q-03 (→ D-011), Q-04 (→ D-012), Q-05 (→ D-013), Q-06 (→ D-009).

## Next actions — chi tiết `docs/RESEARCH_MASTER_PLAN.md` §5
1. (Đã dừng theo yêu cầu người dùng; kết quả partial ở `reports/p2/tables.md`: drop18 — C00 AUROC 0.623 [last] / 0.708 [best_val] vs LR 0.764, SVM 0.775.) Chạy tiếp E011/E012 (C01–C10) và E013 keep18 → tổng hợp, CI, test thống kê → `reports/BASELINE_VERIFICATION_REPORT.md` (Table 1 đã hiệu chỉnh).
2. P3: agent literature bị dừng giữa chừng (chỉ có `literature/search_raw`, `literature/scripts`, CHƯA review; ứng viên Q-07: Donaire et al. 2026, EAAI 164:113240 [UNVERIFIED]); cần xác minh seed L-001..L-028, novelty Prop-1/Conj-2/RQ\*, tìm paper Q1 về 18 dòng (Q-07).
3. Cập nhật H-S01 (dequantization), H-S02, PF-09 theo kết quả; rồi P4 (datasets, pre-registration, synthetic suite) → G1.
Không làm lại: E000, E001, E010 (trừ khi đổi env/dữ liệu).
