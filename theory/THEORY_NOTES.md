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

### Conj-2 → các mệnh đề (T-THEORY agent, 2026-12-09) — chi tiết + chứng minh: `CONJ2_MULTILAYER.md` §0
Trạng thái dưới đây là "chứng minh đã viết, **chưa review độc lập**" (cần reviewer agent / người đọc trước khi claim):
- Thm N (cần, L lớp, algebraic cone, Heisenberg support): proved*. Cor N1 (CZ: cone = B_G(0,r), r = L có readout / L−1 không): proved*.
- Thm C (CZ, mức tập feature, generic θ: phụ thuộc đúng B_G(0,r); witness Clifford + analyticity): proved*.
- Prop S (CNOT: cone tuần tự của E030 là cận trên không chặt; cần cone symplectic x/z): proved* (phản ví dụ); tính chặt cone symplectic: conjecture.
- Lem P (parity Pauli-path) + Thm T (tiêu chuẩn cần ở mức term): proved*. Conj T* (chiều ngược, generic): conjecture — khớp 2280/2280 (E030) + 150/150 ngoài lưới + 21 chọn tay.
- Prop P2 / Cor P2' (L=2, CZ: tiêu chuẩn GF(2) cho main effect ≡ 0; giải thích ngoại lệ ring-4): proved* (chiều triệt tiêu).
- Novelty (`literature/NOVELTY_CHECK_THEORY_2026-12-09.md`): cận trên ball = **known** (L-037, L-035, L-098); **Thm C** (support đúng bằng ball, generic, L>1) = novel-as-far-as-searched; Lem P = **known** (L-035 Eq.12, L-036); Thm T = partially known (diễn đạt lại cận của L-036 theo ANOVA); Conj T* khớp kết quả thực nghiệm L-036 (203/204 — ngoại lệ của họ là rủi ro cho T*); **Prop P2/Cor P2′** = novel-as-far-as-searched (GF(2) của L-036 là cơ chế đối xứng khác); cone CNOT không chặt = partially known (ngầm trong Pauli propagation). (d) F-009 cơ chế đã biết (L-030, L-035) → audit.

### Prop-1 câu hỏi mở — đã trả lời (F-009, `PROOF_F009_parity.md`)
g = cos φ·E + sin φ·O (proved*); ≤ 14 tham số tự do vs 29 hệ số ⇒ tập link đạt được có độ đo 0 trong trig poly bậc 14 (proved*); chiều đúng 14 (13 cho (E,O)): kiểm bằng mpmath 60 chữ số (không phải interval arithmetic). Phiên chính chạy lại `scripts/f009_parity_check.py`: sai số ≤ 4.8e-15.

## Th3, Th4 (kế hoạch)
Th3: so sánh bậc tự do của PQC (số tham số) với kích thước tập tần số → khi nào hệ số bị ràng buộc mạnh (regularization ngầm). Th4: tăng trưởng tập tần số theo m, số lần re-upload và hệ quả cho chi phí surrogate trong regime n nhỏ.

## Review adversarial độc lập (2026-12-09) — `theory/review/REVIEW_2026-12-09.md`, code `theory/review/*.py` (~2640 mạch, mọi đồ thị liên thông ≤ 6 đỉnh × mọi gốc)
Trạng thái sau review (thay "proved*" ở trên):
- F9.1–F9.3, ≤ 14 tham số / độ đo 0: **proved (reviewed)** — khớp QNode PennyLane 0.42.3 thật. **F9.4** (chiều đúng 14; 13 cho (E,O)): **proved, computer-assisted** (Jacobian hữu tỉ chính xác tại điểm góc Pythagore, hạng 14 ở 6/6 điểm).
- Thm N, Cor N1 (gồm cận bậc — không chặt nói chung: bằng ở 1016/1316 kiểm tra), Thm C, Prop S: **proved (reviewed)**.
- Lem P, Thm T, Prop P2, Cor P2′: **proved (reviewed) với giả định tường minh**: tham số đều trên [0, 2π) (giả định **bản chất**, không phải quy ước — dưới U[0,π] hoặc U[−1,1] các "structural zero" thành khác 0, rel. var 1e−8…4e−3) **và có lớp rotation đầu W₀**. Phản ví dụ phạm vi khi bỏ W₀: m=2, L=1, CZ, readout — path test dự đoán main {1} ≠ 0 nhưng thực tế = 0; sửa bằng điều kiện cuối "Pauli string cuối ∈ {I,Z}^m".
- Bằng chứng "401/401", "183/183" chỉ là **kiểm tra nhất quán** giữa hai test tổ hợp, không phải so với mô phỏng. Mô phỏng vét cạn: P2 khớp 1376/1378 (graph, q); 2 sai lệch là artefact ngưỡng (term thật ~1e−22), không phải phản ví dụ.
- Conj T\* (chiều ngược Thm T), chiều ngược P2, tính chặt cone symplectic: reviewer viết một lập luận ngắn (review §3) — **cần người đọc thứ hai** trước khi gọi là proved; chỉ đúng với SU(2) đầy đủ độc lập ở mọi chỗ + có W₀. Mô phỏng 220/220 (CZ/CNOT/CY/SWAP/iSWAP); với rotation chỉ RY (như KQML) **sai** (70/80).
- §7.3 "obstruction chỉ ở biên cone": 0 phản ví dụ, **chưa chứng minh**.
- Phạm vi áp dụng: các zero mức term **không** chuyển sang dữ liệu kiểu ILPD hay KQML như thực chạy (encoding/tham số không đều, RY-only). Novelty mức Pauli-path cần kiểm thêm literature (vd. Nemkov et al. `[UNVERIFIED]`) trước khi claim.

## Người đọc thứ hai (X-2, 2026-12-09) — `theory/review/SECOND_READER_2026-12-09.md` (quyết định bằng số học chính xác mod p)
- Thm T: **proved** (mọi cổng 1 qubit, kể cả tied/cố định; 0 vi phạm / 1470 cấu hình).
- Conj T\* → **Thm T\* (proved với giả định A1–A6)**: W_l sau mỗi encoding, tham số không chia sẻ, phủ SU(2), θ liên tục, đo đều, có W₀ (hoặc điều kiện cuối {I,Z}^m). 1073/1073 cấu hình đối kháng trong phạm vi khớp; ngoài phạm vi (tied, RY-only, layout kiểu KQML) sai 121/397 ⇒ giả định là cần thiết.
- Tính chặt cone symplectic: **proved** (cả khi không W₀; 451/451).
- P2 / Cor P2′ "⇔": **proved khi có W₀** (102/102, 72/72); **refuted khi không W₀** (709/1378; nhỏ nhất: star 4 qubit, q=1).
- Thm C: **proved** (600/600 cấu hình mới, m ≤ 10, L ≤ 4; cả RY-only 100/100).
- §7.3: vẫn là conjecture. Ngưỡng 1e−22 khớp quyết định chính xác ở 1470/1470.
- Wording cho paper: §4 của báo cáo người đọc thứ hai.
