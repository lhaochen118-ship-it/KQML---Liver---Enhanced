# PROOF_F009 — Cấu trúc chẵn/lẻ của link 1 qubit KQML (F-009)

| | |
|---|---|
| Trạng thái | **Prop F9.1–F9.3: proved** (giải tích). **Prop F9.4 (chiều = 14 chính xác): computer-assisted** (Jacobian số học 60 chữ số, chưa interval-verified). **Cập nhật 2026-12-10: F9.4 proved, computer-assisted bằng số học hữu tỉ chính xác** (`theory/review/r_f009.py`, review §1.4); F9.1–F9.3 reviewed |
| Phạm vi | Mạch link đã chạy của KQML: `QAOAEmbedding(1 wire, 13 layers, local_field='Y')` + `BasicEntanglerLayers(2×1, RX)`, đo Z (PennyLane 0.42.3 trong `.venv`) |
| Script | `theory/scripts/f009_parity_check.py` (+ `.log`), `theory/scripts/f009_rank_mp.py` (+ `.log`); không dùng dữ liệu |
| Liên quan | F-001, F-009 (E031), Prop-1 trong `THEORY_NOTES.md`, L-004, L-030, L-053 |

## 0. Thứ tự cổng chính xác (đã kiểm trong package cài đặt)
`pennylane/templates/embeddings/qaoaembedding.py::compute_decomposition` với 1 wire, 1 feature: mỗi lớp l = 1..13 thêm `RX(z)` rồi `local_field(w_l)` = `RY(w_l)` (không có MultiRZ, không có H vì n_features = n_wires = 1); sau vòng lặp thêm một `RX(z)` cuối ("repeat the feature encoding once more at the end"). `BasicEntanglerLayers` với 1 wire: mỗi lớp chỉ `RX(φ_l)` (không CNOT khi `len(wires) == 1`). Danh sách cổng theo thời gian (29 cổng, kiểm bằng `compute_decomposition`, check (0)):

RX(z), RY(w₁), RX(z), RY(w₂), …, RX(z), RY(w₁₃), RX(z), RX(φ₁), RX(φ₂).

Ký hiệu toán tử (tích phải-sang-trái = thứ tự thời gian):
  V(z; w) = RX(z) RY(w₁₃) RX(z) ⋯ RY(w₁) RX(z)   (14 lần RX(z), 13 lần RY),
  U = RX(φ₂) RX(φ₁) V = RX(φ) V,  φ = φ₁ + φ₂,
  g(z) = ⟨0|U† Z U|0⟩,  RX(t) = e^{−itX/2}, RY(t) = e^{−itY/2}.

## 1. Phát biểu và chứng minh

**Prop F9.1 (phân rã, proved).** Với mọi (w, φ₁, φ₂): g(z) = cos φ · E(z) + sin φ · O(z), trong đó
E(z) := ⟨0|V† Z V|0⟩, O(z) := ⟨0|V† Y V|0⟩ chỉ phụ thuộc w (13 góc RY), không phụ thuộc φ₁, φ₂.

*Chứng minh.* RX(φ₂)RX(φ₁) = RX(φ) vì cùng generator X. Heisenberg: RX(φ)† Z RX(φ) = cos φ Z + sin φ Y (đạo hàm theo φ: (i/2)[X, ·], [X,Z] = −2iY, [X,Y] = 2iZ; nghiệm của hệ tuyến tính 2 chiều với giá trị đầu Z). Thay vào g = ⟨0|V† RX(φ)† Z RX(φ) V|0⟩ và dùng tuyến tính. ∎ (check (1): sai số 1.1e−16.)

Ghi chú: E là link tại φ = 0 và O là link tại φ = π/2, khớp định nghĩa thực nghiệm của E031.

**Prop F9.2 (chẵn/lẻ, proved).** E(−z) = E(z) và O(−z) = −O(z) với mọi z, w. Thêm: X̄(z) := ⟨0|V†XV|0⟩ chẵn.

*Chứng minh (liên hợp phức).* Trong cơ sở tính toán: X, Z, RY(w) = cos(w/2)I − sin(w/2)·[[0,1],[−1,0]] là ma trận **thực**; Y* = −Y; RX(t)* = cos(t/2)I + i sin(t/2)X = RX(−t). Do đó V(z; w)* = V(−z; w) (check (2): sai số 0 chính xác). Với P ∈ {X, Y, Z} hermitian và |0⟩ thực:
  ⟨0|V(−z)† P V(−z)|0⟩ = ⟨0|V(z)^T P V(z)*|0⟩ = (⟨0|V(z)† P* V(z)|0⟩)* = ⟨0|V(z)† P* V(z)|0⟩
(số cuối thực vì P* hermitian). Với P = Z, X: P* = P ⇒ E, X̄ chẵn. Với P = Y: Y* = −Y ⇒ O(−z) = −O(z). ∎ (check (3): 0 chính xác trên 20 × 16 điểm.)

Đây đúng là cơ chế của L-030 Lemma 1/Prop 2 (khối trainable thực ⇒ hệ số thực ⇒ hàm chẵn, ở quy ước encoding RZ); ở đây áp dụng trực tiếp cho quy ước RX/RY của KQML, nên không cần đổi cơ sở (đổi cơ sở là điểm L-030 không chuyển thẳng được, xem `literature/deep_reads/L-030_yu_single_qubit.md` §10).

**Prop F9.3 (lớp hàm, proved).** Tồn tại hệ số thực a_k(w), b_k(w) sao cho
  E(z) = Σ_{k=0}^{14} a_k cos kz,  O(z) = Σ_{k=1}^{14} b_k sin kz,
  g(z) = Σ_{k=0}^{14} cos φ·a_k cos kz + Σ_{k=1}^{14} sin φ·b_k sin kz,
và ràng buộc điểm: X̄(z)² + O(z)² + E(z)² = 1 với mọi z, trong đó X̄ là một chuỗi cosin bậc ≤ 14; do đó E² + O² ≤ 1 và |g| ≤ 1.
Ngoài ra (E, O)(w) = (E, O)(−w) (đối xứng rời rạc, check (5)).

*Chứng minh.* Bậc: liên hợp bởi RX(z) biến I, X thành chính nó và Y, Z thành tổ hợp với hệ số cos z, sin z (tần số ≤ 1); RY không phụ thuộc z; qua 14 lần liên hợp được đa thức lượng giác bậc ≤ 14 (= Prop-1; L-004). Kết hợp với F9.2: hàm chẵn chỉ có cosin, hàm lẻ chỉ có sin. Ràng buộc Bloch: V|0⟩ là trạng thái thuần nên vector Bloch (X̄, O, E) có chuẩn 1. Đối xứng w → −w: Z RY(w) Z = RY(−w), Z RX(z) Z = RX(−z), Z|0⟩ = |0⟩ ⇒ V(z; −w) = Z V(−z; w) Z; thay vào và dùng ZYZ = −Y cùng F9.2. ∎ (checks (3′), (4), (5): ≤ 4.8e−15.)

**Hệ quả (đếm bậc tự do, proved).** Tham số hoá (w, φ) ∈ T¹³ × T¹ → ℝ²⁹ (29 hệ số Fourier thực của đa thức lượng giác bậc 14) là ánh xạ trơn từ đa tạp 14 chiều; ảnh có chiều ≤ 14 < 29, do đó có độ đo Lebesgue 0 trong ℝ²⁹ (ảnh của ánh xạ C¹ từ đa tạp chiều thấp hơn). Vì tập các đa thức lượng giác bậc ≤ 14 với sup ≤ 1 có phần trong khác rỗng trong ℝ²⁹ (chứa một quả cầu nhỏ quanh 0), **link KQML không phủ được tập đó** ⇒ trả lời **phủ định** câu hỏi mở của Prop-1 ("tập hệ số đạt được có phải toàn bộ trig poly bậc 14 có biên ≤ 1?"). Ảnh của riêng (E, O) là ảnh của T¹³, chiều ≤ 13; hai RX cuối chỉ thêm **một** bậc tự do φ (φ₁, φ₂ chỉ vào qua tổng). Trong mô hình đầy đủ ŷ = σ(w·g(f(x)) + b), affine readout thêm 2 tham số, và nếu KAN phía trước dịch/giãn được z thì lớp hàm thành {g(αz + c)} — tính chẵn/lẻ khi đó là quanh z = −c/α, cận chiều tăng thêm tối đa 2 (nhận xét, chưa kiểm trên model đã train).

**Prop F9.4 (chiều ảnh = 14 chính xác; computer-assisted).** Jacobian của (w, φ) ↦ 29 hệ số có hạng 14 tại các điểm hữu tỉ đã thử; Jacobian của w ↦ (hệ số cos của E, hệ số sin của O) có hạng 13. Do ánh xạ giải tích thực, hạng tối đa đạt trên tập mở trù mật, và theo định lý hạng hằng, ảnh chứa một mảnh đa tạp con nhúng 14 chiều ⇒ **dim ảnh = 14** (và 13 cho (E, O)).
- Bằng chứng: `f009_rank_mp.py` (đạo hàm giải tích dRY/dw = −(i/2) Y RY, DFT chính xác N = 32, mpmath 60 chữ số). Draw 0 và 1: giá trị kỳ dị nhỏ nhất 1.2e−4 / 1.5e−4 (J_g) và 2.1e−4 / 2.4e−4 (J_EO), lớn hơn sai số số học (~1e−55) nhiều bậc ⇒ hạng đầy đủ. Draw 2: nhỏ nhất 3e−13 (vẫn ≫ 1e−55, nhưng cho thấy ánh xạ rất ill-conditioned ở một số điểm).
- Gap để thành "proved": tính lại với interval arithmetic hoặc số hữu tỉ chính xác (khả thi: các phần tử là đa thức theo cos/sin nửa góc tại điểm hữu tỉ của π — chưa làm).
- Lưu ý kỹ thuật: Jacobian bằng sai phân hữu hạn double precision cho giá trị kỳ dị nhỏ nhất ~1e−11 (nhiễu), dễ dẫn đến kết luận sai "hạng 13" — đã thay bằng tính chính xác cao.

**Quan sát (numerically supported, không phải định lý).** Phổ giá trị kỳ dị giảm nhanh (từ ~1.5 xuống 1e−4…1e−13): nhiều hướng trong không gian 14 chiều gần như không đổi hệ số ⇒ "số tham số hiệu dụng" theo nghĩa điều kiện số còn nhỏ hơn 14; khớp O-001 / H-S03 (phân rã phổ ở tham số ngẫu nhiên) và giả thuyết regularization ngầm (L-058). Chưa định lượng.

## 2. Lớp hàm hiệu dụng (tóm tắt chính xác)
𝓖 = { z ↦ cos φ·E_w(z) + sin φ·O_w(z) : w ∈ T¹³, φ ∈ T } ⊂ 𝒯₁₄ (đa thức lượng giác thực bậc ≤ 14, dim 29), với
- E_w chuỗi cosin (15 hệ số), O_w chuỗi sin (14 hệ số), cùng do 13 góc w xác định (không độc lập);
- ràng buộc Bloch X̄_w² + O_w² + E_w² ≡ 1 (X̄_w chuỗi cosin);
- dim 𝓖 = 14 (F9.4, computer-assisted; cận trên 14 là proved), độ đo 0 trong 𝒯₁₄;
- φ chỉ "trộn" một hàm chẵn với một hàm lẻ cố định; với φ ∈ {0, π} link **chẵn** chính xác, φ ∈ {±π/2} link **lẻ** chính xác.

## 3. Ý nghĩa cho dự án (Interp)
- C01/FourierLink bậc 14 (29 hệ số tự do) **bao trùm chặt** link lượng tử: dequantization là bao hàm, không phải tương đương. Baseline B1 "FourierLink ràng buộc" nên dùng đúng họ 𝓖 hoặc họ cha tự nhiên {cos φ·E + sin φ·O : E chẵn, O lẻ bậc ≤ 14} (30 tham số, vẫn lớn hơn 14) để tách "ràng buộc cấu trúc" khỏi "regularization".
- Không thay đổi kết luận F-001: link vẫn là hàm một biến của latent z.

## 4. Mới hay đã biết
- Bậc ≤ 14: đã biết (L-004, L-053 Thm 2.2(a)). Cơ chế chẵn/lẻ bằng liên hợp phức: cùng cơ chế với L-030 Lemma 1/Prop 2 (khối thực ⇒ hệ số thực). Phần riêng ở đây (áp dụng đúng thứ tự cổng PennyLane của KQML, hai RX cuối gộp thành một góc trộn chẵn/lẻ, cận chiều 14 vs 29, chiều đúng = 14) là **phép tính kiểm toán** — không đề xuất như đóng góp lý thuyết độc lập (khớp F-008).
