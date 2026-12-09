# Research Strategy Evolution (mục 19.6)

Nhật ký tiến hoá chiến lược. Mỗi mục: phiên bản, ngày, thay đổi, bằng chứng, quyết định liên quan (DECISION_LOG), trạng thái duyệt.

| Version | Ngày | Thay đổi | Bằng chứng / lý do | Decision | Trạng thái |
|---|---|---|---|---|---|
| v0.1 | 2026-12-09 | Thiết kế 5 chiến lược A–E; so sánh 24 tiêu chí + sensitivity; tổng hợp Strategy S | Audit sơ bộ PF-01..PF-08; `strategy_scores_results.json` | D-006, D-007 | **Chờ duyệt** |

## Quy tắc đánh giá định kỳ
- Bắt buộc xem lại chiến lược tại: G1, G2, G3; mỗi 3 iteration của P7; khi xảy ra trigger T1–T4 (`RESEARCH_STRATEGY_SELECTION.md` §4).
- Câu hỏi review: chất lượng contribution đang hình thành? findings mới thay đổi giả định nào? chiến lược khác có tốt hơn với bằng chứng hiện tại? hiệu quả tài nguyên? rủi ro chưa xử lý?
- Thay đổi lớn về mục tiêu/ngân sách → đề xuất cho người dùng duyệt trước khi áp dụng; ghi `DECISION_LOG.md`, cập nhật `RESEARCH_MASTER_PLAN.md`, `RESEARCH_STATE.md`.

## Phương án đã cân nhắc nhưng không chọn (lưu để tránh lặp lại)
- A, B, C, D, E đơn lẻ — lý do ở `RESEARCH_STRATEGY_SELECTION.md` §3.
- "Accuracy-maximization trên ILPD" — bị loại từ đầu: trần hiệu năng ILPD thấp (LR CV AUC ≈ 0.75–0.76), test nhỏ (CI rộng), không đáp ứng mục 3 của prompt.
