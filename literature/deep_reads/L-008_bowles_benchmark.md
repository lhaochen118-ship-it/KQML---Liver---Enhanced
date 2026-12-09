# L-008 — Bowles, Ahmed, Schuld, "Better than classical? The subtle art of benchmarking quantum machine learning models" (arXiv:2403.07059v2)

| | |
|---|---|
| Mức đọc | **full (thân bài)** — toàn văn PDF arXiv v2 (41 trang): thân bài p.1–22 đọc đầy đủ; phụ lục (mô tả mô hình/dataset/hyperparameter) đọc lướt |
| Quy ước | [Fact p.X §Y] / [Interp]; trang = trang PDF |

## 1. Câu hỏi
[Fact p.1–3 §1] Các mô hình QML "kinh điển" trong tài liệu có thực sự tốt hơn mô hình cổ điển out-of-the-box trên benchmark nhỏ không, và "quantumness" (entanglement) có quan trọng không?

## 2. Formulation / thiết kế
- [Fact p.3–4] Thí nghiệm tư duy về "positivity bias" của tài liệu QML (chỉ công bố kết quả dương).
- [Fact p.5–12] 12 mô hình lượng tử từ 11 bài (QNN, kernel, convolutional, re-uploading, DressedQuantumCircuit, QBM, SeparableKernel/…), 6 thủ tục tạo dữ liệu, 10 benchmark, tổng 160 dataset, ≤ 18 qubit; grid search 5-fold; metric accuracy.

## 3. Giả định
- [Interp] Dataset nhỏ, phần lớn tổng hợp (linearly separable, hidden manifold, bars & stripes, MNIST-PCA, …); không có dữ liệu y sinh tabular thật; accuracy là metric duy nhất.

## 4. Định lý
- [Fact] Không có định lý; công trình benchmark.

## 5. Kết quả chính
- [Fact p.14 Fig.10] Mô hình cổ điển out-of-the-box vượt có hệ thống các mô hình lượng tử.
- [Fact p.15] Không thấy overfitting có hệ thống hay hiệu ứng scaling khác biệt.
- [Fact p.15; p.17 Fig.12–13] "Quantum circuits without entanglement do well": SeparableKernel xếp hạng 2 sau SVC. **Sắc thái**: bỏ entanglement làm **giảm** hiệu năng của DataReuploading và QBM nhưng **không** của DressedQuantumCircuit.
- [Fact p.18 Fig.14] DressedQuantumCircuit (hybrid) ≈ MLP; lớp lượng tử đóng vai trò tương tự một lớp cổ điển.
- [Fact p.19 Fig.15] Ablation data-reuploading: **trainable rescaling** và **trainable embedding** là thiết yếu; hàm mất mát thì không.
- [Fact p.21] Bài toán linearly separable là ngoại lệ (lượng tử tốt hơn tương đối).
- [Fact p.21–22 Kết luận] Khuyến nghị: loại bỏ "quantumness" một cách không xâm lấn để kiểm tra nó có đóng góp không; benchmark cẩn thận, có hyperparameter search công bằng.

## 6. Điểm mạnh
- [Interp] Chuẩn mực benchmark (grid search cho mọi mô hình, mã mở); ablation "bỏ entanglement" là control kinh điển.

## 7. Điểm yếu / threats to validity
- [Interp] Dataset chủ yếu tổng hợp, không thiết kế để có tương tác bậc cao; ≤ 18 qubit; chỉ accuracy. Kết luận "không entanglement vẫn tốt" phụ thuộc mô hình (DataReuploading bị ảnh hưởng).

## 8. Open problems (tác giả nêu)
- [Fact p.21–22] Cần benchmark lớn hơn, dataset có cấu trúc liên quan đến lượng tử, và hiểu inductive bias của mô hình lượng tử.

## 9. Ý tưởng chuyển giao
- [Interp] Ablation không xâm lấn (thay entangler bằng identity, giữ nguyên số tham số); grid search công bằng; báo cáo xếp hạng trên nhiều dataset.

## 10. Implication for KQML-Liver-Enhanced
- **RQ\*** [Interp]: hybrid KAN→PQC rất giống DressedQuantumCircuit — loại mô hình mà L-008 thấy lớp lượng tử chỉ như một lớp cổ điển. Vì vậy RQ\* phải đo "contribution" bằng thay thế không xâm lấn (PQC → FourierLink / spline / linear) chứ không bằng hiệu năng tuyệt đối.
- **H-S05** [Interp]: DataReuploading là mô hình mà entanglement có ý nghĩa ⇒ ablation separable vs entangled cho biến thể đa qubit re-uploading là có cơ sở, nhưng phải kèm bar cổ điển đầy đủ.
- **Conj-2** [Interp]: không liên quan trực tiếp.
- **Baseline bắt buộc**: grid/inner-CV search cho mọi mô hình; separable PQC; thay PQC bằng lớp cổ điển cùng chỗ (B2, B6); báo cáo cả kết quả âm.
