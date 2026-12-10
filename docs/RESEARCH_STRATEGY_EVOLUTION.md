# Research Strategy Evolution (mục 19.6)

Nhật ký tiến hoá chiến lược. Mỗi mục: phiên bản, ngày, thay đổi, bằng chứng, quyết định liên quan (DECISION_LOG), trạng thái duyệt.

| Version | Ngày | Thay đổi | Bằng chứng / lý do | Decision | Trạng thái |
|---|---|---|---|---|---|
| v0.1 | 2026-12-09 | Thiết kế 5 chiến lược A–E; so sánh 24 tiêu chí + sensitivity; tổng hợp Strategy S | Audit sơ bộ PF-01..PF-08; `strategy_scores_results.json` | D-006, D-007, D-009 | Đã duyệt (D-009) |
| v0.2 | 2026-12-09 | Master Prompt V3.2: thêm 5 tiêu chí song song (V1–V5), so sánh lại; **S′ = S + parallel portfolio execution** (thăm dò Stage II sớm trên dữ liệu exploratory, multi-fidelity, ≤ 3 agent song song) | Orchestrator smoke local + Kaggle; E901 tương đương backend; `strategy_scores_v32_results.json` | D-014, D-016, D-018 | Áp dụng (V3.2 §19.6: Agent tự quyết trong phạm vi) |
| review G1 | 2026-12-09 | Không đổi S′; trigger T2 (tương tác yếu trên dữ liệu thật) ⇒ T-INT chủ yếu synthetic, gan là case study; T1 (literature) thu hẹp RQ\* (D-020) | `reports/G1_GATE_REVIEW.md`, E020, F-008 | D-020, D-027 | ghi bổ sung 2026-12-10 |
| review G2 | 2026-12-10 | Kịch bản β (α thất bại toàn diện; γ chưa thoả đúng chữ); P8 giới hạn ở phương pháp quantum-inspired cổ điển | `reports/G2_GATE_REVIEW.md`, F-011..F-014 | D-034 | ghi bổ sung 2026-12-10 |
| sau P8 vòng 1 | 2026-12-10 | Không ứng viên qua ⇒ khuyến nghị γ (hoặc một vòng 2 khai báo trước) — chờ phiên sau | E050, F-015 | D-035 | mở |

## Quy tắc đánh giá định kỳ
- Bắt buộc xem lại chiến lược tại: G1, G2, G3; mỗi 3 iteration của P7; khi xảy ra trigger T1–T4 (`RESEARCH_STRATEGY_SELECTION.md` §4).
- Câu hỏi review: chất lượng contribution đang hình thành? findings mới thay đổi giả định nào? chiến lược khác có tốt hơn với bằng chứng hiện tại? hiệu quả tài nguyên? rủi ro chưa xử lý?
- (V3.2) Agent tự quyết điều chỉnh trong phạm vi mục tiêu + nguồn lực đã giao; chỉ xin quyết định khi cần thêm quyền/tài nguyên hoặc đổi mục tiêu cốt lõi. Mọi thay đổi vẫn ghi `DECISION_LOG.md`, cập nhật `RESEARCH_MASTER_PLAN.md`, `RESEARCH_STATE.md`.

## Phương án đã cân nhắc nhưng không chọn (lưu để tránh lặp lại)
- A, B, C, D, E đơn lẻ — lý do ở `RESEARCH_STRATEGY_SELECTION.md` §3.
- "Accuracy-maximization trên ILPD" — bị loại từ đầu: trần hiệu năng ILPD thấp (LR CV AUC ≈ 0.75–0.76), test nhỏ (CI rộng), không đáp ứng mục 3 của prompt.
