# E050 — P8 vòng 1 screening (kịch bản β)

Đặc tả ứng viên, baseline, protocol và **quy tắc sàng lọc khai báo trước**: `methods/P8_METHOD_PORTFOLIO.md`.
Code: `models.py` (LCAM, AFLR, baseline, 20 cấu hình/mô hình), `run.py` (`real` / `syn`), `aggregate.py` (sau khi chạy).
Manifest: `E050_p8_screening_real` (125 unit), `E050_p8_screening_syn` (1050 unit).
Smoke (2 cấu hình DS-08 r0; DS-18 1 cấu hình; parity3 n=400 s0) chỉ kiểm code/thời gian, không lưu, không dùng để chọn.
Trạng thái: ✅ xong 2026-12-10 (1175/1175 unit). Kết quả: `summary.md`, `summary.json`.

## Kết quả (tóm tắt; chi tiết `summary.md`)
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

