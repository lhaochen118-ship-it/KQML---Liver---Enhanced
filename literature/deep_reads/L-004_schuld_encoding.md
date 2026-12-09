# L-004 — Schuld, Sweke, Meyer, "Effect of data encoding on the expressive power of variational quantum-machine-learning models" (Phys. Rev. A 103, 032430 (2021); arXiv:2008.08605v2)

| | |
|---|---|
| Mức đọc | **full** — toàn văn PDF arXiv v2 (16 trang, gồm App. A–C) |
| Quy ước | [Fact p.X §Y] / [Interp]; trang = trang PDF arXiv |

## 1. Câu hỏi
[Fact p.1–2 §I] Cách mã hoá dữ liệu (encoding Hamiltonian, số lần lặp) quyết định lớp hàm của mô hình lượng tử biến phân thế nào?

## 2. Formulation
- [Fact p.3–4 §II] f(x) = ⟨0|U(x,θ)† M U(x,θ)|0⟩, U = W^{(L+1)} S(x) W^{(L)} … S(x) W^{(1)}, S(x) = e^{−ixH}; f(x) = Σ_{ω∈Ω} c_ω e^{iωx}, Ω = {Λ_k − Λ_j} (hiệu các trị riêng của H) (p.4).
- [Fact p.4] Một lần encoding Pauli ⇒ chỉ một sin (tần số {−1,0,1}).
- [Fact p.5–6 §II] r lần lặp (song song trên r qubit hoặc tuần tự) ⇒ phổ {−r..r}, bậc r.

## 3. Giả định
- [Fact] Encoding Pauli/Hamiltonian cố định; khối trainable tuỳ ý; observable cố định.

## 4. Định lý
- [Fact p.7 §II] Cần M ≥ 2K+1 bậc tự do để điều khiển các hệ số; phương sai hệ số giảm ở tần số cao (với khối ngẫu nhiên).
- [Fact §III p.7–9, Theorem phát biểu p.9; App. C] **Universality Theorem**: với đủ lần lặp, khối W **tuỳ ý toàn cục** và observable tuỳ ý, mô hình xấp xỉ mọi hàm vuông khả tích — đòi hỏi unitary toàn cục bất kỳ (không phải ansatz cụ thể).
- [Fact p.8 Fig.6; App. A p.13] Trường hợp đa biến: Ω = tích Descartes các phổ theo từng biến.

## 5. Thực nghiệm
- [Fact p.5–7 Fig.3–5] Minh hoạ số: encoding Pauli-X 1 lần chỉ fit được sin (Fig.3); fit chuỗi Fourier bậc 5 cần đủ số lần lặp (Fig.4); phân bố hệ số ở tham số ngẫu nhiên (Fig.5).

## 6. Điểm mạnh
- [Interp] Nền tảng của Prop-1; khung "phổ = encoding, hệ số = khối trainable" dùng xuyên suốt dự án.

## 7. Điểm yếu / threats to validity
- [Interp] Universality cần khối toàn cục tuỳ ý — không nói gì về ansatz cục bộ cụ thể (chỗ mà Conj-2 và L-037 lấp).

## 8. Open problems / khuyến nghị (tác giả nêu)
- [Fact p.9 §IV.A] Với tiền xử lý cổ điển φ(x): "comparisons to classical machine learning models should identify the pre-processing strategy and consider feeding the same pre-processed features to the classical model".
- [Fact p.10 §V] Guidelines gồm thiết kế encoding, và nhận xét về "inherent regularising properties" của mô hình; câu hỏi mở về khả năng điều khiển hệ số bởi ansatz thực tế.

## 9. Ý tưởng chuyển giao
- [Interp] Nguyên tắc §IV.A: mọi so sánh hybrid phải cho mô hình cổ điển **cùng đặc trưng đã tiền xử lý** (ở KQML: latent KAN 1 chiều) — đây là control rõ ràng nhất cho RQ\*.

## 10. Implication for KQML-Liver-Enhanced
- **Prop-1** [Interp]: Prop-1(a) là hệ quả trực tiếp (14 lần encoding R_X ⇒ bậc ≤ 14); đã biết (NOVELTY_CHECK giữ nguyên).
- **RQ\*** [Interp]: §IV.A yêu cầu đúng control "cùng latent features → head cổ điển" (B2). Lớp hàm của KAN→PQC-1-qubit = KAN→(đa thức lượng giác bậc 14 ràng buộc) ⇒ RQ\* với 1 qubit chỉ là câu hỏi regularization.
- **Conj-2** [Interp]: App. A (phổ đa biến = tích) cho support **tần số**; Conj-2 về support **ANOVA** là phát biểu khác: tần số nào có hệ số reachable phụ thuộc cấu trúc cục bộ của khối W, điều L-004 không xử lý.
- **Baseline bắt buộc**: same-preprocessing classical heads (B2); FourierLink.
