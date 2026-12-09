# L-051 — Kurt, "Benchmarking quantum feature encoding strategies for binary classification with QSVM" (Front. Quantum Sci. Technol. 5:1991584, 2026)

| | |
|---|---|
| Mức đọc | **full** — toàn văn HTML Frontiers |
| Quy ước | [Fact §/Table] / [Interp]; bản HTML không có số trang → trích theo mục và số bảng |

## 1. Câu hỏi
[Fact Abstract/§1] Các feature map lượng tử (kể cả map đặt cổng điều khiển theo **phụ thuộc giữa các feature**) có cải thiện QSVM so với angle encoding và SVM cổ điển không?

## 2. Formulation / kiến trúc
- [Fact §2] QSVM fidelity kernel. Map dependency-weighted: RY trên từng feature + CRY cho **mọi cặp** feature với trọng số từ thước đo phụ thuộc (Pearson/Spearman = P/S, …); các topology khác nhau; ZZ-full, Z, Angle-RY làm đối chứng.
- [Fact §2] 5 dataset Kaggle, gồm heart disease (11 feature) và EEG; 500 mẫu mỗi dataset; một split 375/125; C cố định; **không** tìm hyperparameter.

## 3. Giả định
- [Interp] Phụ thuộc giữa **input** (tương quan feature–feature), không phải tương tác trong **target**; một split duy nhất ⇒ phương sai lớn.

## 4. Định lý
- [Fact] Không có.

## 5. Kết quả
- [Fact Table 3] EEG: CRY-P/S accuracy 0.864 vs Angle-RY / SVM 0.824 — **không có ý nghĩa sau Holm**; map Z có AUC tốt nhất 0.953.
- [Fact Table 18] Heart AUC: SVM-RBF 0.903, CRY-P 0.900, ZZ-full 0.898, Angle-RY 0.885.
- [Fact Conclusion] Không map nào vượt trội nhất quán; thêm cổng 2 qubit không cải thiện test performance. Đề xuất điểm QFES; khuyến nghị nested CV cho nghiên cứu sau.

## 6. Điểm mạnh
- [Interp] Kiểm định có Holm, báo cáo kết quả âm, có dataset y sinh tabular (heart).

## 7. Điểm yếu / threats to validity
- [Fact §2] Một split, C cố định, không tuning; [Interp] so sánh với SVM không tune là bar yếu, nhưng ngay cả vậy lượng tử không thắng.

## 8. Open problems (tác giả nêu)
- [Fact Conclusion] Nested CV, nhiều dataset hơn, phần cứng thật.

## 9. Ý tưởng chuyển giao
- [Interp] Đặt entangler theo **đồ thị phụ thuộc input** là đối chứng tự nhiên cho H-S05 (đặt theo **đồ thị tương tác target**): hai đồ thị khác nhau về khái niệm và phải so trực tiếp.

## 10. Implication for KQML-Liver-Enhanced
- **H-S05** [Interp]: L-051 (và L-050) là tiền lệ gần nhất cho "topology từ đồ thị dữ liệu": kết quả âm trên heart disease (tabular y sinh, 11 feature) — tiên nghiệm cho ILPD là không lạc quan. Tính mới H-S05 chỉ còn ở chỗ đồ thị = **interaction của target** (ANOVA/H-statistic ước lượng trong train fold), không phải tương quan input. Phải thêm arm "topology theo tương quan input" (kiểu L-050/L-051) để tách hai giả thuyết.
- **RQ\*** [Interp]: thêm bằng chứng âm cho tabular y sinh nhỏ.
- **Baseline bắt buộc**: SVM-RBF tune, Angle-RY separable, topology theo tương quan input, nested CV.
