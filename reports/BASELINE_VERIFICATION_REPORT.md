# Baseline Verification Report (P2.5)

| | |
|---|---|
| Ngày | 2026-12-09 |
| Experiments | E010 (exact reproduction), E011 (sensitivity C00), E012 (ablation C01–C10), E013 (9 strong baselines), E901 (cross-backend) |
| Protocol | RepeatedStratifiedKFold 5×5, `random_state=2026`, cùng outer folds cho mọi mô hình; preprocessing fit trong train fold; KQML: inner train/val 50/50 như bản gốc, báo cáo `last` (epoch cố định như paper) và `best_val` (checkpoint tốt nhất trên val); baseline: nested CV (inner tuning). Thống kê: mean ± 95% CI corrected resampled t (Nadeau–Bengio, hệ số 1/25 + 1/4); so sánh cặp cùng fold, Holm trong họ; equivalence TOST ±0.05 AUROC |
| Nhánh dữ liệu | `drop18` (554 dòng, như bản gốc) — **nhánh chính** (D-024); `keep18` (570 dòng, chỉ loại trùng) — sensitivity |
| Bảng đầy đủ | `reports/p2/tables.md`, `reports/p2/paired_same_state_vs_C00.md`, `reports/p2/summary_long.csv` (sinh bởi `aggregate_p2.py`, `contrasts_same_state.py`) |
| Compute | local + Kaggle (1 tài khoản) qua orchestrator; `reports/compute_utilization.md` |

## 1. Tái lập chính xác (E010, F-005)
Notebook gốc trong môi trường pinned cho đúng confusion matrix TP 81 / FN 0 / TN 10 / FP 20 trên split gốc (seed 42) ⇒ Acc 0.820, Rec 1.000 như paper (Acc 0.8198, Prec 0.8020, Rec 1.000, F1 0.8901). Nhưng trên cùng split: specificity 0.333, AUROC 0.700; logistic regression AUROC 0.815 (F-003). Kaggle (py3.13) ≡ local (py3.11) tới 1e-6 (E901).

## 2. Table 1 đã hiệu chỉnh (CV 5×5; AUROC là metric chính, không phụ thuộc ngưỡng)

| Mô hình | AUROC drop18 [95% CI] | AUROC keep18 [95% CI] | Bal.Acc (Youden) drop18 |
|---|---|---|---|
| SVM-RBF | 0.775 [0.728, 0.822] | 0.754 [0.699, 0.810] | 0.731 |
| EBM | 0.768 [0.726, 0.809] | 0.748 [0.697, 0.799] | 0.712 |
| Logistic regression | 0.764 [0.726, 0.803] | 0.751 [0.706, 0.796] | 0.722 |
| CatBoost | 0.758 [0.712, 0.805] | 0.732 [0.686, 0.778] | 0.708 |
| Random forest | 0.755 [0.710, 0.800] | 0.731 [0.683, 0.778] | 0.703 |
| LightGBM | 0.745 [0.700, 0.790] | 0.720 [0.678, 0.763] | 0.694 |
| XGBoost | 0.744 [0.697, 0.790] | 0.718 [0.665, 0.770] | 0.684 |
| **KQML-Liver C00, best_val** | 0.708 [0.652, 0.765] | 0.677 [0.628, 0.727] | 0.657 |
| **KQML-Liver C00, last (như paper)** | 0.623 [0.554, 0.692] | 0.582 [0.514, 0.651] | 0.594 |
| MLP | 0.614 [0.501, 0.726] | 0.598 [0.481, 0.714] | 0.575 |
| Majority | 0.500 | 0.500 | 0.500 |

Ngưỡng 0.5 (như paper), C00 `last`, drop18: Acc 0.680, Rec 0.810, Spec 0.335. Majority classifier: Acc 0.727, Rec 1.000 ⇒ **accuracy/recall ở ngưỡng 0.5 không phân biệt được KQML với bộ phân loại hằng**; Table 1 của paper (accuracy/recall) không đủ để xếp hạng phương pháp.

So sánh cặp AUROC với LR (Holm trong họ so sánh với LR): C00 `last` kém hơn LR −0.141 (drop18, p_Holm = 0.011) và −0.169 (keep18, p_Holm < 0.001). C00 `best_val`: −0.056 (drop18, p = 0.032, p_Holm = 0.39) và −0.074 (keep18, p = 0.006, p_Holm = 0.06) — hướng nhất quán, chưa đạt ý nghĩa sau Holm. Không baseline mạnh nào khác LR có ý nghĩa.

## 3. Ablation thành phần (cùng state, so với C00; `paired_same_state_vs_C00.md`)

| Thay đổi | ΔAUROC best_val drop18 [90% CI] | keep18 | Kết luận |
|---|---|---|---|
| C01: PQC → Fourier link bậc 14 cổ điển (dequantization) | −0.014 [−0.041, +0.012] | −0.002 [−0.042, +0.038] | **tương đương** trong ±0.05 cả hai nhánh |
| C02: bỏ PQC (KAN + linear head) | −0.002 [−0.032, +0.029] | +0.009 [−0.009, +0.028] | **tương đương** |
| C08/C09: PQC 2–3 qubit (ZZ + CNOT, như mô tả paper) | −0.007 / −0.004 | — | tương đương |
| C03: bỏ class weighting | +0.001 [−0.004, +0.006] | — | tương đương ⇒ khớp PF-09/F-006 (weighting gốc gần như không hoạt động) |
| C04 per-sample weights, C05 raw features, C06 bỏ x·cos x, C10 val 20% | −0.011 … +0.014 | — | không khác biệt có ý nghĩa; CI rộng (chưa kết luận tương đương) |
| C07: KAN → MLP backbone | −0.031 [−0.065, +0.003] | — | không có ý nghĩa |

Ở state `last`: C02 (KAN-only) **tốt hơn** C00 +0.062 (drop18, p = 0.036, p_Holm = 0.36) và +0.066 (keep18, p = 0.051, p_Holm = 0.10) — hướng nhất quán: head lượng tử làm huấn luyện epoch cố định kém ổn định hơn, chưa đạt ý nghĩa sau Holm.

## 4. Kết luận cho hypotheses / pre-findings
- **H-S01 (dequantization) — được hỗ trợ (equivalence)**: thay PQC bằng Fourier link cổ điển cùng bậc không làm giảm AUROC (TOST ±0.05 đạt ở cả hai nhánh). Kết hợp F-001/F-009: module lượng tử thực thi không đóng góp năng lực dự đoán đo được trên ILPD.
- **H-S02 (KQML không vượt baseline cổ điển) — được hỗ trợ**: mọi biến thể KQML thấp hơn LR/SVM/EBM; với protocol của paper (`last`) khác biệt có ý nghĩa sau Holm.
- **Mô tả "multi-qubit ZZ + CNOT" (Q-05)**: chạy đúng mô tả (C08/C09) cũng không khác C00.
- **PF-09**: được xác nhận về hiệu ứng (C03 ≈ C00).
- **drop18 làm lạc quan hoá metric**: AUROC tăng ở mọi mô hình (LR +0.013, SVM +0.021, C00 best_val +0.031, C00 last +0.041), mạnh nhất với KQML — nhất quán với F-002/F-007.

## 5. Giới hạn (Skeptic)
- Một dataset (ILPD), n ≈ 550; CI rộng (±0.05); nhiều so sánh không đủ power để kết luận tương đương (chỉ C01, C02, C03, C08, C09, C10 đạt TOST ±0.05).
- KQML dùng nguyên siêu tham số gốc (không tuning) trong khi baseline có nested tuning — là so sánh "như được công bố"; một KQML được tuning có thể tốt hơn (dự kiến xử lý ở RQ\*-1q với FourierLink có regularization, B1 trong `literature/DEEP_READ_SYNTHESIS.md`).
- keep18 cho C03–C10 không chạy (D-024: drop18 là nhánh chính, giảm tái lập; keep-all chỉ dùng làm sensitivity cho kết quả chính cuối cùng).
- Equivalence margin ±0.05 AUROC được chọn trước khi xem kết quả ở bản này? **Không** — margin đặt trong lúc phân tích P2; sẽ khoá trong pre-registration P4.6 cho các phân tích sau.
