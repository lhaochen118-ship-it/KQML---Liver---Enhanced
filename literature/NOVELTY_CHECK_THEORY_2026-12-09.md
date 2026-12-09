# Novelty check (lý thuyết) — CONJ2_MULTILAYER §0 và PROOF_F009 (2026-12-09)

| | |
|---|---|
| Ngày | 2026-12-09 |
| Đối tượng | (a) Thm N / Cor N1 / Thm C; (b) Lem P / Thm T / Conj T\* / Prop P2 / Cor P2′; (c) Prop S; (d) Prop F9.1–F9.4 — xem `theory/CONJ2_MULTILAYER.md` §0 và `theory/PROOF_F009_parity.md` |
| Toàn văn đã đọc | L-035 (full → `deep_reads/L-035_wiedmann_fourier_vqc.md`); arXiv:2604.04292 = L-097 (full targeted → `deep_reads/arXiv2604.04292_circuit_harmonic_matrices.md`); L-036 Sulimov & Lehmann (full: thân bài p.1–5 + Methods p.6–9; phần phần cứng đọc lướt); L-098 Nemkov et al. 2023 (targeted: §I–II, p.9 light cone); L-033 Mhiri et al. (targeted: §3.2–3.3 light cone, p.10); L-037 (deep read có sẵn + mở lại PDF kiểm 4 trích dẫn: p.5, p.6, p.31, p.32) |
| Tìm kiếm | arXiv API (46 truy vấn tìm kiếm + 2 lượt id_list), OpenAlex (9), Crossref (5 + 1 tra DOI) — log: `search_raw/querylog.tsv` (dòng có tag `NOVELTY-THEORY`), kết quả thô: `search_raw/novelty_theory_search.txt` |
| Giới hạn | Không có Google Scholar/Semantic Scholar; arXiv API với cụm từ trong ngoặc kép cho recall thấp (nhiều truy vấn total = 0); snowballing chỉ qua reference của L-035, L-036, L-097; companion paper của L-036 ("Quantum models pay for non-linearity in data encodings", Research Square 2026) **chưa đọc**; Strobl et al. (Fourier fingerprints) chưa đọc. Mọi verdict "novel" = **novel-as-far-as-searched** |

Quy ước: **[Fact p.X]** = đọc được trong nguồn (trang PDF arXiv); **[Interp]** = đánh giá của agent; **[Scratch]** = kiểm tra số nhanh của agent, không phải thí nghiệm đăng ký.

## 0. Tóm tắt verdict

| Mục | Verdict | Gần nhất (trích chính xác) | Phần còn lại có thể claim |
|---|---|---|---|
| (a1) Cận trên: f chỉ phụ thuộc x_F, F = B_G(0,r) với CZ; term S ⊄ F ≡ 0 (Thm N, Cor N1) | **known** (backward light cone, folklore) | L-037 Lemma 2 p.5 + App. E.5 p.31 (1 vòng: support ⊆ {n}∪N(n); entangler trước readout không tác dụng); L-035 Fig.2 p.4 (light cone loại encoding gate); L-098 p.9 (reverse light cone theo đồ thị, QAOA); L-033 p.10 (backward causal light cone, brickwise) | Không claim; chỉ phát biểu lại ở mức ANOVA + quy tắc r = L/L−1 |
| (a2) Chiều đủ: với hầu hết θ, tập feature được dùng **đúng bằng** B_G(0,r) cho L ≥ 1 lớp re-uploading (Thm C) | **novel-as-far-as-searched** (kỹ thuật chuẩn) | L-037 Cor.1 p.6 + App. D.6 p.24–25 (genericity, 1 lớp encoding, 1 vòng); L-037 App. F p.32: "we do not extend Proposition 3, Corollary 1 or Algorithm 1 to L > 1"; L-036 p.2/p.7: path bound exact 203/204 mạch (thực nghiệm, 1 biến) | Đặc trưng chính xác mức feature cho re-uploading nhiều lớp với CZ trên đồ thị bất kỳ, witness Clifford transport |
| (b1) Parity lemma (Lem P) | **known** | L-035 Eq.(12) p.5 (phổ của một nút: ω + s + c ∈ (2ℤ)^d, \|ω_j\| ≤ s_j + c_j); L-036 Methods "Pauli-path support bound" p.7 (ω ≡ b mod 2; "one branch counter per input variable", "per-variable parity rule") | Không claim |
| (b2) Tiêu chuẩn cần mức ANOVA term (Thm T) | **partially known** (hệ quả một dòng của L-036 p.7 khi nhóm tần số theo support) | L-036 p.7; L-035 Eq.(12)–(13) p.5 | Chỉ như *reformulation ANOVA*; biến thể coarse (theo loại symplectic) là relaxation của bound L-036 |
| (b3) Conj T\* (chiều ngược, θ generic) | **partially known (thực nghiệm)**; chưa thấy chứng minh | L-036 p.2, p.7: bound "sound in 204 of 204 circuits and exact in 203"; ngoại lệ do reflection rule (c₀ ≡ 0) | Bằng chứng cho mạch đa biến/ANOVA; phải nêu ngoại lệ kiểu reflection của L-036 như rủi ro cho Conj T\* |
| (b4) Prop P2 / Cor P2′: hệ GF(2) và điều kiện đồ thị đóng (N(0) độc lập, N(0) ⊆ N(q), \|N(0)\| chẵn) ⇒ main effect ≡ 0 (CZ, L = 2) | **novel-as-far-as-searched** | L-036 GF(2) frame checker p.2, p.8 (GF(2) nhưng cho **đối xứng frame** time-reversal/reflection — cơ chế khác); L-035 p.8 ("cannot be explained by the heuristics") | Đặc trưng đồ thị đóng cho triệt tiêu cấu trúc mức term; giải thích ngoại lệ ring-4 |
| (c) Cone tuần tự (order-based) cho CNOT không chặt; cần cone symplectic (Prop S) | **partially known** (ngầm trong mọi phương pháp Pauli propagation; chưa thấy phát biểu tường minh) | L-098 p.2–3, L-035 Algorithm 1 p.3, L-036 p.7–8 (theo dõi chuỗi Pauli chính xác; Clifford tuyến tính trên vector symplectic); L-037 Lemma 2 p.5 (light cone "đại số") | Phản ví dụ sơ cấp + đo mức lỏng (12/150, 171/200 vs 188/200) — chỉ là remark |
| (d) Link KQML: g = cos φ·E + sin φ·O, E chẵn/O lẻ, ≤ 14 bậc tự do (Prop F9.1–F9.4) | **known (cơ chế)**; áp dụng cụ thể = audit | L-030 Lemma 1 / Prop 2 p.5 (khối thực ⇒ hệ số thực ⇒ hàm chẵn, quy ước RZ); L-035 Fig.2 p.4 (hai rotation cùng trục liên tiếp gộp thành một); L-036 p.8 (luật phản xạ x ↦ −x bằng frame); L-004 / L-053 (bậc ≤ 14) | Không claim lý thuyết; dùng làm audit/motivation (khớp F-008) |

## 1. (a) Support mức feature cho re-uploading nhiều lớp với CZ

**Bằng chứng.**
- [Fact L-037 p.5 Lemma 2] Ising entangler: U†Ẑ_nU = Ẑ_n; "an entangler placed directly before the readout has no effect on O" ⇒ đúng là trường hợp r = L − 1 (không readout Rot) ở 1 vòng. [Fact p.31 App. E.5] với mọi lớp cổng 2 qubit trên các cạnh tại n, support ⊆ {n}∪N(n). [Fact p.6 Cor.1; p.24–25 App. D.6] "b ≠ 0 tại một θ ⇒ c_ω ≠ 0 tại hầu hết θ" (đa thức lượng giác nửa góc). [Fact p.32 App. F] "we do not extend Proposition 3, Corollary 1 or Algorithm 1 to L > 1"; re-uploading chỉ thực nghiệm. Thiết lập của L-037 mã hoá *cùng* biến trên nhiều qubit (x trên 7 qubit, t trên 7 qubit; deep read §8), không phải mỗi feature một qubit.
- [Fact L-035 p.4 Fig.2] light cone là "heuristic" loại tần số; [p.8] nhiều tần số mất "cannot be explained by the heuristics … for any other cases" — không có chiều ngược.
- [Fact L-098 p.9] "To every observable one associates a reverse light cone, containing all qubits that are connected to the observable by the entangling gates" (QAOA, kích thước theo bậc đồ thị) — cận trên, không phải genericity.
- [Fact L-033 p.10] backward causal light cone cho brickwise local 2-design; dùng để giảm phổ hiệu dụng và chặn phương sai (1 lớp encoding).
- [Fact L-097 p.35, p.40] CHM: một input vô hướng, L = 1 — không xét support theo feature.
- [Fact L-036 p.2, p.7] path bound (theo Pauli string) "exact in 203" trên 204 mạch, một biến vô hướng; 2-D: tái tạo support chính xác 3 mô hình — **thực nghiệm**, không có định lý genericity.

**Verdict.** (a1) known; (a2) novel-as-far-as-searched. Kỹ thuật (support propagation + analyticity + một witness) là chuẩn và đã dùng ở L-037; mới là *phát biểu và witness* cho L > 1, đồ thị bất kỳ, mức feature (Clifford transport dọc đường ngắn nhất cảm sinh).

**Wording an toàn cho paper.** "The inclusion of the feature support in the graph ball B_G(0, r) is the standard backward light-cone argument [L-037, L-098]. We show that it is attained: for almost every parameter vector, the model depends on every feature in B_G(0, r), for any number of re-uploading layers. For a single entangling round, the analogous genericity statement is Corollary 1 of [L-037]; we are not aware of a multi-layer version." Tránh: "first characterization of the Fourier support of re-uploading circuits" (L-035 đã có thuật toán tính phổ chính xác cho mạch bất kỳ, chi phí mũ).

## 2. (b) Parity lemma, tiêu chuẩn mức term, vật cản GF(2)

**Bằng chứng.**
- [Fact L-035 p.4–5 Eq.(10)–(12)] mỗi nút (path) có nhãn (s, c); phổ nút ⊆ {ω : ω + s + c ∈ (2ℤ)^d, |ω_j| ≤ s_j + c_j, p(s,c,ω) ≠ 0}. Đây là Lem P (n_q = s_q + c_q).
- [Fact L-036 p.7 "Pauli-path support bound"] "Propagating the readout backwards and counting, for each Pauli string, the number b of encodings branched on gives a sound bound: supp(f) ⊆ ∪ {ω : |ω| ≤ b, ω ≡ b (mod 2)} over strings in {I, Z}^⊗N that survive to |0⋯0⟩ … With one branch counter per input variable the bound extends to several inputs; it reproduces the exact 2-D supports … (including the per-variable parity rule)." (ký hiệu ∪ và ⊗N bị mất khi trích text, khôi phục theo ngữ cảnh.) [p.9] mô hình ancilla-tracing: "odd k₁, even k₂".
- [Interp] Thm T = áp dụng bound per-variable của L-036 cho tập tần số có support đúng bằng S (ω_q ≠ 0 ⇔ q ∈ S; ω_q = 0 cần b_q chẵn). Coarse path của CONJ2 (theo loại symplectic, bỏ ràng buộc W_0/|0⟩) là relaxation của bound L-036 (theo chuỗi Pauli chính xác, có điều kiện "survive to |0⋯0⟩") — nên mọi zero Thm T chứng nhận thì bound L-036 (per-variable) cũng chứng nhận. Chưa chạy code của L-036 để xác nhận.
- [Fact L-036 p.2, p.8] GF(2) frame checker: tìm frame F = Q K^k (Pauli string, có/không liên hợp phức) sao cho U(x + π)|0⟩ ∝ F_end U(x)|0⟩ (time-reversal) hoặc luật phản xạ π − x, −x; mỗi điều kiện cổng là một phương trình affine trên GF(2). Hệ quả là phương trình hàm f(x + π) = s f(x), f(π − x) = −f(x), f(−x) = ±f(x). Census: 6,120 cấu hình; "50 cases in two CZ/Hadamard-based families stay unexplained and mark the limit of the frame class" (chỉ c₀ triệt tiêu).
- [Scratch] Mô phỏng lại (độc lập với E030) ring-4, CZ, L = 2, có readout Rot, quan sát Z₀, 3 bộ θ ngẫu nhiên, FFT lưới 5⁴: Var main effect {2} ≈ 1e−34 (các qubit khác 1e−4…4e−2) — tái tạo ngoại lệ E030; và **không** tồn tại đối xứng f(Dx + πv) = s f(x) nào với D ∈ {±1}⁴, v ∈ {0,1}⁴, s = ±1 (kiểm trên 40 điểm ngẫu nhiên, ngưỡng 1e−9). ⇒ triệt tiêu ring-4 **không** phải selection rule kiểu frame của L-036; nó là vật cản path-parity (thuộc phạm vi bound per-variable của L-036, nhưng L-036 không đặc trưng khi nào vật cản xảy ra). Script: chỉ trong scratch (`ring4_symcheck.py`), sơ bộ.
- [Fact L-035 p.8] tác giả ghi nhận tần số mất không giải thích được — động cơ trực tiếp.

**Verdict.** (b1) known; (b2) partially known (reformulation); (b3) partially known về mặt thực nghiệm, chưa thấy chứng minh; (b4) novel-as-far-as-searched.

**Rủi ro cho Conj T\*.** [Fact L-036 p.2] luật phản xạ cho c₀ ≡ 0 trong khi path bound cho phép c₀ — tức path bound *không luôn chặt*. Với mạch E030 (W_0 Rot tổng quát, Rot trainable trước/sau mỗi encoding) chưa thấy phản ví dụ, nhưng Conj T\* nên được phát biểu cho S ≠ ∅ hoặc thêm giả định loại trừ đối xứng frame.

**Wording an toàn.** "The parity constraint on Pauli paths is known [L-035, Eq. (12); L-036, Methods]; grouping frequencies by support gives a necessary condition for a functional-ANOVA term to be non-zero. Our contribution is a closed-form graph criterion (a GF(2) system) for when this obstruction forces a term in the light cone to vanish identically, which explains, e.g., the vanishing main effect of the antipodal qubit on a 4-cycle; this vanishing is not induced by a time-reversal or reflection symmetry of the kind studied in [L-036]." Tránh: "we introduce a Pauli-path parity lemma", "new selection rule" (L-036 dùng đúng thuật ngữ này).

## 3. (c) Cone tuần tự vs cone symplectic cho CNOT

**Bằng chứng.**
- [Fact L-098 p.2–3; L-035 p.2–3 Algorithm 1] Pauli-path cho Clifford + Pauli: Clifford hấp thụ vào observable, theo dõi chuỗi Pauli chính xác ⇒ không dùng cone theo support.
- [Fact L-036 p.7–8] path bound chạy trên "distinct Pauli strings"; "Clifford conjugation is linear on the symplectic vector".
- [Fact L-037 p.5 Lemma 2] cổng giao hoán với observable hiện tại không mở rộng support (light cone đại số, 1 vòng).
- [Interp] Không tìm thấy phát biểu tường minh rằng cone theo support có thứ tự (order-aware) lỏng với CNOT hướng hỗn hợp; nhưng đây là hệ quả sơ cấp của quy tắc CNOT: Z trên control và X trên target giao hoán.

**Verdict.** partially known (folklore/ngầm định trong công cụ chuẩn). Không nên là contribution chính.

**Wording an toàn.** "Support-based (gate-order-aware) light cones can over-approximate the dependence set for CNOT entanglers with mixed orientations; tracking the symplectic (x, z) type of each qubit, as Pauli-propagation methods implicitly do [L-098, L-035, L-036], removes this slack in all circuits we tested." Tính chặt của cone symplectic vẫn là conjecture.

## 4. (d) Link 1 qubit của KQML

**Bằng chứng.**
- [Fact deep read L-030 §2, p.5 Lemma 1 / Prop 2] chỉ RY trainable với encoding RZ ⇒ hệ số thực ⇒ chỉ hàm chẵn (cơ chế liên hợp phức/khối thực). PROOF_F009 áp dụng cùng cơ chế trực tiếp cho RX/RY.
- [Fact L-035 p.4 Fig.2] "two x₁-rotation gates combine into a single rotation around the same axis" — chính là bước RX(φ₂)RX(φ₁) = RX(φ) của F9.1.
- [Fact L-036 p.8] luật phản xạ x ↦ −x (frame, "the same linear system without the frame update at encodings") — họ hàng của F9.2.
- Bậc ≤ 14: L-004, L-053 Thm 2.2(a) (NOVELTY_CHECK §1). Cận chiều ảnh ≤ số tham số (ánh xạ trơn, độ đo 0) là lập luận chuẩn.
- [Fact L-097 p.12 Cor. V.1] cận affine-span cho sai số huấn luyện — công cụ khác, không trùng.

**Verdict.** known (cơ chế); phép tính cho đúng chuỗi cổng KQML (14 vs 29, φ trộn chẵn/lẻ) là audit, không phải contribution — giữ nguyên đánh giá trong PROOF_F009 §4.

**Wording an toàn.** "Applying the standard real-block (complex-conjugation) argument [L-030] and merging the two final RX rotations, the executed link is g = cos φ·E + sin φ·O with E even, O odd, of degree ≤ 14; its parameter-to-coefficient map has a ≤ 14-dimensional image in the 29-dimensional coefficient space." Tránh: "we prove a new expressivity limitation".

## 5. Hệ quả cho kế hoạch
- [Interp] Trước P6: trích dẫn bắt buộc L-035, L-036, L-037, L-098 trong phần lý thuyết; đổi tên Lem P thành "path-parity constraint (known)".
- [Interp] Contribution lý thuyết khả dĩ còn lại: Thm C (genericity L > 1, mức feature) và Prop P2/Cor P2′ (đặc trưng đồ thị của triệt tiêu cấu trúc mức term) + Conj T\* như conjecture có bằng chứng. Đề nghị kiểm thêm: chạy path bound per-variable kiểu L-036 trên các mạch E030 để xác nhận suy luận "Thm T ⊆ bound L-036" (chưa làm).
- [Interp] Rủi ro còn lại: companion paper của L-036 và các công trình Pauli-propagation khác (Angrisani, Rudolph et al.) chưa đọc toàn văn; nên snowball citing works của L-036 trước khi nộp.
