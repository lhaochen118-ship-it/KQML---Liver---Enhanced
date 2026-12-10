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

## 6. Kết quả
(chờ E050)
