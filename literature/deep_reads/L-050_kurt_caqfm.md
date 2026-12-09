# L-050 — Kurt, "A Correlation Aware Quantum Feature Map for Variational Quantum Classification" (arXiv:2606.21570v1)

| | |
|---|---|
| Mức đọc | **full** — toàn văn PDF arXiv v1 |
| Quy ước | [Fact p.X] / [Interp]; trang = trang PDF |

## 1. Câu hỏi
[Fact p.1 abstract] Một feature map đặt controlled gate giữa các feature có phụ thuộc mạnh (CAQFM) có cải thiện VQC so với Z/ZZ/Pauli feature map không?

## 2. Formulation / kiến trúc
- [Fact p.2, p.4–6] Tính phụ thuộc giữa feature (Pearson/Spearman/Kendall/MI/distance correlation); giữ cặp có |c_ij| ≥ τ (p.6) để tạo adjacency matrix và đặt controlled rotation (Algorithm p.8); VQC tối ưu COBYLA với binary cross-entropy (p.7).
- [Fact p.8–10] Dataset được cân bằng trước khi train (p.8); một split cố định test ratio 0.25 (p.9); τ "selected separately for each problem": 0.95 Breast Cancer, 0.20 Credit Default, 0.10 Student Placement (p.9) — **thủ tục chọn τ không nêu**; ansatz 1 lớp, ngưỡng phân loại cố định 0.4 (p.10). Feature selection (thủ tục không nêu chi tiết, p.8) giữ 4 feature (Breast Cancer, Student Placement) hoặc 3 feature (Credit Default) (Table 2 p.9).

## 3. Giả định
- [Interp] Đồ thị = phụ thuộc **input**, không phải tương tác của target.

## 4. Định lý
- [Fact] Không có.

## 5. Kết quả
- [Fact p.10 Table 4] Breast Cancer: các biến thể CAQFM accuracy ≈ 0.93–0.95 (Spearman/Kendall 0.95, Pearson 0.94, MI 0.93, Distance 0.91; văn bản: Kendall ≈ 95.1%) vs Z Feature Map 0.87, ZZ 0.85, Pauli ≈ 0.86 [giá trị Pauli lấy từ ghi chép đọc, dòng bảng bị cắt khi trích text — kiểm lại]. Số cổng controlled của CAQFM chỉ 1–3 so với 6 của ZZ.
- [Fact] **Không có baseline cổ điển**; không kiểm định thống kê nhiều seed [Interp: theo những gì báo cáo].

## 6. Điểm mạnh
- [Interp] Ý tưởng đặt entangler theo đồ thị dữ liệu, rõ ràng và rẻ.

## 7. Điểm yếu / threats to validity
- [Interp] τ có thể được chọn sau khi xem kết quả (không nêu thủ tục) ⇒ nguy cơ chọn trên test; một split; không baseline cổ điển; chỉ 3–4 feature.

## 8. Open problems (tác giả nêu)
- [Fact, phần kết] Mở rộng sang nhiều feature/dataset, phần cứng. [Chi tiết không trích nguyên văn]

## 9. Ý tưởng chuyển giao
- [Interp] Arm "topology từ tương quan input" cho H-S05 (đối chứng với đồ thị tương tác target).

## 10. Implication for KQML-Liver-Enhanced
- **H-S05** [Interp]: tiền lệ trực tiếp cho "entangler theo đồ thị dữ liệu" ⇒ phần "topology từ đồ thị" của H-S05 **không mới** ở mức ý tưởng chung; phần còn mới: đồ thị từ **interaction của target** + kiểm định bằng bar cổ điển đầy đủ + lý thuyết support (Conj-2). L-050 cũng cho thấy rủi ro phương pháp phải tránh: ngưỡng chọn đồ thị phải chọn trong train fold (inner CV), pre-registered.
- **Baseline bắt buộc**: arm tương quan input; baseline cổ điển; ngưỡng đồ thị chọn trong inner CV.
