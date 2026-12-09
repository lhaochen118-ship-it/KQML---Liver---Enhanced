# L-038 — Mancilla & Tagliani, "The Fourier Wall" (arXiv:2607.15815v1, 17-07-2026)

| | |
|---|---|
| Mức đọc | **full** — toàn văn PDF arXiv v1 (16 trang), trích bằng `pdftotext`, đọc hết thân bài + bảng/hình (P3.3, 2026-12-09) |
| Bản lưu | chỉ trong scratch (không commit) |
| Quy ước | **[Fact p.X §Y]** = nội dung có trong bài; **[Interp]** = diễn giải/đánh giá của agent; số trang = trang PDF |

## 1. Câu hỏi
[Fact p.1 abstract] Vì sao QML liên tục thua baseline cổ điển đã tune trên tabular công khai, và *điều kiện cấu trúc nào của dữ liệu* là cần để một QNN angle-encoded có thể thắng; biến các điều kiện đó thành một "certificate" (SPECTRA) dùng trước khi đầu tư tài nguyên lượng tử.

## 2. Formulation
- [Fact p.2 §2, Eq.1] QNN angle-encoded có trainable readout: f_θ(φ) = Σ_{ω∈Ω} c_ω(θ) e^{i⟨ω,φ⟩}, φ ∈ [−π,π]^d là feature đã đổi thành pha; Ω do khoảng cách trị riêng generator encoding quyết định, "not by the variational ansatz".
- [Fact p.2 §2] Ba hệ quả: **(a)** "Per-qubit encoding ⇒ additive model": nếu mỗi feature chỉ đi vào qua phép quay 1 qubit R(f_j φ_j) thì "Ω factorises" và f_θ(φ) = Σ_j g_j(φ_j) (Eq.2) = lớp giả thuyết GAM, "Nothing quantum survives the comparison". **(b)** "Entangling encoding ⇒ joint frequencies": mã hoá tập S qua phép quay đa qubit U_S(φ) = exp(−(i/2) Σ_{j∈S} f_j φ_j Z^{⊗|S|}) (Eq.3) thêm joint frequency ω_S = (f_j)_{j∈S}; "This, and not the variational entangler, is where entanglement earns its keep". **(c)** Trainable frequencies ⇒ off-grid reach.
- [Fact p.4 §4] Functional ANOVA của phần phân biệt: g(φ) = Σ_{S⊆{1..d}} g_S(φ_S); **interaction order** = max{|S| : g_S ≠ 0}; off-grid ratio ρ_off = 1 − Σ_{ω∈Z^d} P(ω) / Σ_ω P(ω) với P(ω) = |ĝ(ω)|² (Eq.4).
- [Fact p.5, khung "The recipe"] 5 điều kiện "cần": C1 off-grid (ρ_off > 0.3); C2 non-separable order ≥ 3 với joint frequency thật; C3 feature gần độc lập ("Correlation is a partial dequantizer"); C4 tần số đủ cao để phá trees; C5 phổ joint **không liệt kê được** (dense) — nếu phổ thưa, twin cổ điển order-matched (JOINT) tìm ra và thắng. Cộng điều kiện khả thi d·q_per_feat ≤ 14 qubit.

## 3. Kiến trúc / mạch
- [Fact p.4 Alg.1] SPECTRA 2 tầng: Tier 1 (không mô phỏng lượng tử): g1 ρ_off>0.3; g2 Fourier classifier > chance; g3 flexible > additive GAM; g4 JOINT − GA2M > 0 (residual order ≥3); g5 feasibility. Tier 2: whiten encoded block, train QNN (matched encoding, trainable freqs) và {LogReg, GAM, GA2M, HGB, JOINT} cùng split/seed/restart; certify iff CI_lo(Δ) > 0 với Δ = AUC_QNN − max_k AUC_k (Eq.5) + ablation ON−OFF của joint terms (g7).
- [Fact p.3 §3; p.5 Table 1] "Complete classical bar": trained-frequency GAM; trained-frequency GA2M (GAM + tích cặp các harmonic); HGB; spectral surrogates (integer-grid trig surrogate, spread RFF) làm chẩn đoán; LogReg; **JOINT** = GA2M + một số ít số hạng cos(Σ_{j∈S} f_j φ_j + b) cho k-way S, joint frequency tìm bằng supervised periodogram scan coarse-to-fine, fit bằng logistic regression ("A dozen parameters, seconds to fit"); DMC (exact simulator của họ quá trình sinh nhãn).
- [Fact p.6 §6.3; p.8 §6.4] DMQ: mạch variational cùng họ với quá trình sinh nhãn (Trotterised disordered Heisenberg chain, couplings J_k, thời gian t, readout học từ (x,y)).

## 4. Giả định
- [Fact p.2] Input được biểu diễn thành pha trên [−π,π]; rank-transform + PCA-whitening để gần độc lập (p.8 §6.4 "Common phase pipeline", fit chỉ trên covariates).
- [Interp] ANOVA được dùng như khái niệm định tính; bài **không** nêu phân phối tham chiếu của ANOVA (dù pipeline whitening + rank-uniform ngầm hướng tới phân phối tích đều trên torus).
- [Interp] "5 điều kiện cần" được **khẳng định**, không có định lý/chứng minh; ngưỡng ρ_off > 0.3 là ngưỡng vận hành ("fixed once, globally").

## 5. Định lý / mệnh đề
- Không có theorem/proof hình thức. Các mệnh đề (a)–(c) p.2 §2 là lập luận dựa trên [5] = L-004 và [12] = L-032.
- [Interp — phản biện quan trọng] Mệnh đề **(a) sai ở mức tổng quát**: tập tần số của mạch per-qubit encoding là tích Descartes Ω_1×…×Ω_d, vốn **chứa** các vector tần số hỗn hợp (nhiều thành phần ≠ 0); "Ω factorises" không kéo theo f cộng tính. Khi khối trainable có entangler, các hệ số tần số hỗn hợp nói chung ≠ 0. Phản ví dụ tối thiểu: RY(φ1)⊗RY(φ2)|00⟩ → CNOT → đo Z₂ cho ⟨Z₂⟩ = cos φ1 cos φ2 (tương tác bậc 2). Bằng chứng trong literature đã đọc: L-031 p.4 §III ("entanglement must be included in the processing gates to obtain a genuine multidimensional series") và L-037 p.15 App. B.3 (x, t mã hoá trên các qubit rời, entangler CZ trong khối trainable tạo các cặp (ω_x, ω_t) hỗn hợp). (a) chỉ đúng khi **không** có entangler giữa các qubit mang feature khác nhau trong light-cone của observable — đây chính là nội dung Conj-2.

## 6. Thực nghiệm
| Thí nghiệm | Dữ liệu | Kết quả chính [Fact] |
|---|---|---|
| Real target (peak-regime) | UCI Steel Industry Energy (35,040 bản ghi; 5 pha; y = load type Maximum, base rate 0.21) | HGB ROC-AUC 0.999, PR-AUC 0.997, KS 0.978; QNN 0.910 → **refuse** (p.6 §6.1; Table 2 p.10) |
| Sparse pocket (hiệu chuẩn bar) | 3 pha whitened, nhãn order-3: z = w Σ cos(f_jφ_j+φ_j) + cos(f1φ1+f2φ2+f3φ3+φ), f=(3.7,5.1,6.8) (Eq.6) | JOINT **0.968** vs QNN matched-encoding **0.758**; bar thiếu JOINT (GAM, GA2M, HGB) dừng ở 0.721 → sẽ "credit" sai cho QNN; JOINT khôi phục f̂ = (3.67, 5.13, 6.83) (p.6 §6.2) |
| Dense substrate (certify) | 7 pha thực whitened → trường cục bộ của chuỗi Heisenberg 7 site, nhãn = median-threshold ⟨Σ Z_iZ_{i+1}⟩ sau thời gian t (Eq.7); n = 6,000 (p.8) | t=3: DMQ **0.994** vs bar {LogReg 0.545, GAM 0.548, GA2M 0.582, HGB 0.699, JOINT 0.587}; Δ = +0.295 [CI +0.282, +0.310]; DMC (exact simulator) **0.993** — hoà (Table 2 p.10; Fig.7). t=2: 0.998 vs 0.867 (+0.131, CI-lo +0.122) (p.7). t=4: mọi model về chance (Fig.8) |
| Ablation cơ chế | dense: J=0 | ON−OFF = +0.484 [+0.469, +0.499] (p.9 §7) |
| Ablation entanglement (sparse pocket) | per-qubit encoding vs entangling encoding; tắt variational entangler | encoding entanglement +0.136 [0.126, 0.147]; variational-only entangler **−0.004 [−0.013, +0.005]** (p.10) |
| PCA vs phase | sparse pocket | PCA: QNN 0.520, HGB 0.534, LogReg 0.503; phase: QNN 0.752, HGB 0.724 (p.10, Fig.9) |
| Quét single-term order-3 | synthetic | JOINT 0.97–0.99 ở mọi scale 1–4.5; lane lượng tử 0.61–0.65 (p.10) |
| Chi phí DMC | n = 6–22 site | ~2^{1.14n}… ("21.14 n" trong text trích là 2^{1.14 n} bị mất định dạng — [UNVERIFIED] cách đọc số mũ); 19.7 ms ở n=14, 12.2 s ở n=22; crossover n* ≈ 13–19 (p.7–8, Fig.6) |
- Protocol [Fact p.8 "Fairness and leakage audit"]: cùng (φ,y), split stratified giống nhau, held-out test không dùng cho tuning/selection, paired stratified bootstrap CI; transforms fit trên covariates (không dùng nhãn).
- [Fact p.14] SPECTRA, substrate machinery và routed-deployment stack là **proprietary** (Falcondale) → không có code công khai.

## 7. Điểm mạnh
- [Interp] Khung "complete classical bar" + order-matched twin là chuẩn đối chứng đúng cho mọi claim về interaction; minh hoạ định lượng việc thiếu twin tạo "advantage" giả (0.758 vs 0.721 → JOINT 0.968).
- [Interp] Tách rõ: tại kích thước mô phỏng được, twin exact (DMC) luôn hoà → lợi thế chỉ còn là chi phí tài nguyên, không phải accuracy.
- [Interp] Dùng ANOVA/interaction order làm ngôn ngữ chung giữa QML và tabular — trùng trục với RQ\*.

## 8. Điểm yếu / threats to validity
- [Interp] Mệnh đề (a) "per-qubit ⇒ additive" sai tổng quát (xem §5); kết quả "variational-only entangler null" là **thực nghiệm trên 1 substrate thưa, off-grid**, không phải hệ quả cấu trúc; có thể do trainability/hệ số chứ không do support.
- [Interp] 5 điều kiện được gọi là "cần" nhưng không chứng minh; C5 ("dense beyond enumeration") khó định lượng.
- [Interp] Advantage được certify trên **semi-synthetic** với nhãn sinh từ chính họ mô hình lượng tử (DMQ là model "dynamics-matched") — inductive bias đúng họ; twin cổ điển đúng họ (DMC) hoà.
- [Fact p.14] Code proprietary → không tái lập độc lập được; [Interp] xung đột lợi ích thương mại (công ty bán certificate).
- [Fact p.11–12 §8 "Healthcare"] nhận định về dữ liệu y tế là **lập luận**, không có thí nghiệm trên dataset y tế.
- [Interp] Không có kiểm định thống kê đa so sánh giữa nhiều substrate; số seed/restart không nêu cụ thể trong thân bài.

## 9. Open problems (tác giả nêu)
- [Fact p.13 "Outlook"] Chạy DMQ trên phần cứng 20–40 site, pre-register qua certificate.
- [Fact p.13] Chọn dataset theo phổ (spectral), không theo tính sẵn có; mọi claim advantage phải kèm complete bar (gồm order-matched twin và exact-simulator twin).

## 10. Ý tưởng chuyển giao
- [Interp] JOINT twin (k-way joint cosine với tần số học bằng periodogram scan) → baseline bắt buộc khi PQC có tương tác bậc ≥3.
- [Interp] Tier-1 screening (ρ_off, flexible−GAM, JOINT−GA2M) áp dụng được cho ILPD như chẩn đoán rẻ trước khi chạy PQC nhiều qubit.
- [Interp] Ablation ON−OFF tách "entanglement trong encoding" vs "entanglement trong khối variational" — áp dụng cho entangler-graph trong H-S05.

## 11. Implication for KQML-Liver-Enhanced
- **RQ\***: [Interp] L-038 đã trả lời phần lớn câu "khi nào PQC có thể thắng trên tabular" ở mức điều kiện cấu trúc của *target* và đã dùng ANOVA/interaction order. Đóng góp của ta **không** thể là "dùng ANOVA để định vị QML"; chỉ còn (i) phân tích trong **hybrid KAN–PQC** (L-038 chỉ có QNN thuần trên pha), (ii) đặc trưng chính xác vai trò của **variational entangler graph** (L-038 khẳng định null, ta có lý do lý thuyết để nghi ngờ), (iii) kiểm định thực nghiệm dự đoán §8 của L-038 trên dữ liệu lâm sàng (ILPD): dự đoán = "behind the wall".
- **Conj-2**: [Interp] Conj-2 (light-cone ⇒ ANOVA support) là sửa sai cho mệnh đề (a): đúng phát biểu là "per-qubit encoding ⇒ g_S ≡ 0 với mọi S không nằm trọn trong light-cone đại số của observable", không phải "⇒ additive". Đây là một điểm định vị cụ thể và kiểm chứng được (đếm hệ số khác 0 bằng DFT ở tham số ngẫu nhiên, như L-037 App. B.3). Chiều "đủ/genericity" trực tiếp phản bác diễn giải "variational entangler vô dụng về support".
- **H-S05**: [Interp] L-038 C5 tạo một lập luận bất lợi gần như logic: nếu đồ thị tương tác ước lượng được (thưa, liệt kê được) thì twin cổ điển giới hạn trên đúng tập đó (GA2M/JOINT) có thể học nó với ít tham số → lợi ích của topology khớp đồ thị, nếu có, nhiều khả năng chỉ là regularization (khớp L-058). Thiết kế H-S05 phải đặt GA2M/JOINT **cùng tập tương tác** làm đối chứng chính, và chấp nhận kết quả âm làm kết quả công bố được.
- **Baseline/thí nghiệm bắt buộc thêm**: (1) trained-frequency GAM, GA2M, **JOINT order-matched** trên cùng input/pha; (2) integer-grid trig surrogate giới hạn support = tập tần số khả dĩ của mạch; (3) ablation entangler-in-encoding vs entangler-in-variational-block; (4) Tier-1 screening ILPD (ρ_off, HGB−GAM, JOINT−GA2M) — tự cài đặt vì code proprietary; (5) paired bootstrap CI cho Δ = AUC_model − max_k AUC_k trên complete bar.
