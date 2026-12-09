# Theory Notes

Trạng thái: proved / numerically supported / conjecture / refuted. Novelty verdict cập nhật ở P3.4.

## Prop-1 (numerically supported; chứng minh chuẩn dự kiến là hệ quả trực tiếp của L-004 `[UNVERIFIED]`)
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

### Conj-2 — cập nhật 2026-12-09 (E030, numerically supported, chưa chứng minh)
- Chiều cần: 0/2280 mạch vi phạm (m ≤ 5, L ≤ 3, 6 đồ thị, CNOT/CZ).
- Cone đúng là **algebraic light-cone** (tính giao hoán: CZ–CZ, CZ–Z): giải thích chính xác tập term khác 0 ở 2270/2280 mạch; graph/order cone thì không (48/228 cấu hình có zero cấu trúc).
- Ngoại lệ term-level: ring 4 qubit, CZ, L=2: main effect của qubit đối diện = 0 dù interaction của nó ≠ 0 ⇒ chiều "đủ" cần điều kiện bổ sung.
- Hướng phát biểu: "S có var > 0 ⇒ S ⊆ algebraic cone"; "với tham số generic, mọi tập feature trong algebraic cone xuất hiện trong ít nhất một term khác 0" (đúng trên lưới E030); term-level genericity: sai nói chung — cần đặc trưng hoá.
- Novelty: chiều cần đã biết (F-008, L-037); phần còn lại chờ P3.3 deep reads.

## Th3, Th4 (kế hoạch)
Th3: so sánh bậc tự do của PQC (số tham số) với kích thước tập tần số → khi nào hệ số bị ràng buộc mạnh (regularization ngầm). Th4: tăng trưởng tập tần số theo m, số lần re-upload và hệ quả cho chi phí surrogate trong regime n nhỏ.
