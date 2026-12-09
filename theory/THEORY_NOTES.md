# Theory Notes

Trạng thái: proved / numerically supported / conjecture / refuted. Novelty verdict cập nhật ở P3.4.

## Prop-1 (numerically supported; novelty P3.4 = **PARTIALLY KNOWN** → trình bày như *Observation/Corollary*, 2026-12-09)
**Novelty verdict (P3.4, `literature/P3_VERIFICATION_2026-12-09.md` §C.5):** nội dung toán học là hệ quả trực tiếp của L-004 (Fourier view), L-033/L-034 (1 qubit, r re-uploads ⇔ trig-poly bậc r bị chặn), L-006 footnote [19] + L-031/L-032 (encoding hàm preprocessing g(x) vẫn cho khai triển chuỗi). Chưa thấy công trình nào (a) viết tường minh đẳng thức *jointly-trained* NN/KAN ∘ head re-upload 1 qubit = NN/KAN ∘ trig-poly bậc r như công cụ audit, (b) dùng nó để dequantize một classifier y khoa đã công bố. ⇒ Đóng góp là **audit + dequantization chính xác của mô hình KQML-Liver thực thi**, không phải định lý mới. Trích: L-004, L-033, L-034, L-006, L-031. Lưu ý kỹ thuật: chiều "mô hình ⊆ trig-poly bậc r" luôn đúng (đủ cho dequantization); chiều ngược lại cần single-qubit gate đủ tổng quát — với gate set thực (13 RY + 2 RX) chưa chứng minh → không viết "exactly equal to the class of all bounded trig-polys".
Cho KAN f: ℝ^15 → ℝ, mạch 1 qubit gồm r cổng mã hoá `RX(z)` xen kẽ các unitary trainable độc lập với z, và quan sát Z. Khi đó
  g(z) = ⟨0|U(z)† Z U(z)|0⟩ = c_0 + Σ_{k=1}^{r} (a_k cos kz + b_k sin kz),
nên mô hình KQML-Liver (bản đã chạy, r = 14) là ŷ = σ(w·g(f(x)) + b): **KAN với link function lượng giác bậc ≤ 14**.
- Lập luận: `RX(z) = exp(-i z X/2)`; X có trị riêng ±1 → mỗi cổng góp phase e^{±iz/2}; r cổng ở cả bra và ket → tần số nguyên trong [−r, r].
- Bằng chứng số: E001 — hệ số phổ ở |k| > 14 ≤ 1.3e-16 qua 5 bộ tham số ngẫu nhiên.
- Hệ quả: dequantization chính xác với ≤ 2r+1 = 29 hệ số; PQC không thể biểu diễn tương tác giữa các feature *ngoài* những gì KAN đã tạo ra trong scalar f(x).
- Câu hỏi mở: tập hệ số (a_k, b_k) đạt được bởi 13 RY + 2 RX trainable có phải toàn bộ trig poly bậc 14 có biên ≤ 1? (ảnh hưởng H-S01 alternative (a)).

## Conj-2 (conjecture)
Cho PQC m qubit, feature x_i chỉ được mã hoá trên qubit i, các lớp entangling theo đồ thị G, quan sát cục bộ Z_j. Thành phần functional ANOVA của ⟨Z_j⟩ theo tập S ⊆ {1..m} chỉ có thể khác 0 nếu S nằm trong **backward light-cone** của qubit j theo G và độ sâu mạch. Hệ quả: bậc tương tác cực đại và tập tương tác khả dĩ được quyết định bởi (G, depth, sơ đồ encoding).
- Cần: phát biểu chính xác (ANOVA theo phân phối nào của x; với encoding Fourier, ANOVA ≈ tập tần số đa chỉ số có support S), chứng minh, counterexample check, **novelty check** (lập luận light-cone là kinh điển trong mạch lượng tử; điểm mới cần nằm ở ánh xạ sang interaction structure của tabular learning và hệ quả thiết kế).

## Th3, Th4 (kế hoạch)
Th3: so sánh bậc tự do của PQC (số tham số) với kích thước tập tần số → khi nào hệ số bị ràng buộc mạnh (regularization ngầm). Th4: tăng trưởng tập tần số theo m, số lần re-upload và hệ quả cho chi phí surrogate trong regime n nhỏ.
