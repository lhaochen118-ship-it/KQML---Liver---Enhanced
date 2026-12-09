# L-035 — Wiedmann, Periyasamy, Scherer, "Fourier Analysis of Variational Quantum Circuits for Supervised Learning" (arXiv:2411.03450v2, 07-11-2024; IEEE QCE 2025, doi:10.1109/QCE65121.2025.00196)

| | |
|---|---|
| Mức đọc | **full** — toàn văn PDF arXiv v2 (12 trang), trích bằng `pdftotext`, đọc hết thân bài + App. A–B (novelty check lý thuyết, 2026-12-09) |
| Bản lưu | chỉ trong scratch (không commit) |
| Quy ước | **[Fact p.X §Y]** = nội dung có trong bài; **[Interp]** = diễn giải/đánh giá của agent; số trang = trang PDF arXiv v2 (bản QCE có thể đánh trang khác) |

## 1. Câu hỏi
[Fact p.1 abstract, p.1 §I] Phổ tần số của VQC có phải chỉ do encoding gates quyết định không? Tác giả chỉ ra phần variational có thể ép một số hệ số Fourier ≡ 0 (với mọi θ), nên phổ "thực" nhỏ hơn hypergrid của Schuld et al.; đưa thuật toán tính **phổ chính xác** và hệ số; dùng phổ để xếp hạng kiến trúc VQC theo dataset.

## 2. Formulation
- [Fact p.2 §II-A, Eq.(1)] f_θ(x) = ⟨0|U†(x,θ) O U(x,θ)|0⟩; encoding bằng Pauli rotation 1 qubit.
- [Fact p.2 §II-B, Eq.(3)] Phổ theo Schuld et al.: hypergrid đối xứng Ω = {ω ∈ ℤ^d : −N(x_i) ≤ ω_i ≤ N(x_i)}, N(x_i) = số lần encoding feature i.
- [Fact p.2 §II-B] Dựa trên thuật toán Nemkov et al. (PRA 108, 032406, 2023 = L-098) cho mạch **Clifford + Pauli** (cổng hằng là Clifford, cổng tham số/encoding là Pauli rotation, observable là Pauli string): đẩy mọi Clifford về cuối và hấp thụ vào observable; Eq.(4): R_P(φ)†OR_P(φ) = O nếu [O,P] = 0, = O cos φ + iPO sin φ nếu không.
- [Fact p.3 Algorithm 1, Fig.1] Cây nhị phân (Pauli path): mỗi lá gắn nhãn (s, c, s′, c′) = số nhân tử sin/cos theo từng input (s, c ∈ ℕ^d) và từng tham số (s′, c′ ∈ ℕ^w); đóng góp = tích nhân tử × ⟨0|O_leaf|0⟩.

## 3. Kiến trúc / thuật toán
- [Fact p.4 Eq.(10)] Khai triển: f_θ(x) = Σ k_{s,c,s′,c′} 2^{−Σ(s_j+c_j)} (−i)^{Σ s_j} Π_k sin(θ_k)^{s′_k} cos(θ_k)^{c′_k} × Π_j Σ_{a,b} C(s_j,a) C(c_j,b) (−1)^{s_j−a} e^{i(2a+2b−s_j−c_j)x_j}; k ∈ {0, ±1 (về độ lớn)}.
- [Fact p.4 (bullet 3) + p.5 Eq.(12)] **Ràng buộc chẵn/lẻ ở mức nút (path)**: phổ đóng góp của một nút nằm trong {ω : ω + s + c ∈ (2ℤ)^d, |ω_j| ≤ s_j + c_j}, và thêm điều kiện tổ hợp p(s,c,ω) ≠ 0 (Eq.(11), có thể tính bằng hàm hypergeometric, App. A p.11).
- [Fact p.4 bullet 2] "Since this part is unique for each term … with different s′ or c′, these can never cancel each other for all values of θ"; triệt tiêu giữa các nút chỉ có thể khi cùng (s′, c′) (p.5).
- [Fact p.5 Eq.(13)–(14)] Phổ chính xác = hợp các phổ nút mà tổng hệ số tổ hợp không triệt tiêu; công thức tường minh c_ω(θ) là đa thức lượng giác theo θ.
- [Fact p.5–6 §IV-B] Xếp hạng kiến trúc: inverse NFFT của dữ liệu với damping factor (Eq.(15)), phạt năng lượng ngoài phổ R_Ω (Eq.(17)), khoảng cách Mahalanobis R_corr (Eq.(19), heuristic) và R_punish = |Ω|/|I_N^d| (Eq.(20)).

## 4. Giả định
- [Fact p.2] Clifford + Pauli; mọi mạch có thể transpile về dạng này (Pauli rotation + CNOT là universal).
- [Fact p.6 §IV-C] Chi phí mũ cho mạch non-Clifford tổng quát (số lá cây); thí nghiệm giới hạn "small circuits with 4 qubits and no more than three layers" (dù hình Fig.3 mô tả bản 5 qubit cho Friedman — [Interp] mâu thuẫn nhỏ trong mô tả thí nghiệm).
- [Interp] Lập luận "không thể triệt tiêu với mọi θ" giả định các đơn thức sin^{s′}cos^{c′} độc lập tuyến tính — đúng khi mỗi θ_k dùng một lần (s′_k + c′_k ≤ 1); với tham số dùng lại cần thận trọng (sin² + cos² = 1).

## 5. Định lý / mệnh đề (chính xác)
- Bài **không** có theorem/proposition được đánh số; kết quả chính là Eq.(10)–(14) + Algorithm 1 (thuật toán tính phổ chính xác cho một mạch cụ thể).
- [Fact p.1 §I] Tự nhận: "derive necessary and sufficient conditions for any of the combinatorial parts to vanish" — điều kiện ở mức **nút đơn lẻ** (Eq.(11)–(12)), không phải điều kiện cấu trúc theo đồ thị/kiến trúc.
- [Fact p.4 Fig.2 caption] Hai cơ chế "heuristic" loại tần số: (i) cổng encoding **ngoài light cone** của phép đo; (ii) hai RX liên tiếp cùng trục gộp thành một (tần số 2x₁).

## 6. Thực nghiệm
- [Fact p.7 Fig.3, p.6 §IV-C] 11 kiến trúc (lấy cảm hứng từ Sim et al.), lớp entangling lặp 3 lần xen encoding RX/RY, readout Z₃; Friedman (5 chiều, 5000 mẫu) và MNIST sau t-SNE 2D; Adam lr 0.005, 100 epoch, batch 128, không tune hyperparameter.
- [Fact p.8 §V-A, Fig.4] Cùng encoding nhưng kích thước phổ từ 7 đến 6125 tần số; không có quan hệ bao hàm tầm thường. Circuit 0 (không entangler) chỉ còn 7 tần số do light cone; **"However, the missing frequencies cannot be explained by the heuristics depicted in Fig. 2 for any other cases."** (p.8).
- [Fact p.8–9 §V-B, Fig.5] Xếp hạng dự đoán khớp một phần (kiến trúc 2, 7, 9 tốt nhất trên Friedman); R_corr ước lượng từ 30 hệ số chưa đủ chính xác.

## 7. Điểm mạnh
- [Interp] Công cụ chính xác (không xấp xỉ) cho một mạch cụ thể: liệt kê đúng tập tần số không đồng nhất 0. Về nguyên tắc, áp dụng cho mạch E030 sẽ tái tạo đúng tập ANOVA term khác 0 (vì ANOVA term = nhóm tần số theo support).
- [Interp] Ghi nhận thực nghiệm quan trọng: phần lớn tần số bị loại trong mạch nhiều lớp **không** giải thích được bằng light cone / gộp rotation — tức là có cơ chế cấu trúc chưa được nêu.

## 8. Điểm yếu / threats to validity
- [Interp] Thuật toán, không phải đặc trưng đóng: không cho điều kiện theo đồ thị entangler, độ sâu L hay vị trí feature; chi phí mũ.
- [Interp] Phân tích ở mức vector tần số; không có ANOVA/interaction, không có phát biểu "hầu hết θ" (genericity) ngoài lập luận độc lập đơn thức.
- [Interp] Benchmark nhỏ, 1 seed/không báo cáo seed; R_corr là heuristic.

## 9. Open problems (tác giả nêu)
- [Fact p.9 §VI] Xấp xỉ hiệu quả hơn cho mạch lớn; nghiên cứu ảnh hưởng của observable lên phổ; trọng số giữa R_Ω, R_corr, R_punish.

## 10. Ý tưởng chuyển giao
- [Interp] Eq.(12) = **chính là Lem P** (parity lemma) của `theory/CONJ2_MULTILAYER.md` ở mức một path/nút: tần số theo x_j cùng tính chẵn lẻ với số nhân tử lượng giác s_j + c_j (= n_q). Phải trích dẫn L-035 (và L-098, L-036) cho Lem P.
- [Interp] Câu p.8 ("cannot be explained by the heuristics") là động cơ trích dẫn trực tiếp cho Prop P2/Cor P2′: một cơ chế cấu trúc (vật cản chẵn/lẻ GF(2)) giải thích một lớp tần số/term bị loại mà light cone không giải thích.
- [Interp] Có thể dùng Algorithm 1 làm "oracle" độc lập kiểm chứng Conj T* trên mạch nhỏ.

## 11. Implication for KQML-Liver-Enhanced
- **(a) feature-level support / Thm C**: L-035 chỉ nêu light cone như heuristic (Fig.2 p.4), không có chiều ngược "hầu hết θ ⇒ mọi feature trong cone đều xuất hiện" → không chồng lấn Thm C.
- **(b) Lem P / Thm T**: Lem P **đã biết** (Eq.(12) p.5, mức nút; cũng trong L-036 Methods p.7). Thm T là hệ quả trực tiếp khi nhóm tần số theo support → chỉ được trình bày như *reformulation ANOVA* của tiêu chuẩn path-parity đã có, không như đóng góp kỹ thuật mới.
- **(c) cone symplectic**: Pauli-path của L-035/L-098 theo dõi chuỗi Pauli chính xác nên ngầm "symplectic"; L-035 không phát biểu so sánh cone theo support vs theo (x,z).
- **(d) link KQML**: không liên quan trực tiếp.
