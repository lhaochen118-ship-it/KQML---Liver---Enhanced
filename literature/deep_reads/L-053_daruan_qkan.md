# L-053 — Jiang, Huang, Chen, Goan, "Quantum Variational Activation Functions Empower Kolmogorov-Arnold Networks" (DARUAN/QKAN; arXiv:2509.14026v2)

| | |
|---|---|
| Mức đọc | **full (thân bài + App. C)** — toàn văn PDF arXiv v2 (67 trang): thân bài p.1–25 và App. C (p.60–61) đọc kỹ; các phụ lục chứng minh khác đọc lướt |
| Quy ước | [Fact p.X §Y] / [Interp]; trang = trang PDF |

## 1. Câu hỏi
[Fact p.1 abstract] Dùng một qubit data re-uploading (DARUAN) làm activation học được trên mỗi cạnh KAN có cho KAN hiệu quả tham số và biểu diễn tốt hơn activation cổ điển (B-spline, Fourier) không?

## 2. Formulation / kiến trúc
- [Fact p.7–9 §2] DARUAN: activation φ(x) = ⟨ψ(x)|O|ψ(x)⟩ với r lần re-upload x qua 1 qubit, có trọng số trainable w_ℓ trên input mỗi lần re-upload; QKAN = KAN với DARUAN trên mỗi cạnh.
- [Fact p.1; p.5–6] Tự nhận "quantum-inspired" và **mô phỏng cổ điển hiệu quả**.

## 3. Giả định
- [Fact] Mỗi DARUAN là 1 qubit (không entanglement giữa các cạnh).

## 4. Định lý (chính xác ở mức nội dung)
- [Fact p.10–12 Theorem 2.2] (a) Với trọng số đơn vị: output ∈ span{e^{inx}, |n| ≤ r}; (b) với trọng số w_ℓ: phổ Ω_B(ω) = {Σ_ℓ m_ℓ w_ℓ, m_ℓ ∈ {−1,0,1}}, tối đa 3^r − 1 tần số khác 0; (c) cận xấp xỉ kiểu Jackson; (d) trọng số hình học đạt "capacity" 2^r − 1 tần số phân biệt, nhưng các hệ số vẫn **ghép cặp** (coupled).
- [Fact p.13 Prop 2.3; Remark 2.3 p.13–14] Coefficient accessibility: với tham số generic, mọi hệ số accessible đều khác 0 (single qubit).

## 5. Thực nghiệm
- [Fact p.15–24] Regression (hàm Feynman, Table 1 p.16), classification ảnh, LLM: QKAN cạnh tranh với ít tham số hơn [chi tiết số liệu thân bài: không trích ở đây]. Thảo luận p.23 nêu "shared rotation parameters, which can act as an implicit regularizer".
- [Fact p.60 App. C.1 Table 7, mean ± std 5 seeds] QKAN (reps=3) thắng FourierKAN (grid g = 1, 5, 15) trên cả 10 phương trình; tăng grid FourierKAN không giúp. Tác giả giải thích: coefficient coupling có cấu trúc đóng vai trò **implicit regularizer**.
- [Fact p.61 App. C.2 Table 8] Kết quả tương tự với GeometricFourierKAN.
- [Fact App. C.3 p.60; tóm tắt p.24] DARUAN đóng góp ~63–69%; bỏ DARUAN làm RMSE xấu đi 2–10×.

## 6. Điểm mạnh
- [Interp] Là kiến trúc KAN + 1-qubit re-uploading gần KQML nhất; Thm 2.2(a) trùng Prop-1 của dự án; App. C là so sánh trực tiếp "Fourier activation cổ điển vs lượng tử 1 qubit".

## 7. Điểm yếu / threats to validity
- [Interp] FourierKAN **không được regularize/tune** (không L2, không spectral decay): kết luận "coupling = implicit regularizer" chưa được tách khỏi "FourierKAN overfit do không regularize". Đây là đúng lỗ hổng control H-S01 phải lấp.
- [Interp] Table 7–8 báo cáo mean ± std trên 5 seed nhưng không có kiểm định thống kê ghép cặp/hiệu chỉnh đa so sánh [theo những gì đọc được].

## 8. Open problems (tác giả nêu)
- [Fact §kết luận] Mở rộng lên phần cứng, đa qubit/entanglement giữa các activation. [Không trích nguyên văn]

## 9. Ý tưởng chuyển giao
- [Interp] So sánh "1-qubit activation vs Fourier activation cổ điển" trên các hàm Feynman (ground truth biết trước) — có thể dùng làm benchmark tổng hợp cho H-S01.

## 10. Implication for KQML-Liver-Enhanced
- **Prop-1 / H-S01** [Interp]: Thm 2.2(a) = Prop-1 (đã biết). Giả thuyết "PQC = implicit regularizer so với Fourier tự do" **đã được L-053 nêu** (và L-058 nêu độc lập) — H-S01 là replication có control tốt hơn, không phải phát hiện mới. Control bắt buộc: FourierLink với L2/spectral decay tune trong inner CV, cùng số tham số hiệu dụng; nếu FourierLink tune ngang PQC thì giải thích "coupling" bị bác.
- **RQ\*** [Interp]: L-053 không có entanglement ⇒ phần đa qubit/tương tác của RQ\* không bị L-053 chiếm.
- **Baseline bắt buộc**: FourierLink tune (B1), spline head, FourierKAN với regularization.
