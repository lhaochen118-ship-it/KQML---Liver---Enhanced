# CONJ2_MULTILAYER — Light-cone đại số, genericity và vật cản chẵn/lẻ cho ANOVA của PQC re-uploading nhiều lớp

| | |
|---|---|
| Ngày | 2026-12-09 (T-THEORY) |
| Phụ thuộc | E030 (`experiments/E030_anova_lightcone/`, chỉ đọc/import), L-037, L-031, L-038, L-030 |
| Script (không dùng dữ liệu) | `theory/scripts/conj2_pauli_path.py` (+`.log`), `conj2_out_of_sample.py` (+`.log`, `.json`), `conj2_witness_and_parity.py` (+`.log`) |
| Phạm vi áp dụng | PQC mỗi feature một qubit (pre-layer tách theo feature). **Không** áp dụng cho KQML bản chạy (KAN trộn feature trước PQC; xem DEEP_READ_SYNTHESIS C4) |

> **Cập nhật trạng thái 2026-12-10 (sau review + người đọc thứ hai; bảng §0 bên dưới giữ nguyên bản gốc để truy vết):** Thm N, Cor N1, Thm C, Lem P, Thm T: proved (reviewed). **Conj T\* → Thm T\*: proved dưới giả định A1–A6** (`theory/review/SECOND_READER_2026-12-09.md`; 1073/1073 kiểm số). **Tính chặt cone symplectic (Prop S): proved.** **Hệ quả (i) — P2 "⇔" / Cor P2′ "⇔": proved khi có W₀ (102/102; 72/72), refuted khi không có W₀** (709/1378 cặp vét cạn giải được nhưng ≡ 0). Mọi claim phải nêu rõ "độ đo đều [0,2π)" và "có W₀". Các con số "401/401", "183/183" trong file này là đối chiếu giữa hai tiêu chuẩn tổ hợp, không phải mô phỏng mạch (review D-031). Trạng thái chính thức: `theory/THEORY_NOTES.md`.

## 0. Bảng trạng thái

| ID | Phát biểu (rút gọn) | Trạng thái |
|---|---|---|
| Thm N | f chỉ phụ thuộc x_F, F = algebraic cone (commutation-aware) qua L lớp; mọi ANOVA term S ⊄ F bằng 0 với mọi θ, mọi độ đo tích; cận bậc theo từng feature | **proved** |
| Cor N1 | CZ: F = B_G(0, r), r = L (có readout Rot) hoặc L − 1 (không); deg_{x_q} f ≤ r − d(0,q) + 1 | **proved** |
| Thm C | CZ, mức tập feature: với hầu hết θ, tập feature mà f phụ thuộc **đúng bằng** B_G(0, r) | **proved** (witness Clifford tường minh + analyticity); kiểm số 168 cặp (graph, q) |
| Prop S | CNOT: cone tuần tự của E030 là cận trên hợp lệ nhưng **không chặt**; cone symplectic (theo bit x/z) là cận trên chặt hơn | phần "cận trên": **proved**; "không chặt": **proved** bằng phản ví dụ tường minh + 12/150 mạch ngẫu nhiên; tính chặt của cone symplectic: **conjecture**, numerically supported |
| Lem P | Parity lemma: một Pauli path mang Y/Z trên qubit q ở n_q lớp encoding chỉ đóng góp tần số ω_q cùng tính chẵn lẻ với n_q | **proved** |
| Thm T | Tiêu chuẩn path-signature: f_S ≢ 0 ⇒ tồn tại coarse path có n_q ≥ 1 ∀q∈S và n_q chẵn ∀q∉S | **proved** |
| Conj T* | Chiều ngược của Thm T với θ generic | **conjecture**; khớp chính xác 2280/2280 mạch E030 + 150/150 mạch ngẫu nhiên ngoài lưới + 21 mạch chọn tay |
| Prop P2 | L = 2, CZ, readout, d(0,q) = 2: main effect {q} ≡ 0 nếu hệ GF(2) (§6) vô nghiệm | **proved** (chiều triệt tiêu); chiều "có nghiệm ⇒ ≠ 0 generic": conjecture (khớp 401/401) |
| Cor P2' | Nếu N(0) độc lập, N(0) ⊆ N(q), \|N(0)\| chẵn ⇒ main effect của q ≡ 0 (giải thích ngoại lệ ring-4) | **proved**; chiều đảo (các trường hợp khác ≠ 0): numerically supported 183/183 |

Quy ước: "proved" = chứng minh đầy đủ trong file này (có thể dựa trên các sự kiện chuẩn được nêu rõ); "numerically supported" = kiểm bằng FFT chính xác trên lưới (2L+1)^m ở tham số ngẫu nhiên, ngưỡng tương đối 1e−22 như E030.

## 1. Thiết lập
Qubit V = {0,…,m−1}, đồ thị G với danh sách cạnh có thứ tự. Mạch E030 (thứ tự thời gian): W_0; với l = 1..L: S_l(x) = ⊗_q RX(x_q), W_l = ⊗_q Rot(θ_{l,q}), E_l = tích các cổng 2 qubit trên cạnh (CZ, hoặc CNOT theo thứ tự liệt kê); sau cùng readout R = ⊗_q Rot (tuỳ chọn); quan sát Z_0. f_θ(x) = ⟨0^m|U†Z_0U|0^m⟩.

**Heisenberg ngược**: O_{L+1} = R†Z_0R; với l = L..1: O′_l = E_l†O_{l+1}E_l, O″_l = W_l†O′_lW_l, O_l = S_l†O″_lS_l; f = ⟨0|W_0†O_1W_0|0⟩. Gọi C_l := supp(O″_l) (support tại thời điểm encoding lớp l).

**ANOVA**: với độ đo tích μ = ⊗μ_q, f = Σ_S f_S, f_S = Σ_{T⊆S} (−1)^{|S∖T|} E[f | x_T]. Với μ đều trên [0,2π)^m và f đa thức lượng giác: f_S = Σ_{ω: supp ω = S} c_ω e^{iω·x}, Var f_S = Σ |c_ω|² (định nghĩa của E030).

## 2. Bổ đề cơ bản (proved)
- **L1 (support).** Cổng 1 qubit không đổi support. Cổng 2 qubit G trên {a,b}: supp(G†OG) ⊆ supp O ∪ {a,b}, và G†OG = O nếu {a,b} ∩ supp O = ∅.
- **L2 (lớp CZ).** E = Π_e CZ_e (giao hoán). Với A = supp O: tách E = E_A E_far (E_far gồm cạnh không chạm A, giao hoán với O và với E_A) ⇒ E†OE = E_A†OE_A, supp ⊆ N[A] := A ∪ N(A), **không phụ thuộc thứ tự cạnh**. Nếu O chéo (thuộc span các chuỗi Z) thì E†OE = O.
- **L3 (độc lập ⇒ term bằng 0).** Nếu f không phụ thuộc x_j và μ là độ đo tích thì f_S = 0 với mọi S ∋ j: trong công thức Möbius, ghép T với T ∪ {j} (T ∌ j): E[f|x_{T∪j}] = E[f|x_T] nên các số hạng triệt tiêu từng cặp.
- **L4 (analyticity; kỹ thuật như L-037 Cor.1/App. D.6).** Mỗi phần tử của Rot(a,b,c) là đa thức theo cos, sin của nửa góc ⇒ c_ω(θ) là đa thức thực-giải tích theo θ ∈ ℝ^P, và Var f_S(θ), τ_q(θ) := Σ_{S∋q} Var f_S(θ) cũng vậy. Sự kiện chuẩn: hàm giải tích thực trên ℝ^P không đồng nhất 0 có tập không điểm đóng, không có điểm trong và độ đo Lebesgue 0. ⇒ chỉ cần **một** witness θ* để có "≠ 0 với hầu hết θ"; giao hữu hạn các tập như vậy vẫn có độ đo đầy đủ.

## 3. Chiều cần (Thm N, Cor N1 — proved)
**Định nghĩa (algebraic cone).** A_{L+1} = {0}. CZ: A′_l = A_{l+1} nếu (l = L và không có readout Rot) — vì O_{L+1} = Z_0 chéo (L2) — ngược lại A′_l = N[A_{l+1}]. CNOT: A′_l = truy ngược tuần tự (cạnh theo thứ tự ngược, cạnh chạm cone thì thêm cả hai đầu). A_l = A′_l (W, S cục bộ). F := ∪_l A′_l. (Đây đúng là `algebraic_cone_features` của E030.)

**Thm N.** (i) C_l ⊆ A′_l với mọi l; (ii) f_θ chỉ phụ thuộc x_F; (iii) với mọi θ, mọi độ đo tích, f_S ≡ 0 khi S ⊄ F; (iv) deg_{x_q} f ≤ #{l : q ∈ A′_l}.
*Chứng minh.* (i) quy nạp ngược bằng L1/L2. (ii) RX(x_q) tác dụng lên qubit q; nếu q ∉ C_l thì S_l† O″_l S_l không chứa x_q (L1). Do đó O_l chỉ chứa x_q tại các lớp l có q ∈ C_l. (iii) từ (ii) + L3. (iv) liên hợp bởi RX(x) đưa vào hệ số bậc ≤ 1 theo x (Y, Z ↦ tổ hợp cos x, sin x; I, X cố định); x_q chỉ vào tại #{l : q ∈ C_l} lớp. ∎

**Cor N1 (CZ).** Quy nạp: A′_l = B_G(0, L − l + 1) (có readout) hoặc B_G(0, L − l) (không readout) ⇒ F = B_G(0, r) với r = L hoặc L − 1, và deg_{x_q} f ≤ r − d(0,q) + 1. Thứ tự cổng CZ không quan trọng (L2). ∎
Kiểm: khớp cột `cone` của E030 cho mọi cấu hình CZ.

## 4. Chiều đủ ở mức tập feature cho CZ (Thm C — proved)
**Thm C.** CZ trên G bất kỳ, L ≥ 1, có hoặc không readout Rot (W_0 có hay không đều được). Với hầu hết θ (ngoài một tập đóng độ đo 0): {q : f_θ phụ thuộc x_q} = B_G(0, r). Tương đương: τ_q(θ) > 0 ⇔ q ∈ B_G(0, r), tức mỗi feature trong cone xuất hiện trong ít nhất một ANOVA term khác 0.

*Chứng minh.* "⊆" là Cor N1. "⊇": theo L4 chỉ cần với mỗi q ∈ B(0,r), q ≠ 0, một θ* có τ_q(θ*) > 0 (q = 0: θ* = 0 (mọi Rot = I) và x_{−0} = 0 cho f = cos(L·x_0): phần trên qubit 0 chỉ chịu L phép RX(x_0), các nhân tử Z do CZ sinh ra trên qubit khác giao hoán với mọi cổng còn lại và có kỳ vọng 1 trên |0⟩; kiểm số sai số ≤ 3.3e−16). Nếu tại θ*, x_q ↦ f(x_q, x_{−q} = 0) không hằng thì do liên tục, Var_{x_q} f(·, x_{−q}) > 0 trên một lân cận của x_{−q} = 0, nên τ_q = E_{x_{−q}}[Var_{x_q} f] > 0.
*Witness (Clifford transport).* Lấy đường ngắn nhất 0 = v_0, v_1, …, v_d = q (d ≤ r). Đường ngắn nhất là đường cảm sinh: v_i ~ v_j ⇒ |i − j| ≤ 1 (vì |d(0,v_i) − d(0,v_j)| ≤ 1 qua một cạnh). Đặt x_k = 0 với k ≠ q (mọi RX(x_k) = I), mọi Rot = I trừ các Rot = H̃ := RY(π/2) sau (H̃†ZH̃ = ±X, H̃†XH̃ = ±Z):
- tạo X trên qubit 0: tại readout nếu d = L (cần có readout), ngược lại tại W_{d+1} (d + 1 ≤ L luôn đúng khi d ≤ r); trước đó Z_0 "đỗ" (giao hoán với mọi CZ, L2);
- với j = d, …, 1: W_j = H̃ trên v_{d−j}, và thêm H̃ trên v_{d−j+1} nếu j ≥ 2.
Bất biến (Heisenberg ngược, chứng minh quy nạp theo j): ngay sau E_j†·E_j, O = ±X_{v_{d−j}} ⊗ Π_k Z_k^{α_k} với α_{v_{d−j}} = 0, α_{v_{d−j+1}} = 1 và α_{v_i} = 0 với i > d − j + 1. Lý do: CZ-layer biến X_v ↦ X_v Π_{u∈N(v)} Z_u và giữ nguyên Z; v_{d−j+1} chỉ kề v_{d−j} trong số các carrier trước đó (đường cảm sinh) nên nhận đúng **một** nhân tử Z; H̃ trên v_{d−j} (X→Z) và v_{d−j+1} (Z→X) chuyển carrier; mọi RX ở các lớp > 1 tác dụng lên qubit có x = 0, hoặc lên q đang mang I. Sau E_1: X trên v_{d−1}, Z trên q; W_1 = H̃ trên v_{d−1} cho O = ±Π Z^{β} với β_q = 1 (chuỗi chỉ gồm Z). S_1: RX(x_q)†Z_qRX(x_q) = cos x_q Z_q + sin x_q Y_q (theo quy ước dấu). W_0 = I: ⟨0|Z^β|0⟩ = 1, ⟨0|Y_q Z^{β−e_q}|0⟩ = 0 ⇒ f(x_q, 0) = ±cos x_q. ∎
- Kiểm số (`conj2_witness_and_parity.py` (A)): 168 cặp (đồ thị ngẫu nhiên m ≤ 7, L ≤ 4, có/không readout, q ∈ B(0,r)): max ||f| − |cos x_q|| = 5.6e−16.
- Hệ quả trực tiếp cho E030: algebraic cone dự đoán **đúng tập feature** cho mọi mạch CZ (giải thích 100% phần CZ của kết quả 3 trong E030 README ở mức feature).
- Hệ quả thiết kế: với CZ, "tập feature được dùng" chỉ phụ thuộc (G, L, có readout hay không) qua quả cầu đồ thị; thứ tự cổng vô nghĩa; một lớp CZ ngay trước phép đo Z không readout là lãng phí đúng một bán kính.

## 5. CNOT: cone tuần tự không chặt; cone symplectic (Prop S)
Ký hiệu Pauli bằng bit symplectic (x,z): I=00, X=10, Z=01, Y=11. Liên hợp: CNOT(c,t): x_t ^= x_c, z_c ^= z_t; CZ(a,b): z_a ^= x_b, z_b ^= x_a.
- **Cận trên (proved)** — Thm N với cone tuần tự là hợp lệ (L1).
- **Không chặt (proved bằng phản ví dụ).** m = 3, L = 1, readout Rot, thứ tự thời gian CNOT(2,1) rồi CNOT(0,1). Ngược: R†Z_0R ∈ span{X_0, Y_0, Z_0}; CNOT(0,1): X_0 ↦ X_0X_1, Y_0 ↦ Y_0X_1, Z_0 ↦ Z_0 ⇒ qubit 1 chỉ mang X (z_1 = 0); CNOT(2,1): z_2 ^= z_1 = 0 và X_1 bất biến ⇒ supp O′_1 ⊆ {0,1} ⇒ f không phụ thuộc x_2 với mọi θ, trong khi cone tuần tự = {0,1,2}. Kiểm số: tập feature chính xác {0,1} (`conj2_out_of_sample.log`, `cnot_mixed_orient_L1`). Trong 150 mạch ngẫu nhiên ngoài lưới (hướng CNOT ngẫu nhiên), cone tuần tự sai ở mức feature trong **12** mạch (đều là CNOT hướng hỗn hợp); E030 không phát hiện được vì mọi đồ thị CNOT của E030 có hướng nhất quán dọc thứ tự cổng.
- **Cone symplectic.** Theo dõi các bit (x,z) khả dĩ (bảng chuyển §6) thay vì chỉ support. Tập feature của nó khớp tập feature chính xác ở 150/150 mạch ngẫu nhiên và mọi mạch E030 (chiều cần: proved, là hệ quả của Thm T; chiều đủ: conjecture). Bản "may-analysis" rẻ hơn (chỉ cờ can_x/can_z mỗi qubit, bỏ tương quan giữa các qubit) vẫn là cận trên hợp lệ nhưng không chặt: trên 200 mạch CNOT ngẫu nhiên khác (m ≤ 6, L ≤ 3), may-cone = tập feature của coarse path ở 188/200, cone tuần tự E030 chỉ 171/200 (`conj2_witness_and_parity.log` (C); so sánh này giữa các tiêu chuẩn, không mô phỏng lại).

## 6. Mức từng ANOVA term: parity lemma và tiêu chuẩn path-signature
**Pauli path.** Khai triển mọi toán tử trong cơ sở chuỗi Pauli. Lớp Clifford (CZ/CNOT) hoán vị chuỗi (có dấu). Lớp Rot là tích tensor các ma trận 4×4 diag(1, SO(3)) theo qubit ⇒ phần tử chuyển P → P′ bằng 0 nếu đúng một trong P_q, P′_q là I. Encoding RX(x_q): I ↦ I, X ↦ X, (Y, Z) ↦ quay góc x_q trong mặt phẳng (Y, Z). Do đó f(x) = Σ_γ w_γ(θ) Π_q h_{γ,q}(x_q), với h_{γ,q} = tích của n_q(γ) hàm điều hoà bậc nhất (cos x_q hoặc ±sin x_q), n_q(γ) = số lớp l mà γ mang Y hoặc Z trên q tại encoding l.

**Lem P (parity, proved).** h_{γ,q} chỉ chứa tần số trong {−n_q, −n_q + 2, …, n_q}; mọi tần số cùng tính chẵn lẻ với n_q. Vì đóng góp của γ có dạng tích, thành phần ANOVA (độ đo đều) của nó theo S là Π_{q∈S}(h_{γ,q} − E h_{γ,q}) · Π_{q∉S} E h_{γ,q}. Vậy γ đóng góp vào f_S chỉ khi n_q ≥ 1 ∀q∈S và n_q chẵn ∀q∉S (n_q lẻ ⇒ E h_{γ,q} = 0). ∎

**Coarse path (siêu tập của mọi path có trọng số ≠ 0).** Trạng thái mỗi qubit = loại symplectic (x,z); quy tắc ngược: readout Rot: non-I → bất kỳ non-I; Z_0 giữ nguyên nếu không readout; CZ/CNOT: bảng §5 (chính xác); Rot rồi RX: I → I, non-I → X (n_q không đổi) | Y hoặc Z (n_q += 1). Ghi lại chữ ký (p, a) = (n_q mod 2, 1[n_q ≥ 1]) cho mọi q. W_0 và ⟨0|·|0⟩ không ràng buộc thêm.

**Thm T (proved).** Nếu không có coarse path nào với a_q = 1 ∀q∈S và p_q = 0 ∀q∉S thì f_S ≡ 0 với mọi θ (độ đo đều). Hệ quả: cận bậc tinh hơn |ω_q| ≤ max_γ n_q(γ). ∎ (Thuật toán: BFS trên tập trạng thái hữu hạn, `conj2_pauli_path.py::path_signatures`; ≤ 4^m·4^m trạng thái.)

**Conj T\* (conjecture, numerically supported).** Với θ generic, f_S ≢ 0 ⇔ tồn tại coarse path như trên.
- Bằng chứng: tập term khác 0 chính xác = tập dự đoán trong **2280/2280** mạch E030 (kể cả 10 mạch ring-4 mà algebraic cone sai: 2270/2280), **150/150** mạch ngẫu nhiên ngoài lưới (m ≤ 6, L ≤ 3, đồ thị/thứ tự/hướng ngẫu nhiên, CZ/CNOT, 3 bộ tham số mỗi mạch; không mạch nào có support phụ thuộc seed — khớp dichotomy L4), **15/15** mạch chọn tay (ring-6, ladder 2×3, K_{2,3}, CNOT hướng hỗn hợp/xen kẽ) và **6/6** đồ thị §7.
- Gap: (a) hai path khác nhau cùng chữ ký có thể triệt tiêu đồng nhất (L-037 App. E.5 có ví dụ triệt tiêu kiểu này với iSWAP-star; với CZ/CNOT chưa thấy); (b) thiếu cấu trúc witness tổng quát cho từng S (Thm C chỉ dựng witness cho từng feature). Hướng chứng minh: mở rộng Clifford transport với nhiều carrier, rồi dùng L4.

## 7. Cơ chế ngoại lệ ring-4 (CZ, L = 2, readout) và tổng quát hoá
**Cơ chế (proved qua Lem P).** Ring 0–1–2–3–0, q = 2, d(0,2) = 2 = r ⇒ x_2 chỉ vào ở lớp 1 (C_2 = N[0] = {0,1,3}), n_2 = 1. Để Z_2 xuất hiện sau E_1 (ngược) cần **số lẻ** qubit trong {1,3} mang loại X/Y (N-type) tại đầu vào E_1 (mỗi CZ_{b2} với b mang X/Y thêm một Z_2; hai nhân tử triệt tiêu). Giả sử đúng một trong hai, chẳng hạn 1 là N-type, 3 là Z-type. Có hai khả năng cho qubit 0:
- 0 là N-type: CZ_{03} nhân thêm Z_3 ⇒ qubit 3 thành **I** ở lớp 1. Nhưng 3 đã nhận đúng một nhân tử điều hoà bậc nhất của x_3 ở lớp 2 (nó là Z-type sau encoding lớp 2 ⇒ n_3 tăng 1) và không thể nhận thêm ⇒ n_3 = 1 lẻ ⇒ mọi đóng góp đều có ω_3 lẻ ⇒ term phải chứa 3.
- 0 là Z-type: CZ_{01} (1 là N-type) nhân thêm Z_0 ⇒ qubit 0 thành I ở lớp 1, trong khi n_0 = 1 từ lớp 2 ⇒ ω_0 lẻ ⇒ term phải chứa 0.
(Đối xứng khi đổi vai 1 ↔ 3.) Vậy mọi path mang x_2 đều "dán nhãn" một tần số lẻ trên x_0, x_1 hoặc x_3: **main effect {2} ≡ 0 với mọi θ**, còn các interaction {0,2}, {2,3}, {1,2}, … không bị cấm (và khác 0 trong E030). Đây chính là "hai đường lan truyền 2→1→0 và 2→3→0" mà E030 phỏng đoán, nhưng cơ chế là **chẵn lẻ tần số** (đại số CZ trên chu trình chẵn), không phải triệt tiêu biên độ giữa hai đường.

**Prop P2 (L = 2, CZ, readout; proved chiều triệt tiêu).** Cho d(0,q) = 2, M := N(0) ∩ N(q). Main effect {q} ≢ 0 chỉ khi tồn tại T ⊆ N[0] (tập qubit N-type tại đầu vào E_1) với (a) |T ∩ M| lẻ và (b) mọi v ∈ N[0] ∖ T có |N(v) ∩ T| chẵn. Nếu hệ GF(2) này vô nghiệm thì f_{{q}} ≡ 0 với mọi θ.
*Chứng minh.* Cần n_q = 1 và n_v chẵn ∀v ≠ q. Nếu readout cho Z_0 (x_0 = 0) thì E_2 không mở rộng, q không bao giờ nhận Z ⇒ n_q = 0; vậy x_0 = 1, sau E_2 mọi v ∈ N(0) mang Z và 0 mang X/Y. Ở lớp 2 mỗi v ∈ N[0] chọn X (đếm 0, N-type), Y (đếm 1, N-type) hoặc Z (đếm 1, Z-type). E_1: z_q = |T ∩ M| mod 2 ⇒ (a). Qubit N-type vẫn non-I sau E_1 nên sửa được tính chẵn lẻ ở lớp 1; qubit Z-type v (đếm 1) cần non-I sau E_1 để nhận thêm một đếm, tức số láng giềng N-type chẵn ⇒ (b) (láng giềng ngoài N[0] mang I trước E_1). Qubit khác ở khoảng cách 2 chọn X nếu non-I. Theo Thm T, vô nghiệm ⇒ f_{{q}} ≡ 0. ∎

**Cor P2′ (proved).** Nếu N(0) là tập độc lập thì hệ vô nghiệm ⇔ N(0) ⊆ N(q) và |N(0)| chẵn. Do đó (N(0) độc lập, N(0) ⊆ N(q), |N(0)| chẵn) ⇒ main effect của q ≡ 0. *Chứng minh:* nếu 0 ∈ T thì (b) với v ∈ N(0)∖T cho |{0}| chẵn — vô lý, nên T ⊇ N(0) và |T ∩ M| = |M|; nếu 0 ∉ T thì (b) tại 0 cho |T ∩ N(0)| chẵn, còn (b) tại v ∈ N(0)∖T tự thoả. Vậy có nghiệm ⇔ |M| lẻ hoặc (M ≠ N(0)): chọn T = {m₁, u} với m₁ ∈ M, u ∈ N(0)∖M. ∎
- Ring-4: N(0) = {1,3} độc lập, ⊆ N(2), chẵn ⇒ ngoại lệ E030 (proved).
- Dự đoán mới đã kiểm bằng ANOVA chính xác (`conj2_witness_and_parity.log` (B)): K_{2,4} (0,1 | 2..5): main effect {1} ≡ 0 ✔; K_{3,2} (0,1,2 | 3,4): {1}, {2} và cả {1,2} ≡ 0 ✔; ring-4 + pendant 2–4: {2} ≡ 0 ✔; ladder 2×3 (`conj2_out_of_sample.log`): {4}, {2,4}, {1,2,4} ≡ 0 ✔. Phản dự đoán (không triệt tiêu, đúng như hệ GF(2)): K_{2,3} (|N(0)| = 3 lẻ), diamond = ring-4 + dây cung 1–3 (N(0) không độc lập; nghiệm T = {0,1}), ring-5, ring-6.
- Trên 401 cặp (đồ thị ngẫu nhiên m ≤ 7, q ở khoảng cách 2): hệ GF(2) ≡ tiêu chuẩn path (401/401), 23 main effect triệt tiêu cấu trúc; Cor P2′ áp dụng cho 183 cặp và khớp 183/183.

**Khi nào genericity mức term thất bại (tổng quát hoá, mức độ chắc chắn khác nhau).**
1. (proved, Thm T) Mọi thất bại có thể được **chứng nhận** bằng vật cản chữ ký chẵn lẻ: không có coarse path với n_q lẻ đúng trên tập cho phép. Đây là điều kiện tổ hợp, tính được không cần mô phỏng.
2. (conjecture T*) Đó là **cơ chế duy nhất** với CZ/CNOT.
3. (proved cho L = 2; numerically supported nói chung) Vật cản xuất hiện ở **biên** của cone: feature q ở khoảng cách đúng r chỉ được encoding một lần, các qubit trung gian bị buộc về I ở lớp 1 sau khi đã mang một nhân tử điều hoà lẻ. Khi tăng L thêm 1 (q vào trong cone) vật cản biến mất trong mọi trường hợp đã kiểm (ring-4 L=3, K_{2,3} L=3 không readout: đủ 15/15, 31/31 term) — chưa chứng minh.
4. Các term bị cấm không chỉ là main effect: ladder ({2,4}, {1,2,4}), K_{3,2} ({1,2}). Tỉ lệ: 16/150 mạch ngẫu nhiên có ít nhất một term trong cone bị triệt tiêu cấu trúc.

## 8. Đã biết vs mới (theo các deep read trong registry)
- **Đã biết.** Chiều cần (light-cone; support không mở rộng qua cổng giao hoán): dân gian + L-037 (1 vòng: support ⊆ {n} ∪ N(n), Lemma 2 "entangler đặt ngay trước readout không tác dụng" — chính là trường hợp "không readout" của algebraic cone). Không entanglement ⇒ hàm tách: L-031. Kỹ thuật genericity bằng đa thức lượng giác nửa góc + một witness: L-037 Cor.1/App. D.6. Có tồn tại triệt tiêu cấu trúc với một số họ cổng (iSWAP-star): L-037 App. E.5. Mệnh đề "per-qubit encoding ⇒ additive" của L-038 đã bị phản bác (L-031, L-037; ghi chú L-038 §5). Liên hợp phức/parity cho mạch có khối thực: L-030 (dùng ở `PROOF_F009_parity.md`).
- **Có thể mới (novel-as-far-as-searched; chưa đọc toàn văn L-035 và arXiv:2604.04292 `[UNVERIFIED]`, có thể chồng lấn phần "tính support theo mạch").** (1) Thm C: đặc trưng chính xác tập feature cho re-uploading **L lớp** với CZ (B_G(0,r), hầu hết θ) bằng witness Clifford transport — L-037 tự nhận không mở rộng sang L > 1 (App. F). (2) Lem P + Thm T: tiêu chuẩn **ở mức ANOVA term theo tập feature** (không chỉ vector tần số), dựa trên chẵn lẻ của số lần encoding mang Y/Z; Conj T* khớp mọi mạch đã kiểm. (3) Cơ chế và đặc trưng GF(2) của thất bại genericity mức term (Prop P2, Cor P2′) với dự đoán mới đã xác nhận. (4) Với CNOT, cone tuần tự (order-aware) không chặt; cần cone symplectic.
- **Không mới về kỹ thuật**: support propagation, Pauli path expansion, analyticity đều là công cụ chuẩn; đóng góp nằm ở phát biểu/đặc trưng chính xác cho thiết lập tabular mỗi feature một qubit và hệ quả thiết kế.

## 9. Giới hạn và việc tiếp theo
- Chỉ encoding RX, Rot tổng quát, CZ/CNOT, quan sát Z_0, độ đo đều (độc lập). Thm N/Thm C không cần độ đo đều; Lem P/Thm T dùng độ đo đều (ANOVA = nhóm Fourier theo support).
- "Generic ≠ học được": Thm C chỉ nói ≠ 0, không nói lớn; E030 cho thấy term trong cone có thể ~1e−13 (H-S03).
- Đề xuất cho phiên chính (không tự sửa ngoài `theory/`): cập nhật mục Conj-2 trong `THEORY_NOTES.md` theo bảng §0; nếu muốn đưa các script này vào registry thí nghiệm, đăng ký như E0xx (không dùng dữ liệu).
- Việc mở: chứng minh Conj T* (ít nhất cho CZ, L = 2); chứng minh tính chặt của cone symplectic cho CNOT; mở rộng sang quan sát Σ_j Z_j và encoding lặp; đọc toàn văn L-035 + arXiv:2604.04292 trước khi claim novelty.
