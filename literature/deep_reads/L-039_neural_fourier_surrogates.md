# L-039 — Knitter, Mei, Kim, Chen, Yamada, Roetteler (IonQ), "Neural Fourier Surrogates for Data Reuploading Quantum Neural Networks" (arXiv:2610.00841v1, 30-09-2026)

| | |
|---|---|
| Mức đọc | **full** — toàn văn PDF arXiv v1 (10 trang) |
| Quy ước | [Fact p.X §Y] / [Interp]; trang = trang PDF |

## 1. Câu hỏi
[Fact p.1–2 §1] Có thể dựng một mô hình cổ điển **học phổ Fourier** (chọn tần số + pha + biên độ) đạt hiệu năng của QNN re-uploading trên dữ liệu tabular, và qua đó đánh giá "phổ" có phải nguồn lợi thế không?

## 2. Formulation / kiến trúc
- [Fact p.4–5 §3.3] NFS: transformer sampler tự hồi quy trên tần số ω ∈ [−L, L]^d; mạng pha; mạng scaling; regularization prior Gaussian trên phổ.
- [Fact p.5] QNN đối chứng: Y-rotation + CNOT ladder, đo Z, có lớp encoder tuyến tính phía trước. [Interp] Observable cố định ⇒ QNN chỉ phủ một tập con nghiêm ngặt của các hệ số NFS có thể biểu diễn.

## 3. Giả định
- [Fact p.3] d = 10 sau giảm chiều; 5 seed; 15 dataset tabular.

## 4. Định lý
- [Fact] Không có định lý mới; lập luận dựa trên biểu diễn Fourier chuẩn (Schuld 2021 = L-004).

## 5. Thực nghiệm
- [Fact p.3 Table 1] 15 dataset, cột NFS / MLP / RFF / SVM / RF / XGBoost / LightGBM. Ví dụ Breast Cancer 0.954 / 0.953 / 0.947 / 0.963 / 0.956 / 0.958 / 0.970; Glass NFS 0.567 vs LightGBM 0.749. [Interp] NFS không thắng boosting nói chung.
- [Fact p.5–6 Fig.2] Learning curves (L=4): NFS ≈ QNN ≈ RFF, NFS nhìn chung tốt hơn.
- [Fact p.6 Fig.3] Quét width (500 mẫu): QNN nhìn chung tốt hơn; tác giả: "primary performance bottleneck lies in the dimension reduction".
- [Fact p.7 Fig.5] Tương quan Pearson giữa các phổ học được giữa các seed có phân bố hai đỉnh (≈1 hoặc ≈0).
- [Fact] Không so sánh khớp số tham số, không kiểm định thống kê.

## 6. Điểm mạnh
- [Interp] Là surrogate cổ điển "phổ tự do" mạnh nhất cho QNN Fourier — đúng loại control mà RQ\* cần (cổ điển, cùng họ hàm, tần số học được).
- [Interp] Phát hiện "nút cổ chai là giảm chiều" khớp với L-030 §4 và L-008 (phần cổ điển quyết định).

## 7. Điểm yếu / threats to validity
- [Fact] Không kiểm định thống kê, không khớp tham số; [Interp] giảm chiều về d=10 trước khi so sánh làm tất cả mô hình chịu cùng bottleneck; QNN quá đơn giản (CNOT ladder, observable cố định).

## 8. Open problems (tác giả nêu)
- [Fact p.8–9 §5] Mở rộng NFS cho phổ lớn hơn, hiểu sự đa nghiệm của phổ học được; đưa NFS thành công cụ benchmark cho QML. [Chi tiết từng câu: xem bài; không trích nguyên văn]

## 9. Ý tưởng chuyển giao
- [Interp] Surrogate Fourier học được, ràng buộc tần số vào tập admissible ANOVA (chỉ các vector tần số có support thuộc light-cone) — một "NFS có cấu trúc" là twin cổ điển chính xác nhất cho mạch đa qubit H-S05.

## 10. Implication for KQML-Liver-Enhanced
- **RQ\*** [Interp]: thu hẹp thêm — một surrogate cổ điển với phổ học được đã ngang/hơn QNN trên 15 dataset tabular; RQ\* chỉ còn ý nghĩa nếu so với surrogate **khớp support** và ghi rõ đó là câu hỏi inductive bias.
- **H-S01** [Interp]: FourierLink của dự án là NFS 1 chiều với tần số cố định 0..14; có thể thêm biến thể tần số học được.
- **H-S05/Conj-2** [Interp]: surrogate Fourier giới hạn trên support ANOVA cho phép (B5) là baseline bắt buộc.
- **Baseline bắt buộc**: RFF; Fourier surrogate restricted-support; cùng bước giảm chiều/KAN pre-layer cho mọi mô hình.
