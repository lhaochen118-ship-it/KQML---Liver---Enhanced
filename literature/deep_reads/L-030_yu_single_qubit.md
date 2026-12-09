# L-030 — Yu, Yao, Li, Wang, "Power and limitations of single-qubit native quantum neural networks" (NeurIPS 35, 2022; arXiv:2205.07848v2)

| | |
|---|---|
| Mức đọc | **full** — toàn văn PDF arXiv v2 (bản đề "Preprint. Under review"; thân bài + phụ lục chứng minh đọc lướt) |
| Quy ước | [Fact p.X §Y] / [Interp]; trang = trang PDF arXiv v2 (có thể khác bản NeurIPS) |

## 1. Câu hỏi
[Fact p.1–2 §1] QNN native 1 qubit (data re-uploading) biểu diễn được những hàm nào; quan hệ chính xác giữa tham số và hệ số Fourier; giới hạn của nó khi đa biến.

## 2. Formulation / kiến trúc
- [Fact p.4–5 §3] U = W_L R_Z(x) W_{L−1} … R_Z(x) W_0 với khối trainable R_Y (hoặc R_Y R_Z); output ⟨0|U† Z U|0⟩.
- [Fact p.5 Lemma 1] Với encoding R_Z(x) và chỉ R_Y trainable: phần tử ma trận là **đa thức Laurent thực** P, Q theo e^{ix/2} với deg ≤ L, parity L mod 2, và |P|² + |Q|² = 1 (dạng QSP chuẩn; dấu bình phương bị mất khi trích text, khôi phục theo ngữ cảnh QSP) [Interp về phần khôi phục ký hiệu].
- [Fact p.5 Prop 2] Hệ quả: mô hình chỉ R_Y trainable xấp xỉ được (chỉ) **hàm chẵn** (hệ số thực).
- [Fact p.6 Lemma 3 / Theorem 4] Thêm R_Z trainable ⇒ universality đơn biến (xấp xỉ mọi đa thức Fourier thoả ràng buộc chuẩn).

## 3. Giả định
- [Fact] 1 qubit, encoding Pauli Z với trọng số 1, observable Z, trạng thái đầu |0⟩.

## 4. Định lý (chính xác)
- Lemma 1, Prop 2 (p.5), Lemma 3, Theorem 4 (p.6) như trên.
- [Fact p.7 §4] Đa biến: QNN 1 qubit native có phổ Ω = {−K..K}^d nhưng **bậc tự do chỉ tăng tuyến tính theo L**, không đủ cho (2K+1)^d hệ số; tác giả kết luận "**the multivariate UAP of a hybrid QNN mostly comes from the classical structure, and the QNN serves as an activation function σ(x)=e^{−ix}**".

## 5. Thực nghiệm
- [Fact p.8–9 §5] Fit hàm đơn biến (chẵn/tổng quát) khớp lý thuyết, sai số giảm theo số lớp (Fig.4–5, đến 45 lớp); fit hàm 2 biến bằng mô hình 1 qubit 40 lớp **thất bại**, training loss không giảm (Fig.6 p.9).
- [Fact Conclusion] Các mô hình 1 qubit là mô phỏng cổ điển được.

## 6. Điểm mạnh
- [Interp] Định lý chính xác, ngắn, trực tiếp áp dụng cho link 1 qubit của KQML.

## 7. Điểm yếu / threats to validity
- [Interp] Quy ước encoding R_Z/trainable R_Y; KQML dùng encoding R_X và trainable R_Y + 2 R_X cuối — **không** trùng đúng thiết lập (xem §10).

## 8. Open problems (tác giả nêu)
- [Fact Conclusion] Mở rộng sang nhiều qubit / cấu trúc hybrid. [Không trích nguyên văn]

## 9. Ý tưởng chuyển giao
- [Interp] Phép đếm bậc tự do vs số hệ số (tuyến tính theo L vs mũ theo d) là lập luận mạnh nhất rằng trong hybrid KAN→PQC 1 qubit, mọi tương tác giữa feature phải đến từ KAN (phần cổ điển).

## 10. Implication for KQML-Liver-Enhanced
- **Prop-1** [Interp]: Prop-1 (bậc ≤ 14) và câu hỏi mở về parity đã được Lemma 1/Prop 2 trả lời **về nguyên tắc**. **Đính chính NOVELTY_CHECK §1**: chuyển R_X/R_Y của KQML sang thiết lập R_Z/R_Y của L-030 bằng đổi cơ sở (Hadamard-like, X↔Z) cũng biến trạng thái đầu |0⟩ thành |+⟩ và observable Z thành X, nên Lemma 1 **không chuyển trực tiếp**. Kiểm tra số (scratch, 5 lần rút tham số ngẫu nhiên; mô phỏng độc lập theo thứ tự cổng của PQCSim) cho thấy link KQML có dạng g(z) = cos(φ1+φ2)·E(z) + sin(φ1+φ2)·O(z), E chẵn, O lẻ, bậc ≤ 14; với φ = 0 thì g **đúng là chẵn**; hệ số ở k > 14 ≈ 1e−16. Đây là **sơ bộ, chưa đăng ký thí nghiệm** — xem DEEP_READ_SYNTHESIS §0.
- **RQ\*** [Interp]: L-030 §4 đã phát biểu đúng kết luận mà RQ\* lo ngại cho trường hợp 1 qubit: trong hybrid, PQC 1 qubit chỉ là activation; contribution tương tác của nó bằng 0 theo nghĩa ANOVA (nó là hàm 1 chiều của một latent). Vì vậy RQ\* chỉ có nội dung khi PQC **đa qubit** nhận nhiều kênh.
- **H-S01** [Interp]: FourierLink (29 hệ số tự do) chứa link KQML (~14 tham số hiệu dụng, ràng buộc parity/chuẩn) ⇒ nếu PQC thắng, chỉ có thể do ràng buộc (regularization).
- **Baseline bắt buộc**: FourierLink tune (B1) + FourierLink chẵn-ràng buộc (cùng họ với PQC, ít tham số hơn) để tách "parity" khỏi "regularization".
