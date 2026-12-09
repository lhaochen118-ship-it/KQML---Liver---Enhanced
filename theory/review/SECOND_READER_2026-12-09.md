# SECOND READER 2026-12-09 (X-2) — đọc lại độc lập REVIEW §3 (Conj T\*, P2 ngược, tính chặt cone symplectic) + stress test Thm C / Conj T\*

| | |
|---|---|
| Vai trò | người đọc thứ hai, đối kháng; không sửa file có sẵn, không chạy git |
| Đầu vào | `AGENTS.md`, `theory/THEORY_NOTES.md`, `theory/CONJ2_MULTILAYER.md`, `theory/review/REVIEW_2026-12-09.md` (§3), H-P04/05/06, row X-2 |
| Code | `theory/review/second_reader/`: `sr_engine.py` (engine **chính xác mod p** + float; dùng lại `rlib.path_signatures/path_terms/anova/bfs_dist/seq_cone`), `sr_validate.py`, `sr_tstar.py`, `sr_thmC.py`, `sr_post.py`, `sr_p2_noW0.py`, `sr_timing.py`; log `*.log`, kết quả từng cấu hình `tstar_results.jsonl` (1470 dòng), `thmC_results.jsonl` (840 dòng) |
| Compute | ≈ 10 150 CPU-s (T\*) + 290 (Thm C) + nhỏ ⇒ ≈ 3 CPU-giờ, ≤ 2 process |
| Dữ liệu | không dùng dữ liệu (chỉ mô phỏng mạch) |

## 0. Verdict

| Phát biểu | Verdict |
|---|---|
| Thm T (chiều cần, mức term, kể cả S = ∅) | **proved** (đọc lại); đúng với **mọi** giá trị cổng 1-qubit (buộc nhau, họ hạn chế, cổng cố định, slot bị bỏ). 0 vi phạm / 1470 cấu hình (chứng nhận chính xác) |
| Conj T\* (REVIEW §3) | **proved with stated assumptions (A1)–(A6)** (§2). Lập luận §3 đúng từng bước; chỉ cần nêu tường minh: W_l ngay sau *mỗi* lớp encoding, tham số không chia sẻ, ảnh của tham số hoá = SU(2), độ đo tham số tuyệt đối liên tục, ANOVA theo độ đo đều. 1073/1073 cấu hình in-scope khớp chính xác (kể cả mean term) |
| Hệ quả (iii): cận bậc max n_q đạt được | **proved** (cùng giả thiết); 1073/1073 |
| Hệ quả (ii): tính chặt cone symplectic (mức feature) | **proved**, và **không cần W_0** (đổi b_1 thành Z trên mọi qubit non-I biến path naive thành path thoả điều kiện cuối, n_q chỉ tăng) — 1073/1073; không W_0: cone naive = tập feature chính xác 451/451 |
| Hệ quả (i): P2 "⇔", Cor P2′ "⇔" | **proved khi có W_0** (102/102, Cor P2′ 72/72). **Refuted khi không có W_0** — tức sai trong chính "thiết lập" của §3 (cho phép bỏ W_0 + điều kiện cuối): 709/1378 cặp (đồ thị ≤ 6 đỉnh, gốc, q) có hệ GF(2) giải được nhưng main effect ≡ 0; phản ví dụ nhỏ nhất ở §3.4. Chiều triệt tiêu của P2 vẫn đúng không cần W_0 |
| Thm C | **proved** (đọc lại witness); 600/600 cấu hình mới (ER/cây/lưới/torus, m ≤ 10, L ≤ 4), 2672 cặp feature trong ball đều được chứng nhận chính xác; 0 feature ngoài ball |
| §7.3 "vật cản chỉ ở biên" | **vẫn là conjecture** (numerically supported): 0 zero cấu trúc nằm hẳn trong cone trên 189 cấu hình CZ (1190 zero trong ball) |
| Phạm vi ngoài giả thiết (tham số buộc, RY/RX/RZ·RY, bỏ slot Rot, H cố định, bố cục kiểu KQML) | tiêu chuẩn coarse path **không còn chính xác** (121/397 cấu hình lệch, đều là zero "thừa", không bao giờ vi phạm Thm T). Đây là bằng chứng các giả thiết là cần, không phải phản ví dụ cho định lý |


## 1. Đọc lại REVIEW §3 từng dòng — kết quả
- Bước 1 (khai triển, σ_γ ∈ {±1}): đúng. Liên hợp Clifford của Pauli Hermitian cho ±Pauli (kể cả iSWAP); hệ số RX ∈ {1, cos, ±sin}.
- Bước 2 (đơn ánh): đúng, **với điều kiện ẩn**: mỗi RX phải kẹp giữa hai slot rotation (W_l sau nó; W_{l−1}, W_0 hoặc điều kiện cuối trước nó). "Rot ở mọi lớp" của review bao hàm điều này nhưng nên viết ra; bỏ một slot thì T\* sai thật (O7: 22/46 lệch, phản ví dụ m = 4, L = 2 trong `tstar_summary.log`).
- Bước 3 (độc lập tuyến tính qua Schur/Peter–Weyl + toàn ánh + tích tensor trên khối biến rời nhau): đúng. Chỉ cần ảnh của tham số hoá là SU(2); "độc lập" nghĩa là không slot nào chia sẻ tham số. Với buộc theo lớp/toàn cục T\* sai thật (O2: m = 5, L = 2, term {1,4}; O3: m = 6, L = 2, term {1,3}); với buộc theo qubit trong cùng lớp (O1) không tìm thấy lệch (41/41) — **không** suy ra là đúng.
- Bước 4: đúng.
- Bước 5 (witness toàn cos, [cos^n]^∧(n) = 2^{−n}, [cos^n]^∧(0) = C(n,n/2)2^{−n}): đúng; cũng đúng cho S = ∅ và cho phần "bậc đạt được".
- Bước 6 / L4 (giải tích ⇒ tập không điểm đóng, độ đo 0; giao hữu hạn): đúng. Độ đo tham số phải tuyệt đối liên tục; điểm khởi tạo nguyên tử (θ = 0, góc Clifford) không được bảo đảm.
- Hệ quả (i): **lỗi phạm vi**. Hệ GF(2) của P2 được rút ra với giả định "W_0 không ràng buộc thêm". Trong thiết lập §3 (cho phép không có W_0 + điều kiện cuối) P2 "⇔" sai — xem §3.4. Phải phát biểu P2/Cor P2′ "⇔" **có W_0**.
- Hệ quả (ii): đúng, và mạnh hơn review nói: không cần W_0 ở mức feature (lập luận ở bảng §0).
- Hệ quả (iv) "Thm C là trường hợp riêng": chỉ trong thiết lập của T\*. Witness của Thm C chỉ dùng I và RY(π/2) tại các slot độc lập ⇒ chứng minh Thm C áp dụng nguyên văn cho họ **chỉ RY** (khối RY: 100/100). Thm C thực ra rộng hơn T\*.
- Giả thiết (c) Clifford: cần cho Bước 2 (path không phân nhánh qua entangler). Không kiểm cổng 2-qubit có tham số (IsingZZ(w) thật của QAOAEmbedding) — ngoài phạm vi.
## 2. Chứng minh sạch của Conj T\* (với mọi giả thiết tường minh)

### 2.1 Giả thiết
- **(A1) Mạch.** m qubit, trạng thái đầu |0^m⟩. Thứ tự thời gian: [W_0]; với l = 1..L: S_l(x) = ⊗_q RX(x_q), rồi W_l = ⊗_q V(θ_{l,q}), rồi E_l = tích hữu hạn các cổng **Clifford 2-qubit** (loại, cạnh, hướng, thứ tự tuỳ ý; có thể khác nhau giữa các lớp; lớp rỗng được phép); rồi [R = ⊗_q V(θ_{L+1,q})] (readout, tuỳ chọn). Quan sát là một chuỗi Pauli P ≠ I^{⊗m}. f_θ(x) = ⟨0^m|U(x,θ)†PU(x,θ)|0^m⟩. **Mỗi lớp encoding phải có ngay sau nó một lớp rotation đầy đủ W_l** (l = 1..L).
- **(A2) Họ rotation.** Mỗi *slot* s = (lớp, qubit) (W_0 nếu có, W_1..W_L, R nếu có) có tham số riêng θ_s ∈ ℝ³, **không chia sẻ** giữa các slot, V(θ_s) = RZ(c)RY(b)RZ(a). Chứng minh chỉ dùng: V là giải tích thực và **ảnh của V là toàn bộ SU(2)** (bất kỳ tham số hoá nào như vậy đều được).
- **(A3) Độ đo tham số.** Mọi độ đo xác suất trên ℝ^{3|𝒮|} tuyệt đối liên tục theo Lebesgue (đều trên [0,2π)^{3|𝒮|}, Gauss, …). Kết luận là "ngoài một tập đóng, độ đo Lebesgue 0" — **không** áp dụng cho khởi tạo nguyên tử (θ = 0, góc Clifford, tham số buộc nhau).
- **(A4) Độ đo đầu vào / ANOVA.** ANOVA theo độ đo tích **đều trên [0,2π)^m**; khi đó f_S = Σ_{supp ω = S} c_ω e^{iω·x} (S = ∅ ↔ hằng số c_0). (Review `r_measure.py`: dưới U[0,π]^m, U[−1,1]^m các zero cấu trúc biến mất.)
- **(A5) Trạng thái đầu / W_0.** Có W_0; nếu không có W_0 thì định nghĩa coarse path phải kèm **điều kiện cuối** b_1 ∈ {I,Z}^m (dưới đây).
- **(A6) Encoding.** Feature x_q đi vào đúng qua RX(x_q) trên qubit q, một lần mỗi lớp (pre-layer tách theo feature).

### 2.2 Coarse path (định nghĩa chính xác; trùng `rlib.path_signatures`)
Mã hoá chuỗi Pauli theo từng qubit. Ngược thời gian: a_{L} := E_L†·s·E_L (bỏ dấu), với s = P nếu không có readout, và s là **bất kỳ** chuỗi có s_q ≠ I ⇔ P_q ≠ I nếu có readout. Với l = L, …, 1: chọn b_l với (b_l)_q = I nếu (a_l)_q = I, và (b_l)_q ∈ {X, Y, Z} tuỳ ý nếu (a_l)_q ≠ I; nếu l ≥ 2 đặt a_{l−1} := E_{l−1}†·b_l·E_{l−1}. Đếm n_q := #{l : (b_l)_q ∈ {Y, Z}}. Không có W_0: chỉ giữ các path có b_1 ∈ {I,Z}^m. (b_l là chuỗi Pauli *sau* RX của lớp l theo chiều Heisenberg ngược, tức đầu vào của E_{l−1}.)

### 2.3 Định lý
**Định lý T\* (đặc trưng chính xác support ANOVA generic).** Dưới (A1)–(A6), tồn tại tập đóng 𝒵 có độ đo Lebesgue 0 sao cho với mọi θ ∉ 𝒵 và **mọi** S ⊆ {0,…,m−1} (kể cả S = ∅):
f_{θ,S} ≢ 0 ⇔ ∃ coarse path với n_q ≥ 1 ∀q ∈ S và n_q chẵn ∀q ∉ S.
Hơn nữa, với θ ∉ 𝒵 và mọi q: max{|ω_q| : c_ω(θ) ≠ 0} = max_{coarse path} n_q.

### 2.4 Chứng minh
*Bước 0 (ký hiệu).* Với V ∈ SU(2), P ∈ {X,Y,Z}: V†PV = Σ_{Q∈{X,Y,Z}} R_{PQ}(V) Q với R(V) = Ad(V) ∈ SO(3) (R_{PQ} = ½Tr(Q V†PV)); V†IV = I. Tức "ma trận chuyển" của một slot là 1 ⊕ Ad(V): I → I, và non-I → non-I.
RX(x)†·RX(x): I ↦ I, X ↦ X, Y ↦ cos x·Y − sin x·Z, Z ↦ cos x·Z + sin x·Y. Mọi cổng Clifford C: C†QC = ±Q′ (Q′ Pauli, dấu thực vì Hermitian).

*Bước 1 (khai triển path chính xác).* Khai triển Heisenberg ngược O ↦ C†OC qua từng lớp trong cơ sở chuỗi Pauli. Một *path chính xác* γ là dãy mọi chuỗi trung gian; nó đóng góp
  σ_γ · Φ_γ(θ) · Π_q h_{γ,q}(x_q),
σ_γ ∈ {±1} (dấu Clifford), Φ_γ(θ) = Π_{s ∈ slots} R^{(s)}_{in(s), out(s)}(θ_s) (với R_{II} := 1), h_{γ,q} = tích theo l của hệ số RX ∈ {1, cos x_q, ±sin x_q} trên qubit q, và hệ số cuối ⟨0|Q_final|0⟩ ∈ {0, 1} (= 1 ⇔ Q_final ∈ {I,Z}^m). Chỉ giữ các path có trọng số không đồng nhất 0. Do đó
  c_ω(θ) = Σ_γ σ_γ a_{γ,ω} Φ_γ(θ),   a_{γ,ω} := Π_q ĥ_{γ,q}(ω_q).   (★)
**[Kiểm]** đúng; chỉ dùng (A1), (A6).

*Bước 2 (đơn ánh γ ↦ nhãn).* Gọi t(γ) = bộ nhãn (in, out) của mọi slot. Khẳng định: t là đơn ánh trên các path có trọng số ≠ 0. Mọi chuỗi trong γ hoặc là nhãn của một slot, hoặc là ảnh Clifford (song ánh, tất định) của một nhãn, hoặc là đầu ra RX nằm giữa out của W_l và (tiền ảnh Clifford của) in của slot kế tiếp theo chiều ngược — W_{l−1} (l ≥ 2) hay W_0 (l = 1). Bước RX trên mỗi qubit được xác định hoàn toàn bởi hai đầu (I→I, X→X, Y→Y, Y→Z, Z→Z, Z→Y là sáu chuyển khác nhau). Không có W_0: đầu ra RX cuối Q phải ∈ {I,Z}^m với supp Q = supp(out W_1), nên Q bị xác định. **[Kiểm]** đúng. **Điều kiện ẩn cần nêu:** bước này cần *mỗi* RX được kẹp giữa hai slot rotation (W_l sau, và W_{l−1}/W_0/điều kiện cuối trước). Nếu bỏ một W_l (l ≥ 1), hai path khác nhau có thể có cùng t — và numerics cho thấy T\* sai thật (khối O7, §3.3).

*Bước 3 (độc lập tuyến tính).* {1} ∪ {R_{PQ}}_{P,Q∈{X,Y,Z}} là matrix coefficients của biểu diễn tầm thường và biểu diễn spin-1 (bất khả quy, không tương đương) của SU(2) trong cơ sở trực chuẩn ⇒ trực giao trong L²(SU(2), Haar) (Schur) ⇒ độc lập tuyến tính như hàm trên SU(2). Vì V: ℝ³ → SU(2) toàn ánh, một tổ hợp tuyến tính triệt tiêu trên ℝ³ thì triệt tiêu trên SU(2) ⇒ vẫn độc lập như hàm của θ_s. Tích tensor của các họ độc lập tuyến tính trên các khối biến **rời nhau** là độc lập tuyến tính ⇒ {Φ_t}_t (t chạy trên các bộ nhãn khác nhau) độc lập tuyến tính. **[Kiểm]** đúng. Đây là chỗ duy nhất dùng (A2); với tham số buộc nhau (cùng θ ở hai slot) Φ_t là tích các hàm *cùng biến* và có quan hệ tuyến tính (vd. Σ_Q R_{PQ}R_{P′Q} = δ_{PP′}) ⇒ lập luận sụp đổ, và numerics cho thấy kết luận sai thật (O1–O3).

*Bước 4.* Từ (★) và Bước 2–3: c_ω ≡ 0 (như hàm của θ) ⇔ a_{γ,ω} = 0 với mọi γ. **[Kiểm]** đúng (hệ số của một tổ hợp tuyến tính các hàm độc lập tuyến tính).

*Bước 5 (witness "toàn cos").* Cho coarse path (b_L, …, b_1). Hiện thực bằng path chính xác: readout xuất s; slot W_l xuất đúng b_l; RX giữ nguyên Pauli (X→X hệ số 1; Y→Y, Z→Z hệ số cos x_q); W_0 (nếu có) xuất Z trên mọi qubit non-I của b_1 (R_{P,Z} ≢ 0); không có W_0 thì b_1 ∈ {I,Z}^m nên ⟨0|b_1|0⟩ = 1. Mọi R_{PQ} với P,Q ≠ I là hàm ≢ 0 (Bước 3), Φ_γ ≢ 0. Khi đó h_{γ,q} = cos^{n_q} x_q. Đặt ω_q = n_q (q ∈ S), ω_q = 0 (q ∉ S): [cos^n]^∧(n) = 2^{−n} ≠ 0, [cos^n]^∧(0) = C(n, n/2) 2^{−n} ≠ 0 khi n chẵn ⇒ a_{γ,ω} ≠ 0 ⇒ (Bước 4) c_ω ≢ 0, supp ω = S. **[Kiểm]** đúng; cũng đúng cho S = ∅ (ω = 0) và cho ω_q = n_q với mọi q (cho phần "bậc đạt được").

*Bước 6 (generic).* c_ω(θ) là đa thức lượng giác theo nửa góc ⇒ giải tích thực; c_ω ≢ 0 ⇒ {c_ω = 0} đóng, không có điểm trong, độ đo 0. Lấy 𝒵 = hợp hữu hạn các tập không điểm của các c_ω được chọn ở Bước 5 (một ω cho mỗi S thoả tiêu chuẩn, và một ω cho mỗi q với ω_q = max n_q). Với θ ∉ 𝒵: Var f_{θ,S} ≥ |c_ω(θ)|² > 0. **[Kiểm]** đúng.

*Chiều "⇒" (Thm T).* Mỗi path chính xác có trọng số ≠ 0 chiếu xuống một coarse path với cùng n_q (b_l = chuỗi sau RX; Y↔Z đều đếm 1; không có W_0 thì Q_final = b_1 ∈ {I,Z}^m). Lem P: ĥ_{γ,q}(ω_q) ≠ 0 ⇒ |ω_q| ≤ n_q và ω_q ≡ n_q (mod 2). Với supp ω = S cần n_q ≥ 1 (q ∈ S) và n_q chẵn (q ∉ S, ω_q = 0). Chiều này **đúng với mọi θ và mọi giá trị của các cổng 1-qubit** (kể cả buộc nhau, họ hạn chế, cổng cố định, slot bị bỏ). ∎

## 3. Bằng chứng số
### 3.1 Phương pháp và logic dung sai (không dùng ngưỡng float để quyết định)
- **Chứng nhận khác 0 chính xác.** Rot = ma trận nguyên Gauss aI − i(bX + cY + dZ) (điểm hữu tỉ của SU(2), hệ số tỉ lệ triệt tiêu trong ⟨0|U^{−1}PU|0⟩); RX(x) = ½[[u+u^{−1}, −(u−u^{−1})],[−(u−u^{−1}), u+u^{−1}]], u = e^{ix/2} ⇒ f là đa thức Laurent theo u² với hệ số c_ω ∈ ℚ(i). Rút gọn mod p (p ≡ 1 mod 1260, p ≈ 2^30, có √−1 và căn đơn vị bậc 2N), tính trên lưới u = η^k và DFT trên F_p. c_ω mod p ≠ 0 ⇒ c_ω ≠ 0 (đồng cấu vành; p không chia mẫu số — được kiểm). Support generic (cận dưới) = hợp trên các điểm hữu tỉ.
- **Zero:** term bị coarse path cấm là zero đã chứng minh (Thm T); số chỉ kiểm nhất quán. Term được dự đoán ≠ 0 mà ≡ 0 mod p ở 2 điểm ⇒ leo thang 5 điểm (5 số nguyên tố); xác suất zero giả ≲ deg/p ≈ 1e−7 mỗi điểm. In-scope: **0 lần leo thang** cần thiết.
- **Float** (cùng điểm chuẩn hoá, FFT + `rlib.anova`) chỉ để báo độ lớn. Kết quả: quy tắc E030 "rel. var > 1e−22" trùng quyết định chính xác ở **1470/1470** cấu hình; zero chính xác lớn nhất 2.5e−29, term khác 0 nhỏ nhất 3.0e−19 (OUT) / 3.0e−17 (IN). Vậy ở m ≤ 7 không có artefact ngưỡng; các "mismatch ~1e−22" của review (m = 6–7, đồ thị dày) là đúng loại rủi ro mà chứng nhận mod p loại bỏ.
- **Kiểm engine** (`sr_validate.log`): float engine vs `rlib.evaluate` 2.3e−15; vs ma trận dense (14 cổng, gồm Clifford không đơn thức) 1.8e−15; bảng CZ/CNOT = luật symplectic của rlib; mod p = float 40/40; tái lập ring-4 {2} ≡ 0, phản ví dụ không-W_0 m = 2 và phản ví dụ Prop S.

### 3.2 Conj T\* — 1470 cấu hình (`tstar_summary.log`)
Cổng: CZ, CNOT, CY, SWAP, iSWAP, iSWAP†, ZZ(π/2), DCNOT, CZ·SWAP, (S⊗I)CZ, và 4 Clifford không đơn thức có H; m ≤ 8, L ≤ 4; W_0 ±, readout ±.

| Khối | n | Thm T | T\* chính xác | feature | bậc |
|---|---|---|---|---|---|
| B1 đồ thị kiểu P2 (N(0) độc lập chẵn/lẻ, phụ thuộc, đóng một phần) | 174 | 174 | 174 | 174 | 174 |
| B2 đồ thị đối xứng (ring, wheel, K_n, K_{2,k}, K_{3,3/4}, prism, octahedron, circulant, ladder, cube …) × CZ/CNOT hướng ra/vào/xen kẽ/cổng đồng nhất/trộn | 244 | 244 | 244 | 244 | 244 |
| B3 CNOT (hướng ngẫu nhiên, ring BasicEntangler, range StronglyEntangling, chain đảo, DCNOT, cặp CNOT lặp) | 197 | 197 | 197 | 197 | 197 |
| B4 tập cổng Clifford trộn, đồ thị khác mỗi lớp | 212 | 212 | 212 | 212 | 212 |
| B5 quan sát X/Y, trọng số 1–3 và m, mean term | 146 | 146 | 146 | 146 | 146 |
| B6 suy biến (lớp rỗng, chỉ SWAP, chỉ iSWAP, không liên thông, cổng lặp, 1 cạnh sâu) | 100 | 100 | 100 | 100 | 100 |
| **Tổng IN** | **1073** | **1073** | **1073** | **1073** | **1073** |
| O1 buộc theo qubit | 41 | 41 | 41 | 41 | 41 |
| O2 buộc theo lớp | 44 | 44 | 43 | 44 | 44 |
| O3 một Rot toàn cục | 43 | 43 | 42 | 43 | 43 |
| O4 chỉ RY | 41 | 41 | 22 | 41 | 40 |
| O5 chỉ RX | 47 | 47 | 11 | 35 | 32 |
| O6 RZ·RY | 41 | 41 | 38 | 41 | 41 |
| O7 bỏ 30% slot Rot | 46 | 46 | 24 | 39 | 37 |
| O8 H cố định ở 30% slot | 45 | 45 | 15 | 23 | 14 |
| O9 kiểu KQML (RX(x)+ZZ(π/2) ring+RY; RX(x)+RX+CNOT ring) | 49 | 49 | 40 | 45 | 40 |
| **Tổng OUT** | **397** | **397** | **276** | 352 | 332 |

451 cấu hình IN không có W_0: tiêu chuẩn có điều kiện cuối khớp 451/451; tiêu chuẩn naive (không điều kiện cuối) chỉ khớp 253/451 ở mức term (xác nhận phản ví dụ phạm vi của review) nhưng 451/451 ở mức feature.
Phản ví dụ nhỏ nhất ngoài phạm vi (mọi lệch đều là zero generic mà path cho phép): RX-only m = 3, L = 2, W_0 + readout, ZZ(π/2)(1,0) rồi iSWAP†(0,1): main effect {0} ≡ 0; KQML BasicEntangler m = 3, L = 2 (CNOT ring, RX trainable): {0},{2},{0,1},… ≡ 0 và mean ≡ 0. Chi tiết mọi cấu hình trong `tstar_results.jsonl`.

### 3.3 Thm C — 840 cấu hình (`thmC_summary.log`)
| Khối | n | cần (⊆ ball) | đủ (ball ⊆) | ghi chú |
|---|---|---|---|---|
| IN (Rot đầy đủ độc lập; ER 194, cây 209, lưới/torus/lưới chéo 197; m 4–10; L 1–4; gốc ngẫu nhiên) | 600 | 600 | 600 | 2672 cặp feature trong ball, 0 leo thang; min τ_q/Var trong ball 3.4e−8 (trung vị 6.7e−2); |τ_q| ngoài ball ≤ 1.4e−31 |
| RY-only (mở rộng, chứng minh áp dụng nguyên văn) | 100 | 100 | 100 | min τ_q/Var 8.7e−10 |
| RX-only (đối chứng) | 40 | 40 | 40 | không lệch (dự đoán của tôi là sẽ lệch — sai; chưa giải thích, không claim) |
| buộc theo qubit (đối chứng) | 40 | 40 | 40 | không lệch; không claim |
| CNOT (đối chứng, Prop S) | 60 | 37 | 59 | ball sai 23/60, cone tuần tự đúng 46/60, **cone symplectic 60/60** |

### 3.4 Prop P2 (CZ, L = 2, readout, Z_0) — `post_summary.log`, `p2_noW0.log`
- Có W_0: GF(2) giải được ⇔ main effect ≠ 0: **102/102**; Cor P2′ 72/72. Vét cạn đồ thị ≤ 6 đỉnh: hệ GF(2) ≡ tiêu chuẩn path có W_0 ở 1378/1378 cặp.
- Không W_0: 62/103 (41 cặp: giải được nhưng ≡ 0; 0 cặp vi phạm chiều triệt tiêu); vét cạn: 709/1378 cặp giải được nhưng bị điều kiện cuối cấm.
- **Phản ví dụ nhỏ nhất (P2 "⇔" không có W_0):** m = 4, sao tâm 3, cạnh {0–3, 1–3, 2–3}, q = 1 (d(0,1) = 2), CZ, L = 2, readout, Z_0. Hệ GF(2) giải được; có W_0: main effect {1} chứng nhận ≠ 0 ở 3/3 điểm hữu tỉ (float rel. var 2.3e−3); không W_0: ≡ 0 mod p ở 3/3 điểm (float 3.0e−33) và bị tiêu chuẩn có điều kiện cuối cấm (zero đã chứng minh qua Thm T).

### 3.5 §7.3
189 cấu hình CZ một đồ thị, Z_0: 1190 zero generic trong ball, **0** zero có mọi feature ở d < r (W_0 có: 123/0; không: 1067/0). Chưa chứng minh.

## 4. Câu chữ đề xuất cho paper
**Theorem (exact generic ANOVA support).** *Consider U(x,θ) = R · Π_{l=L}^{1} [E_l W_l S_l(x)] · W_0 on m qubits, where S_l(x) = ⊗_q R_X(x_q), each E_l is a product of two-qubit Clifford gates, and W_0, W_1, …, W_L and (optionally) R are layers of single-qubit rotations R_Z(c)R_Y(b)R_Z(a), every rotation having its own parameters. Let f_θ(x) = ⟨0^m|U†PU|0^m⟩ for a Pauli string P, and f_{θ,S} its functional-ANOVA component with respect to the uniform product measure on [0,2π)^m. Then for all θ outside a closed Lebesgue-null set, simultaneously for every S ⊆ [m], f_{θ,S} ≢ 0 if and only if some coarse Pauli path has n_q ≥ 1 for all q ∈ S and n_q even for all q ∉ S; moreover the maximal frequency in x_q equals max n_q. If W_0 is omitted, the same holds with coarse paths restricted to those whose final string lies in {I,Z}^{⊗m}.*
**Remark (necessity of assumptions).** *The "only if" direction holds for arbitrary single-qubit gates. The "if" direction fails in general when parameters are shared across layers, when rotations are restricted (R_Y-only, R_X-only, R_Z R_Y), when a rotation layer after an encoding is omitted, or when the inputs are not uniformly distributed (explicit counterexamples in the supplement).*
**Corollary (GF(2) criterion).** *For CZ entanglers on G, L = 2, readout rotations **and an initial rotation layer W_0**, the main effect of q with d(0,q) = 2 is generically nonzero iff the GF(2) system (a)–(b) is solvable. Without W_0 solvability is necessary but not sufficient (4-qubit star counterexample).*
**Corollary (feature level).** *The symplectic cone is the exact generic feature set (with or without W_0); for CZ it equals the graph ball B_G(0,r) (Theorem C, which also holds when every rotation is R_Y-only).*
Không claim: §7.3 (conjecture); bất kỳ zero nào cho dữ liệu thật/KQML như chạy; novelty mức Pauli-path (L-035, L-036; Nemkov et al. `[UNVERIFIED]` về thứ tự ưu tiên). Lập luận Schur/Peter–Weyl là chuẩn; tôi không kiểm tài liệu nào cho mệnh đề T\* đã có sẵn `[UNVERIFIED]`.

## 5. Giới hạn
m ≤ 8 (T\*), ≤ 10 (Thm C); ngoài khối IN chỉ là đối chứng; số học mod p chứng nhận khác 0 tại điểm hữu tỉ, không phải tại θ đều thực (đủ, vì T\* là phát biểu generic theo tính giải tích). Một nửa số cấu hình nặng nhất (m = 7 L = 2, m = 6 L = 3) bị bỏ theo tính chẵn lẻ của cid (vì ngân sách, quyết định trước khi xem kết quả).
