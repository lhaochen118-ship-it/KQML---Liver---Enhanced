# L-037 — Oh, Im, Kim, Park, Aggarwal, Heidari, Kim, "Fourier-Geometric Circuit Design for Gate and Entanglement Placement in Quantum Neural Networks" (arXiv:2609.35489v1, 28-09-2026)

| | |
|---|---|
| Mức đọc | **full** — toàn văn PDF arXiv v1 (32 trang): thân bài p.1–9, App. B.3 (p.15), App. D.6 (p.24–25), App. E.5 (p.30–31), App. F–G (p.32); phần chứng minh khác đọc lướt |
| Quy ước | [Fact p.X §Y] / [Interp]; trang = trang PDF |

## 1. Câu hỏi
[Fact p.1 abstract; p.2 §1] Encoder quyết định tần số *có thể* xuất hiện; câu hỏi là **đặt local rotation và entangling gate ở đâu** để một hệ số Fourier mục tiêu *đạt được* (reachable). Chưa có quy tắc đặt cổng tường minh trong các công trình trước (p.2 §2).

## 2. Formulation
- [Fact p.3 §3] U(x,Θ) = W_L(θ^(L)) S(x) W_R(θ^(R)), f(x,Θ) = Tr(ρ0 U†MU), S(x) = e^{−ixG/2}; phân tích trong Heisenberg picture qua adjoint action ad_G.
- [Fact p.3 Prop.1] Nếu ad_G đóng trên span{X_ω, Y_ω} với [G,X_ω] = −2iωY_ω, [G,Y_ω] = 2iωX_ω thì S(x)†X_ωS(x) = cos(ωx)X_ω + sin(ωx)Y_ω (mặt phẳng bất biến tần số ω).
- [Fact p.4 Prop.2 "Complete Harmonic Decomposition"] Với G = Σ_n X̂_n (single-qubit Pauli encoding đưa về dạng này bằng Clifford): với các tập rời (S+, S−, T), E_c = Π_{S+} E_j^+ Π_{S−} E_j^− Π_T X̂_j có ad_G(E_c) = −2ω(c)E_c, ω(c) = |S+| − |S−|, m(c) = |S+| + |S−|; 4^N toán tử {E_c} là cơ sở trực giao của B(H). Hệ quả: |ω| ≤ m(c) ≤ N; "Higher frequencies therefore require mixed multi-qubit Pauli strings".
- [Fact p.5 Prop.3] f(x) = Tr(ρΠ0O) + Σ_{ω=1}^{N} Σ_r f_{ω,r}(x), mỗi f_{ω,r} là song tuyến tính của hình chiếu của ρ và O lên mặt phẳng (ω,r) (Eq.5–6). Định nghĩa: ω **reachable** nếu c_ω không đồng nhất bằng 0 theo tham số.

## 3. Kiến trúc / mạch
- [Fact p.5 Lemma 2 "Ising Entanglement"] U_ent = exp(−(i/2) Σ_{k∈N(n)} γ_nk Ẑ_nẐ_k): U†Ẑ_nU = Ẑ_n; X̂_n, Ŷ_n bị quay theo góc toán tử Φ_n = Σ γ_nk Ẑ_k. Hệ quả nêu rõ: "an entangler placed directly before the readout has no effect on O".
- [Fact p.5–6] Quy tắc 3 giai đoạn W_L = W_L^post U_ent W_L^pre: **Expose** (nghiêng readout để có thành phần X̂_n, Ŷ_n), **Spread** (entangler gắn chuỗi Ẑ trên N(n), support ⊆ {n}∪N(n), trần tần số deg(n)+1), **Align** (xoay lại để tăng hình chiếu lên mặt phẳng mục tiêu); đối xứng ở phía trạng thái W_R.
- [Fact p.6 Algorithm/Design procedure] Đọc bậc của đồ thị G, O(|E|); ω* có thể ước lượng từ DFT của target; thí nghiệm dùng ω* = N (star quanh qubit đo).

## 4. Giả định
- [Fact p.32 App. G] Một lớp encoding, một vòng entangling mỗi phía encoder; Pauli encoding và Pauli readout; entangler gồm các coupling 2 qubit giao hoán và chung một nhân tử trên qubit đo (App. E.5 p.31). Re-uploading chỉ đánh giá thực nghiệm.
- [Fact p.6 Cor.1] Local block là phép quay 1 qubit tổng quát; ρ0 là trạng thái tích thuần.

## 5. Định lý / mệnh đề (chính xác)
- **Corollary 1** [Fact p.6; chứng minh App. D.6 p.24–25]: "If b_{ω,r} ≠ 0 for some plane at frequency ω ≥ 1 at one parameter setting, then c_ω ≠ 0 at almost every parameter setting. For W_L = W_L^post U_ent W_L^pre with sin γ_nk ≠ 0, this holds for every ω ≤ deg(n)+1." Bản sắc nét (D.6): (i) nếu b ≠ 0 tại một θ thì c_ω ≠ 0 ngoài một tập đóng độ đo 0, ngược lại c_ω ≡ 0; (ii) với readout Ẑ_n, c_ω ≡ 0 với ω > deg(n)+1; (iii) tại ω = deg(n)+1 chỉ một mặt phẳng mang c_ω, trạng thái tích giới hạn biên độ ≤ 2^{−deg(n)}. **Kỹ thuật chứng minh (i)**: mọi cổng e^{−iθP/2} là đa thức lượng giác theo nửa góc ⇒ |c_ω(Θ)|² là đa thức lượng giác thực không đồng nhất 0 ⇒ chỉ triệt tiêu trên tập độ đo 0 (quy nạp + Fubini).
- **Remark đa biến** [Fact p.25 cuối D.6]: khi x và t mã hoá trên các tập qubit rời V_x, V_t, mỗi E_c mang một vector tần số, chứng minh (i) giữ nguyên; xây dựng (ii) đạt **mọi** vector với |ω_x| ≤ |L∩V_x|, |ω_t| ≤ |L∩V_t|, L = {n}∪N(n).
- [Fact p.31 App. E.5] Với bất kỳ lớp cổng 2 qubit nào trên các cạnh tại n, O vẫn được hỗ trợ trên {n}∪N(n) nên trần deg(n)+1 vẫn đúng; nhưng (i) có thể thất bại: "a star of iSWAP gates … leaves c_{deg(n)+1} ≡ 0, whereas a star of √iSWAP gates activates it" — lớp entangler nêu trên là đủ nhưng không cần.
- [Fact p.32 App. F] "we do not extend Proposition 3, Corollary 1 or Algorithm 1 to L > 1."

## 6. Thực nghiệm
- [Fact p.6–7 Table 1] Sinusoid ablation: mạch đúng quy tắc tái tạo target, mạch bỏ/đặt sai rotation/entangler underfit tần số cao.
- [Fact p.7–8 Table 2] PDEBench advection (β=0.4) và Burgers (ν=0.001), 14 qubit (x ở qubit lẻ, t ở qubit chẵn), 1 lớp encoding, 3 seed, MSE chuẩn hoá theo Var(u) (constant = 1): 6/8 template (Basic Entangler, Circuits 16–19, …) không thắng constant; HEA circular 0.155 (4 lớp, 168 tham số); đề xuất 0.107 (1 lớp, 126 tham số), 0.039 khi train γ. Welch t-test + Holm.
- [Fact p.8 Table 3; p.15 App. B.3] **Placement ablation** (126 góc, 26 CZ giữ nguyên, chỉ đổi thứ tự/đồ thị/qubit đo): đếm hệ số c(ω_x, ω_t) ≠ 0 trên 225 bằng DFT 2 chiều 16×16 ở tham số ngẫu nhiên, **không cần training**; hệ số reachable > 1e−10 ở mọi draw, còn lại < 1e−15 (20 draws). "No Align" giữ (7,7) nhưng mất 103/225 cặp; không Expose / leaf readout / path → least-squares bound ≥ 0.999.
- [Fact p.8–9 Table 4] Nhiễu: depolarizing, damping, finite shots; cần > 10^4 shots/điểm để thắng constant ở 14 qubit.

## 7. Điểm mạnh
- [Interp] Kết quả chính xác (không chỉ heuristic) về support của effective observable trong Heisenberg picture: đây thực chất là **light-cone 1 vòng** + điều kiện đại số (entangler giao hoán với readout không mở rộng support).
- [Interp] Công cụ kiểm chứng rẻ, chính xác: đếm hệ số khác 0 ở tham số ngẫu nhiên (generic) bằng DFT — áp dụng trực tiếp cho Conj-2.

## 8. Điểm yếu / threats to validity
- [Fact p.32] Chỉ 1 lớp encoding, 1 vòng entangling; re-uploading ngoài phạm vi chứng minh.
- [Interp] Biến được mã hoá **lặp trên nhiều qubit** (x trên 7 qubit, t trên 7 qubit) — khác thiết lập tabular "mỗi feature một qubit"; tương tác chỉ giữa 2 biến (x,t); không có ANOVA, không có tabular, không có dữ liệu nhỏ.
- [Interp] Đồ thị là đồ thị phần cứng cho trước; phần data-driven chỉ là ω* từ DFT 1 chiều.
- [Interp] 3 seed cho Table 2; so sánh tham số không hoàn toàn khớp.

## 9. Open problems (tác giả nêu)
- [Fact p.32 App. G] Nhiều vòng entangling (thiết bị bậc thấp như heavy-hex cần), re-uploading, phần cứng thật; tần số cao do quy tắc kích hoạt cũng nhạy nhiễu nhất.

## 10. Ý tưởng chuyển giao
- [Interp] Phân rã Prop.2/3 + Lemma 2 cho một phương pháp chứng minh Conj-2 trong Heisenberg picture: lan truyền support của O qua từng lớp (mỗi vòng entangler mở rộng support theo láng giềng; cổng giao hoán với thành phần hiện tại không mở rộng).
- [Interp] Kỹ thuật Cor.1(i) (đa thức lượng giác theo nửa góc ⇒ khác 0 hầu khắp nếu khác 0 tại một điểm) chuyển **nguyên văn** sang mạch nhiều lớp: chiều "đủ/genericity" của Conj-2 quy về việc dựng **một** tham số chứng (witness) cho mỗi tập S.
- [Interp] Thủ tục đếm hệ số (App. B.3) = "ANOVA support audit" không cần training.

## 11. Implication for KQML-Liver-Enhanced
- **Conj-2** [Interp]: L-037 đã chứa (a) trường hợp 1 vòng của light-cone (support ⊆ {n}∪N(n)), (b) yếu tố **"light-cone đại số"** (Lemma 2: entangler giao hoán với Ẑ_n đặt ngay trước readout không có tác dụng; ablation "No Expose"), (c) genericity (Cor.1) và (d) remark đa biến với các tập qubit rời. ⇒ NOVELTY_CHECK §2 điểm (a) "light-cone đại số" và (b) "genericity" **bị thu hẹp đáng kể**. Phần còn lại thật sự: L > 1 lớp re-uploading / nhiều vòng entangling (L-037 tự nhận không cover), phát biểu ở mức **ANOVA term theo tập feature** (không phải vector tần số của 2 biến), mỗi feature một qubit (tabular), và hệ quả thiết kế từ đồ thị tương tác của target.
- **RQ\*** [Interp]: không trực tiếp; nhưng cung cấp phép đo "hệ số reachable" làm biến giải thích cho mọi khác biệt hiệu năng giữa topology.
- **H-S05** [Interp]: placement (thứ tự cổng) quan trọng ngang topology: "topology khớp đồ thị" mà đặt entangler ngay trước readout (không Expose) sẽ không có tác dụng — mọi thí nghiệm topology phải cố định quy tắc placement và báo cáo số hệ số/ANOVA term reachable của từng biến thể.
- **Baseline/thí nghiệm bắt buộc thêm**: (1) "reachable-term audit" (DFT ở tham số ngẫu nhiên) cho mọi mạch trước khi train; (2) least-squares best-possible error trên các số hạng reachable (L-037 p.15) = cận dưới lỗi của mạch, đồng thời là **surrogate cổ điển khớp support**; (3) ablation placement (Expose/Align) song song với ablation topology.
