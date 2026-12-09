# arXiv:2604.04292 (→ L-097) — Campbell, Del Debbio, Wallden, "Circuit Harmonic Matrices: A Spectral Framework for Quantum Machine Learning" (arXiv v2, 05-10-2026; v1 05-04-2026)

| | |
|---|---|
| Xác minh metadata | arXiv API `id_list=2604.04292` (2026-12-09): tiêu đề, tác giả (Kyle James Stuart Campbell, Luigi Del Debbio, Petros Wallden), ngày khớp → **verified (arXiv)**; gỡ nhãn `[UNVERIFIED]` của gợi ý P3.3. Chưa có journal-ref/DOI trên arXiv |
| Mức đọc | **full (targeted)** — toàn văn PDF v2 (81 trang) trích bằng `pdftotext`; đọc kỹ §I (p.1–4), §II (p.4), Prop/Cor IV.1 (p.8), §VII.A–B ví dụ YZY (p.18–19), "Scope and limitations" (p.35), App. E (p.63–65), App. F (p.66–69), App. G cuối (p.73), bảng giao thức App. B (p.40); phần còn lại (QNTK §V, two-copy §VI/App. I, các bảng học) **đọc lướt** |
| Bản lưu | chỉ trong scratch (không commit) |
| Quy ước | **[Fact p.X §Y]** / **[Interp]**; số trang = trang PDF arXiv v2 |

## 1. Câu hỏi
[Fact p.1 abstract, §I] Ngoài tập tần số do encoder cho phép, thiết kế mạch (cổng trainable, trạng thái đầu, observable) quyết định **hệ số Fourier biến thiên thế nào và tương quan ra sao** theo tham số, và điều đó liên hệ với tốc độ/sai số học (QNTK, spectral bias) như thế nào.

## 2. Formulation
- [Fact p.4 §II, Eq.(1)–(4)] U(θ,x) = W_L S_L(x) ⋯ W_1 S_1(x); f(x;θ) = Tr(O U ρ₀ U†) = Σ_ω a_ω(θ) e^{iω·x}; generator trong mỗi khối encoding giao hoán.
- [Fact p.2 §I.B] **Circuit harmonic matrix** C: a(θ) = C ψ(θ), ψ_k(θ) = e^{ik·θ}; hàng = tần số input, cột = harmonic tham số; C cố định khi đã chọn encoder, cổng, ρ₀, O.
- [Fact p.8 Prop. IV.1, Cor. IV.1] Dưới ensemble đều trên torus tham số: Cov_θ[a] = C°C°†. Cor. IV.1: v_ω = 0 ⇔ C_{ωk} = 0 ∀k ≠ 0 (hệ số hằng); "identically absent only if C_{ω0} = 0 as well".
- [Fact p.64 Prop. E.1] supp_x f ⊆ Ω = Ω^{(1)} ⊕ ⋯ ⊕ Ω^{(L)} (Minkowski sum; envelope độc lập θ) — kết quả chuẩn kiểu Schuld et al.

## 3. Kiến trúc / thuật toán
- [Fact p.67 Lemma F.1] Pauli conjugation branching (cos/sin) cho Clifford + Pauli rotation; Clifford hoán vị chuỗi Pauli có dấu.
- [Fact p.69 App. F.5] Cảnh báo: path trung gian có thể chứa tần số ngoài Ω và triệt tiêu trong tổng (ví dụ RY(−x)RY(x)).
- [Fact p.69 Lemma F.2] Với tham số dùng một lần (single-use), mỗi path sinh đúng 2^{b_p} character tham số, support tham số ⊆ {−1,0,1}^m.
- [Fact p.2 contribution 2; §VI] Two-copy Pauli propagation tính covariance và QNTK trung bình mà không dựng C đầy đủ (chi phí xấu nhất vẫn mũ; có pruning, p.35).

## 4. Giả định
- [Fact p.35 "Scope and limitations"] Biểu diễn CHM cần khai triển hữu hạn; thuật toán trực tiếp chỉ cho Clifford–Pauli + controlled rotation; tham số độc lập dùng một lần, ensemble đều; encoder có generator giao hoán trong khối.
- [Fact p.35; p.40 Table III] **Phạm vi thực nghiệm: một input vô hướng (d_x = 1), L = 1 lớp encoding song song RX(x)^{⊗n} hoặc RY(x)^{⊗n}, n = 2..6, độ sâu trainable d = 1..5**, O = n^{−1}Σ_j Z_j; 8 họ mạch (Circuits 15–19 của Sim et al., HEA, YZY có/không entangler — theo Strobl et al., p.18).
- [Fact p.35] "numerical support and rank thresholds do not certify exact zeros"; support được xác định bằng ngưỡng phương sai (p.18 Eq.(73)).

## 5. Định lý / mệnh đề (chính xác)
- Prop. IV.1 + Cor. IV.1 (p.8): đặc trưng **zero variance** qua hàng của C (không phải đặc trưng support theo kiến trúc).
- Cor. V.1 (p.12, §V): cận dưới sai số huấn luyện từ affine span của output (chi tiết chứng minh đọc lướt).
- Prop. E.1 (p.64): envelope Ω (chuẩn).
- Lemma F.1–F.2 (p.67, p.69): branching Pauli và support character tham số.
- Prop. I.1: two-copy contraction chính xác (đọc lướt).
- **Không có** phát biểu nào về: support theo feature/biến khi có nhiều input, light cone theo đồ thị entangler, genericity ("hầu hết θ") của support, chẵn/lẻ tần số theo path, ANOVA/interaction.

## 6. Thực nghiệm
- [Fact p.18 §VII.B, Fig.9] YZY-entangling RX: d = 1 chỉ hỗ trợ |ω| ≤ 2; từ d = 2 bão hoà envelope {−n..n}. Circuits 15, 17, 19 đủ support ở d = 1; HEA và YZY-entangling ở d = 2; Circuits 16, 18 cần d = 4 (n = 6).
- [Fact p.19] "Opposite-parity frequencies have no resolved coupling in the displayed YZY matrices, while same-parity entries can be nonzero" — quan sát **tương quan** giữa tần số cùng/khác tính chẵn lẻ (một biến), không phải luật loại tần số.
- [Fact p.2–3 §I.B] 400 cấu hình; depth tăng → tổng phương sai giảm nhưng học nhanh/tốt hơn (84/96 nhanh hơn, 90/96 MSE thấp hơn ở d = 5 so với d = 1); thêm qubit làm chậm học ban đầu (50/58); không có lợi thế bền vững từ "covariance alignment".

## 7. Điểm mạnh
- [Interp] Khung thống nhất variance/covariance/QNTK từ một ma trận cố định; tính chính xác (không lấy mẫu) cho Clifford–Pauli; so sánh có kiểm soát với học thực tế; phần limitations trung thực.

## 8. Điểm yếu / threats to validity
- [Interp] Một biến vô hướng, một lớp encoding: không chạm tới cấu trúc đa biến (ANOVA) hay re-uploading trong thực nghiệm.
- [Fact p.35] Support xác định bằng ngưỡng số, không chứng nhận zero chính xác; pruning chưa phân tích độ nhạy.
- [Fact p.35] Kết luận là "associations and qualified negative findings within this benchmark".

## 9. Open problems (tác giả nêu)
- [Fact p.35 §VIII.D Outlook] Kiểm định thống kê hệ số trên tổ hợp mạch–target held-out; nghiên cứu hình học bên trong covariance span (làm sắc cận affine-span); theo dõi hướng tangent trong quá trình học. [Fact p.35 Scope] Tham số dùng lại và ensemble không đều chưa được hỗ trợ. [Fact p.73] Áp dụng light-cone/partial redundancy của Mhiri et al. (L-033) cho mạch re-uploading cần thêm giả định.

## 10. Ý tưởng chuyển giao
- [Interp] Cor. IV.1 phân biệt "hệ số hằng" với "vắng mặt đồng nhất" — nên dùng đúng thuật ngữ này khi phát biểu Thm C/Conj T*: "≢ 0 như hàm của θ" ≠ "biến thiên theo θ".
- [Interp] Phương sai hệ số theo ANOVA term (Var f_S qua ensemble tham số) có thể tính bằng two-copy method — công cụ đo "term trong cone nhưng ~1e−13" (giới hạn §9 của CONJ2).
- [Interp] Cảnh báo App. F.5 (tần số trung gian triệt tiêu) áp dụng cho coarse path của Thm T: coarse path là **siêu tập**, nên Thm T chỉ cho chiều cần — đúng như đã phát biểu.

## 11. Implication for KQML-Liver-Enhanced
- **(a)–(c)**: **không chồng lấn**. CHM không xét support theo feature, đồ thị entangler, light cone hay đa biến; thực nghiệm d_x = 1, L = 1 (p.35, p.40).
- **(b)**: chỉ có quan sát tương quan same-parity (p.19); luật chẵn/lẻ theo path đã có ở L-035 Eq.(12) và L-036 Methods (xem deep read L-035).
- **(d)**: không liên quan trực tiếp; chỉ hữu ích như khung đo variance/covariance của 29 hệ số link nếu cần định lượng "số tham số hiệu dụng" (Quan sát cuối PROOF_F009).
- Gợi ý registry: thêm làm **L-097**.
