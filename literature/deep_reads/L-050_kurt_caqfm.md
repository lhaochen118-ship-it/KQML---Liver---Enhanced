# L-050 — Kurt, "A Correlation Aware Quantum Feature Map for Variational Quantum Classification" (arXiv:2606.21570v1)

| | |
|---|---|
| Mức đọc | **full** — toàn văn PDF arXiv v1 |
| Quy ước | [Fact p.X] / [Interp]; trang = trang PDF |

## 1. Câu hỏi
[Fact p.1 abstract] Một feature map đặt controlled gate giữa các feature có phụ thuộc mạnh (CAQFM) có cải thiện VQC so với Z/ZZ/Pauli feature map không?

## 2. Formulation / kiến trúc
- [Fact p.2–5] Tính phụ thuộc giữa feature (Pearson/Spearman/Kendall/MI/dCor); thêm controlled rotation cho cặp có phụ thuộc vượt ngưỡng τ; VQC 1 lớp ansatz, COBYLA.
- [Fact p.6–8] τ đặt theo dataset (0.95/0.20/0.10) — **thủ tục chọn τ không nêu rõ**; chỉ 3–4 feature được chọn; dataset được cân bằng trước khi train; một split 75/25.

## 3. Giả định
- [Interp] Đồ thị = phụ thuộc **input**, không phải tương tác của target.

## 4. Định lý
- [Fact] Không có.

## 5. Kết quả
- [Fact p.10 Table 4] Breast cancer: CAQFM accuracy 0.93–0.95 vs Z 0.87, ZZ 0.85, Pauli 0.86.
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
