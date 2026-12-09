# Research Strategy Selection (mục 19.5)

**Trạng thái: S đã duyệt (D-009, V3.1). Cập nhật V3.2 (2026-12-09): áp dụng S′ = S + parallel portfolio execution (D-014, D-016) — Agent tự quyết trong phạm vi mục tiêu theo V3.2 §19.6.**

> Cập nhật V3.2: trục khoa học, cây α/β/γ và gate của S không đổi; thay đổi cách thực thi — xem `strategies/STRATEGY_S_PRIME_PARALLEL.md` và `RESEARCH_STRATEGY_COMPARISON.md` §V3.2 (Dirichlet A–E dưới 29 tiêu chí: D 59%, B 22%, C 17% ⇒ củng cố Stage I nhanh, đầy đủ).

## 1. Quyết định đề xuất
Chọn **Strategy S — Evidence-gated Discovery-to-Method** (`strategies/STRATEGY_S_STAGED_SYNTHESIS.md`): tổng hợp D → (B + E, phân bổ kiểu C) → A, với cây kết quả α/β/γ định trước.

## 2. Lý do (dựa trên bằng chứng, không chỉ tổng điểm)
1. **Trạng thái bằng chứng hiện tại** (PF-01..PF-04): kết quả gốc không vững (AUC 0.70 < LR 0.815 trên cùng split; 18 dòng khó bị loại; PQC 1 qubit). Mọi chiến lược không bắt đầu bằng làm sạch nền đều có rủi ro xây trên sai lệch → thành phần D là bắt buộc.
2. **Câu hỏi giá trị nhất đã lộ ra từ audit** (PF-02): hybrid KAN–PQC gốc = KAN + link Fourier 1-D. Câu hỏi "PQC đóng góp lớp hàm nào, khi nào không thể dequantize, và liên hệ thế nào với cấu trúc tương tác" có chiều sâu, kiểm chứng được, rẻ compute → thành phần B + E.
3. **Mục tiêu Q1 cần một phương pháp hoặc lý thuyết mới**, không chỉ re-evaluation → thành phần A ở Stage III, nhưng phương pháp phải suy ra từ cơ chế đã xác nhận.
4. **Sensitivity analysis**: B và D thay nhau dẫn đầu dưới các bộ trọng số (38.5% vs 35.6%), là hai chiến lược bổ sung nhau → tổng hợp hợp lý hơn chọn một.
5. **Khả năng chịu kết quả âm**: kịch bản β (dequantization + quantum-inspired method) và γ (benchmark/protocol + insight) bảo đảm có contribution trung thực ngay cả khi quantum không mang lại lợi ích.

## 3. Phương án bị loại / giữ lại một phần
| Chiến lược | Quyết định | Lý do |
|---|---|---|
| A | Loại làm chủ đạo; giữ cho Stage III | Anchoring, rủi ro cao trên nền chưa sạch |
| B | Lõi Stage II | Cơ chế, chống anchoring |
| C | Chỉ giữ cơ chế phân bổ trong Stage II | Tránh phân tán, khó handoff |
| D | Stage I bắt buộc, timebox | Nền bằng chứng, nhưng novelty thấp nếu đứng riêng |
| E | Track T-THEORY | Chiều sâu toán, cần neo vào dự đoán kiểm chứng |

## 4. Điều kiện thay đổi chiến lược (re-selection triggers)
- T1: Sau P3, nếu literature cho thấy câu hỏi lõi T-MECH/T-INT **đã được trả lời** đầy đủ cho hybrid KAN–PQC → mở lại so sánh chiến lược (ứng viên: chuyển trục sang tabular interaction discovery cổ điển, hoặc sang knowledge-guided KAN y sinh).
- T2: Tại G1, nếu không tìm được ≥ 2 dataset y sinh có tín hiệu interaction đáng kể → hạ trọng số T-INT, xem xét mở rộng sang tabular tổng quát (OpenML) làm bối cảnh chính, dữ liệu gan thành case study.
- T3: Tại G2, kịch bản được xác định theo tiêu chí định lượng; nếu γ → rút gọn Stage III, chuyển thẳng P11.
- T4: Người dùng thay đổi mục tiêu/ngân sách hoặc quyết định về PF-03.
- T5 (V3.2): số tài khoản Kaggle dùng hợp lệ < 2 kéo dài ⇒ thu hẹp Stage IV (ít dataset/seed), lập lịch local + 1 tài khoản.

## 5. Những quyết định cần người dùng (chưa thể tự quyết)
Xem `RESEARCH_STATE.md` §Open questions: Q-01 (18 dòng bị loại), Q-02 (merge vào `main`), Q-03 (phạm vi quantum hardware), Q-04 (ưu tiên venue biomedical vs ML/QML), Q-05 (mức độ liên hệ với paper ACIVS đang review).
