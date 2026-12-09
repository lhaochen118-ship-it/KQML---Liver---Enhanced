# Research Gap Map (sau đối chiếu literature P3 — 2026-12-09)

Bản này cập nhật `research_gaps/RESEARCH_GAPS.md` (bản sơ bộ, giữ nguyên) bằng kết quả P3.1–P3.6. Mã L-xxx: `literature/LITERATURE_REGISTRY.md`. Chi tiết verdict: `literature/NOVELTY_CHECK.md`. Mọi đánh giá "còn mở" là **as-far-as-searched** (arXiv/OpenAlex/Crossref, 1 lượt web search; chưa snowballing đầy đủ).

| ID | Gap | Trạng thái sau P3 | Bằng chứng literature | Phần còn mở (đề xuất) | RQ |
|---|---|---|---|---|---|
| GAP-01 | Hybrid KAN–PQC không phân tích PQC đóng góp lớp hàm gì so với surrogate cổ điển | **Thu hẹp** — đã có phân tích cho họ QKAN | L-053 (DARUAN vs FourierKAN; "quantum-inspired"), L-058 (implicit regularization; kernel ridge bắt kịp), L-059 (tái tạo bằng TN), L-039 (NFS) | Đóng góp **cấu trúc tương tác (ANOVA)** của PQC *bên trong* hybrid KAN vs surrogate khớp cùng tập tương tác; clinical tabular small-n | RQ-01, RQ-04 |
| GAP-02 | Thiếu nguyên lý chọn topology entanglement theo cấu trúc tương tác | **Còn mở ở dạng target-interaction** | L-050/L-051 (theo tương quan/MI giữa input; không thắng nhất quán), L-037 (đặt cổng cho đồ thị phần cứng cho trước), L-038 (mã hoá đa qubit theo joint frequency) | Đồ thị **tương tác của target** (ước lượng trong train fold) → entangler graph/light-cone, đối chứng GA2M/Fourier-surrogate cùng tập tương tác + topology ngẫu nhiên cùng số cạnh | RQ-02, RQ-03 |
| GAP-03 | Claim "quantum captures higher-order interactions" ít kiểm chứng bằng ground truth | **Một phần đã có** | L-038 (synthetic/energy với ANOVA + interaction order ≥ 3; twin cổ điển) | Ground-truth interaction suite cho **hybrid KAN–PQC**, quét n nhỏ, đo khôi phục ANOVA terms | RQ-03, RQ-12 |
| GAP-04 | Đánh giá QML trên ILPD thiếu protocol thống nhất | **Xác nhận** | L-086 (leakage-free: LR 0.754), L-087 (SMOTE placement), L-028f (loại 18 ca khó khỏi test), L-088/L-089 (số cao, protocol không rõ) | Bảng ILPD đầy đủ (đọc toàn văn) + chuẩn protocol (nested CV, keep-all chính) | RQ-06, RQ-12 |
| GAP-05 | Diễn giải KAN trên input đã biến đổi thiếu faithfulness | Chưa tìm kiếm có hệ thống ở P3 | — (L-082 KAAM additive clinical, L-083 ANOVA chính xác cho KA units — liên quan gián tiếp) | Tìm kiếm riêng ở vòng P3 sau | RQ-05 |
| GAP-06 | Identifiability interaction trong KAN nhiều tầng | Chưa tìm kiếm có hệ thống | L-084 (purification/fANOVA), L-083 (KA unit có ANOVA đóng) | Liên kết fANOVA ↔ KAN nhiều tầng | RQ-08 |
| GAP-07 (mới) | Light-cone/support bound cho **ANOVA terms** của PQC nhiều lớp re-uploading, kèm chiều đủ (genericity) và light-cone "đại số" | **Partially known** | L-037 (trường hợp 1 lớp, dạng tần số), L-004/L-031 (phổ đa biến), L-047/L-046/L-048 (lập luận causal-cone) | Phát biểu + chứng minh ANOVA-level; chiều "cần" bị coi là hiển nhiên → đóng góp nằm ở chiều "đủ" + hệ quả thiết kế | RQ-02 |
| GAP-08 (mới, phương pháp) | Loại dòng dựa trên lỗi phân loại ở test set lan truyền giữa các paper ILPD | **Quan sát** | L-028f (tiêu chí "misclassified across all 10 executions"), L-073 (loại trước split) | Báo cáo keep-all là phân tích chính; drop-18 là sensitivity | RQ-06 |

## Thay đổi đề xuất cho kế hoạch (cần người dùng/agent chính quyết định)
1. RQ\* nên được viết lại hẹp hơn, định vị đối với L-038 và L-058/L-059 (xem NOVELTY_CHECK §3).
2. Conj-2 nên chuyển trọng tâm sang chiều "đủ"/genericity và light-cone đại số; chiều "cần" trình bày như lemma.
3. D-010 (loại 18 dòng) nên được xem lại: nguồn (L-028f) dùng tiêu chí dựa trên test-set misclassification (xem `literature/Q07_18ROWS.md`).
