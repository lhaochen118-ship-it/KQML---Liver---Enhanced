# P8 — Candidate Method Portfolio, vòng 1 (kịch bản β, D-034)

| | |
|---|---|
| Ngày | 2026-12-10 |
| Trạng thái | **đặc tả + quy tắc sàng lọc khai báo trước, trước khi chạy E050** (commit trước submit) |
| Nguồn | `reports/G2_GATE_REVIEW.md` §3; ideas I-03, I-09, I-29 (`ideas/IDEA_BANK.md`, CD-9); F-011..F-014; Thm T/C (`theory/THEORY_NOTES.md`) |
| Code | `experiments/E050_p8_screening/models.py`, `run.py`, `aggregate.py` |

## 1. Bối cảnh và mục tiêu
G2 = β: mọi lợi ích của PQC (topology khớp đồ thị tương tác, tương tác bậc cao, "Fourier wall") đều được surrogate cổ điển cùng cấu trúc tái tạo hoặc vượt (F-011..F-013); trên dữ liệu thật link 1 qubit không mang lợi ích, KAN-only tốt nhất (F-014). Phần β còn phải chứng minh: **một phương pháp cổ điển kế thừa insight (quantum-inspired) có giá trị thực trên dữ liệu bảng**, tức ngang baseline mạnh (EBM/GA2M, HGB, LR, KAN-only) về AUROC và có lợi thế ở ≥ 1 tiêu chí phụ đã khai báo (calibration, tương tác bậc ≥ 3, interaction recovery, diễn giải). Nếu không, D-034 chuyển γ.

M-α1, M-α2 bỏ (G2). Vòng 1 có 2 ứng viên khác cơ chế:

## 2. Ứng viên

Ký hiệu: design matrix A ∈ ℝ^{n×d} (impute, one-hot, missing indicator — PREREG §3.1); q(·) ánh xạ từng cột về [−1, 1] fit trên train (quantile đều cho cột > 2 giá trị, {min, max} → {−1, 1} cho cột nhị phân); u = (π/2)·q(x) — cùng thang mã hoá góc đầu vào của PQC E040/E043; φ_K(u) = (cos ku, sin ku)_{k=1..K} ∈ ℝ^{2K}.

### M-β1 — LCAM (light-cone additive model; I-29 + I-09 + E043/E046)
- **Mô hình**: logit p(x) = b + Σ_i a_iᵀ φ_K(u_i) + Σ_{g ∈ 𝒢} c_gᵀ ⊗_{j ∈ g} φ_K(u_j). Tập nhóm 𝒢 = E_k ∪ T(E_k): E_k = k cặp đầu theo xếp hạng FAST (Lou et al. 2013, `interpret.utils.measure_interactions`) **chỉ trên dữ liệu train** (bỏ cặp trong cùng biến nominal); T(E_k) = mọi tam giác của đồ thị E_k = các siêu cạnh trong light cone bán kính 1 của mạch có entangler theo E_k (Thm T/C: tập term ANOVA khả dĩ của PQC ⊆ các tập con liên thông của bóng B_G(q, L)). Ước lượng: logistic L2 (C) trên đặc trưng chuẩn hoá.
- **Vai trò**: twin cổ điển chính xác của PQC topology-theo-đồ-thị (E043/E046) mang sang dữ liệu thật — câu hỏi: có giá trị như một mô hình diễn giải được (GA2M + siêu cạnh theo lý thuyết), không chỉ như đối chứng?
- **Siêu tham số** (20 cấu hình, random từ lưới k ∈ {0, 2, 4, 8, 12} × K ∈ {1, 2} × C ∈ {0.003 … 1}, seed 0; `models.CONFIGS`).
- **Độ phức tạp**: số đặc trưng d·2K + k·(2K)² + |T|·(2K)³; fit = một logistic (giây).
- **Failure modes dự kiến**: (a) FAST chọn sai cạnh ở n nhỏ (E045: recall 0.08–0.4 ở n ≤ 400) ⇒ ≈ mô hình additive; (b) dữ liệu y sinh tương tác yếu (H-S06) ⇒ ≈ LR-spline/EBM-main; (c) quantile + trig ≈ spline bậc thấp ⇒ không khác EBM. Dự đoán trước: AUROC ≈ EBM trên dữ liệu thật; lợi thế chỉ khả dĩ ở calibration (mô hình mượt, ít tham số) và ở synthetic bậc 3.

### M-β2 — AFLR (additive + low-rank Fourier ANOVA với chọn tương tác bằng group lasso; I-03 + E047)
- **Mô hình**: logit p(x) = b + Σ_i a_iᵀ φ_K(u_i) + Σ_{i<j} Σ_{r=1..R} (p_{ijr}ᵀ φ_K(u_i))(q_{ijr}ᵀ φ_K(u_j)) trên **mọi** cặp (trừ cùng biến nominal); phạt λ₂‖a‖² + λ_g Σ_{i<j} ‖(P_ij, Q_ij)‖₂ (group lasso — chọn tương tác bằng tối ưu hoá, không bằng xếp hạng trước).
- **Vai trò**: insight E047 (CP low-rank đóng "Fourier wall") thành phương pháp; số tham số tuyến tính theo K thay vì (2K)²; khác cơ chế với M-β1 (không bước học đồ thị riêng ⇒ tránh lỗi FAST ở n nhỏ).
- **Huấn luyện**: Adam lr 0.03 full-batch, ≤ 400 epoch, early stopping theo log-loss inner-val (patience 30); refit trên outer-train với median best epoch (như E044).
- **Siêu tham số** (20 cấu hình từ K ∈ {1, 2} × R ∈ {1, 2} × λ_g ∈ {1e-3 … 3e-2} × λ₂ ∈ {1e-3, 1e-2}).
- **Độ phức tạp**: d·2K + 2·C(d,2)·R·2K tham số (DS-08 ≈ 20 cột → ≤ 3 000); mỗi epoch O(n·d²·RK).
- **Failure modes**: group lasso với Adam không cho số 0 chính xác (recovery đo bằng xếp hạng chuẩn khối, không bằng sparsity); overfit khi d lớn và n nhỏ; tối ưu không lồi (init ngẫu nhiên nhỏ).

### Không đưa vào vòng 1 (ghi lý do)
- I-28 separable KAN–PQC, M-α*: không còn cơ sở α (G2).
- KAN-only trên feature gốc (thay projection KQML): là biến thể baseline, không phải phương pháp mới; để vòng 2 nếu cần.
- CP cho siêu cạnh bậc ≥ 3 trong M-β2: dữ liệu thật không có tín hiệu tương tác bậc 2 rõ (E020) ⇒ chưa đáng chi phí; bật lại nếu M-β2 qua sàng lọc.

## 3. Baseline (bắt buộc, PREREG §5 B3/B4)
LR (L2, chuẩn hoá; 20 giá trị C), EBM/GA2M (`interpret` 0.7.8, outer_bags 8; 20 cấu hình từ interactions × learning_rate × max_leaves × min_samples_leaf), HGB (20 cấu hình), **KAN-only** (E044, cùng outer fold, 1 cấu hình — baseline tốt nhất của KQML, F-014). PQC của E044 được báo cáo kèm (tham chiếu).

## 4. Protocol (E050)
- **Dữ liệu thật** n = full: DS-01 ILPD drop18 (exploratory), DS-08, DS-17, DS-18 (pool 2000, A2), DS-19 (development). Outer = `RepeatedStratifiedKFold(5, 5, 2026)` giống hệt E044; inner `StratifiedKFold(5, 2026 + outer_fold_id)` chỉ trên outer-train; preprocessing fit trong inner-train/outer-train; 20 cấu hình/mô hình (PREREG §3.1, ngân sách bằng nhau); chọn theo mean inner-val AUROC; ngưỡng Youden trên OOF inner; refit outer-train; đánh giá một lần trên outer-test. **Không** dùng DS-04/DS-14/DS-16/synthetic 1000+ (confirmatory) hay DS-20.
- **Synthetic** (exploratory, seed 0–9): 7 family của E045 × n ∈ {100, 400, 1600}; split train/val/test như E040/E045; mọi mô hình (LCAM, AFLR, EBM, HGB, LR) 20 cấu hình chọn trên val; + interaction recovery AP (LCAM: xếp hạng FAST; AFLR: chuẩn khối cặp) — PREREG §3.2 (5) đo trên thang xếp hạng cặp của mô hình (không phải fANOVA MC; khác biệt được ghi).
- Smoke (2 cấu hình, DS-08 repeat 0; DS-18 1 cấu hình; parity3 n=400 seed 0) chỉ để kiểm code và đo thời gian; **không** dùng để chọn thiết kế (kết quả đã xoá, ngoài repo).

## 5. Quy tắc sàng lọc (khai báo trước; PREREG §6 "Screening P8" + D-034)
Δ = AUROC(ứng viên) − AUROC(baseline mạnh nhất của dataset đó), baseline mạnh nhất = baseline có mean AUROC cao nhất qua 25 fold trong {LR, EBM, HGB, KAN-only}; NB corrected (n_train = cỡ outer-train/pool), CI 90%.
1. **Loại** nếu Δ < −δ_R (= −0.02, ước lượng điểm) trên ≥ 3/4 dataset development **và** không có lợi thế phụ (mục 3).
2. **Non-inferior** trên một dataset nếu cận dưới CI 90% của Δ > −δ_R.
3. **Lợi thế phụ** (đủ một trong các điều): (a) Brier hoặc ECE15 tốt hơn baseline mạnh nhất với CI 95% NB loại 0 trên ≥ 1 dataset development; (b) synthetic: AUROC hơn EBM ≥ δ_S = 0.01 với p_Holm < 0.05 (paired t qua 10 seed, Holm qua family × n) ở ≥ 1 family; (c) synthetic: recovery AP hơn FAST-on-train (= LCAM) với p_Holm < 0.05 (chỉ cho AFLR).
4. **Qua sàng lọc (vào P9/P10)**: không bị loại theo 1 **và** non-inferior trên ≥ 2/4 dataset development **và** có lợi thế phụ. ≤ 3 phương pháp (Master Plan P8 completion).
5. **Không ứng viên nào qua** ⇒ theo D-034: vòng 2 P8 (tối đa một lần, có lý do khoa học rõ) hoặc chuyển γ; quyết định ghi DECISION_LOG.
6. DS-01 (exploratory) báo cáo kèm, không tính vào 1/2/4. Holm cho mục 3(a) qua 4 dataset × 2 metric × 2 ứng viên.

## 6. Kết quả (E050, 2026-12-10)
Hoàn tất 2026-12-10: 1175/1175 unit (thật 125, synthetic 1050), 95 job Kaggle, 0 lỗi cuối. Số liệu: `experiments/E050_p8_screening/summary.md` (tự sinh), `summary.json`.

**Dữ liệu thật (n = full, nested 5×5, AUROC trung bình 25 fold):**

| dataset | LR | EBM | HGB | KAN-only | LCAM | AFLR | PQC (E044) | baseline mạnh nhất |
|---|---|---|---|---|---|---|---|---|
| DS-01 (exploratory) | **0.767** | 0.762 | 0.738 | 0.722 | 0.747 | 0.755 | 0.691 | LR |
| DS-08 Cleveland | 0.906 | **0.908** | 0.894 | 0.851 | 0.908 | 0.908 | 0.829 | EBM |
| DS-17 Colon | **0.691** | 0.683 | 0.681 | 0.663 | 0.687 | 0.682 | 0.651 | LR |
| DS-18 FLChain | **0.821** | 0.821 | 0.816 | 0.789 | 0.814 | 0.812 | 0.726 | LR |
| DS-19 Hungarian | **0.900** | 0.888 | 0.886 | 0.851 | 0.890 | 0.889 | 0.821 | LR |

Δ AUROC (ứng viên − baseline mạnh nhất), CI 90% NB:
- LCAM: DS-08 −0.000 [−0.013, +0.013]; DS-17 −0.004 [−0.018, +0.010]; DS-18 −0.007 [−0.019, +0.005]; DS-19 −0.010 [−0.023, +0.003]; (DS-01 −0.020 [−0.047, +0.006]).
- AFLR: DS-08 +0.001 [−0.013, +0.015]; DS-17 −0.009 [−0.028, +0.009]; DS-18 −0.009 [−0.023, +0.005]; DS-19 −0.011 [−0.032, +0.010]; (DS-01 −0.012 [−0.030, +0.007]).
- Lợi thế phụ (a) Brier/ECE15 (Holm 16 phép): **không** ô nào p_Holm < 0.05. Ô gần nhất: LCAM DS-17 ΔBrier −0.0105, CI95 [−0.019, −0.002] (loại 0 khi chưa hiệu chỉnh), p_Holm 0.31; ΔECE −0.035, p_Holm 0.08. Lưu ý Skeptic: "lợi thế" này là so với LR class-balanced (ECE 0.143, hiệu chuẩn kém do cân bằng lớp); EBM/HGB trên DS-17 có Brier 0.226–0.227 = LCAM ⇒ không phải lợi thế thật của LCAM. Ngược lại LCAM DS-08 Brier **kém** EBM (+0.024, CI95 [+0.002, +0.045], p_Holm 0.47). AFLR hiệu chuẩn ≈ EBM (DS-08 ΔBrier −0.001).

**Synthetic (7 family × n {100, 400, 1600} × 10 seed, exploratory):**
- (b) ứng viên − EBM: **không** ô nào ứng viên hơn EBM ≥ 0.01 có ý nghĩa. EBM hơn có ý nghĩa (Holm): LCAM ở chain n=400/1600, star n=1600, xor_pairwise n=1600 (−0.023…−0.044); AFLR ở chain n=400/1600, xor_pairwise n=400/1600 (−0.016…−0.033). Ở n=100 LCAM hơi hơn EBM ở xor_pairwise (+0.044, p 0.12) và small_n_pairwise (+0.015) — không ý nghĩa.
- parity3: chỉ HGB học được (n=400 0.769, n=1600 0.939); LCAM 0.548 ở n=1600 (triangle FAST đôi khi bắt được), AFLR/EBM/LR ≈ 0.50 — đúng kỳ vọng vì AFLR/EBM chỉ có cặp.
- (c) recovery AP AFLR − LCAM: không ô nào p_Holm < 0.05 (AFLR hơn ở n=1600 pairwise_sparse_low +0.195, mixed_messy +0.180, p_Holm 0.19/0.29; kém ở n=100, ví dụ xor_pairwise −0.283). Cả hai đạt AP = 1.00 ở xor/small_n n ≥ 400.

**Quyết định sàng lọc (§5, khai báo trước):**
- LCAM: không bị loại (Δ < −0.02 trên 0/4), non-inferior **3/4** (DS-08, DS-17, DS-18), lợi thế phụ (a)(b) **không** ⇒ **không qua**.
- AFLR: không bị loại, non-inferior **1/4** (DS-08), lợi thế phụ (a)(b)(c) **không** ⇒ **không qua**.
- ⇒ **Không ứng viên nào qua vòng 1** (D-035). Theo §5.5/D-034: vòng 2 P8 (tối đa một lần, phải có lý do khoa học rõ) hoặc chuyển γ.
- **Sensitivity hậu nghiệm (không đổi quy tắc, không đổi kết luận):** DS-18 là gần hoà giữa LR (0.8214) và EBM (0.8206) khi chọn "baseline mạnh nhất" (DS-08: EBM 0.9076 vs LR 0.9059). So với EBM trên DS-18: LCAM Δ −0.006, CI90 [−0.014, +0.002]; AFLR Δ −0.008, CI90 [−0.021, +0.004] ⇒ phân loại non-inferior giữ nguyên (LCAM có, AFLR không); verdict E050 không đổi.

**Diễn giải (F-015):** 4 dataset development gần như **cộng tính** — LR class-balanced là baseline mạnh nhất ở 3/4 và ngang EBM ở DS-08; mọi mô hình có tương tác (EBM, HGB, LCAM, AFLR) không hơn LR. Vì vậy ở dữ liệu thật này không có "chỗ" cho một phương pháp tương tác quantum-inspired chứng minh giá trị qua AUROC; phương pháp tương tác chỉ có thể thắng qua hiệu chuẩn/diễn giải/recovery — và vòng 1 không thấy lợi thế có ý nghĩa ở đó. Trên synthetic có tương tác, EBM (FAST + boosting cặp, outer bags) mạnh hơn cả LCAM (logistic trên Fourier) lẫn AFLR (CP hạng thấp + group lasso) ở n ≥ 400. Điểm dương duy nhất: LCAM/AFLR **non-inferior** với baseline mạnh nhất trên dữ liệu thật (Δ ≥ −0.011 mọi dataset development) với mô hình trong suốt (thành phần chính + cặp Fourier bậc ≤ 2) — đủ cho một câu "quantum-inspired twin không mất hiệu năng" trong β/γ, không đủ cho "phương pháp mới tốt hơn".

Quyết định: D-035.
