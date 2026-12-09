# P2.5 BVR tables (tự sinh bởi `bvr_analysis.py`; không sửa tay)

CI: corrected resampled t (Nadeau–Bengio, hệ số 1/25 + 1/4) trên 25 outer folds ghép cặp. Equivalence: 90% CI nằm trong ±margin (margin **post hoc**, chỉ mô tả).


## A. Thành phần vs C00 (cùng branch, cùng checkpoint state; ngưỡng Youden val) — ΔAUROC

| Branch | State | Model | n | ΔAUROC | 95% CI | 90% CI | p | ≡ ±0.02 | ≡ ±0.05 |
|---|---|---|---|---|---|---|---|---|---|
| drop18 | last | C01_kan_fourier14 | 25 | -0.010 | [-0.073, +0.053] | [-0.062, +0.042] | 0.748 | no | no |
| drop18 | last | C02_kan_only | 25 | +0.062 | [+0.005, +0.120] | [+0.014, +0.110] | 0.0357 | no | no |
| drop18 | last | C03_no_class_weights | 25 | -0.003 | [-0.044, +0.038] | [-0.037, +0.031] | 0.888 | no | yes |
| drop18 | last | C04_per_sample_weights | 25 | -0.002 | [-0.078, +0.075] | [-0.065, +0.062] | 0.965 | no | no |
| drop18 | last | C05_raw_features | 25 | -0.014 | [-0.093, +0.065] | [-0.080, +0.051] | 0.71 | no | no |
| drop18 | last | C06_no_xcosx | 25 | +0.003 | [-0.083, +0.089] | [-0.069, +0.074] | 0.95 | no | no |
| drop18 | last | C07_mlp_backbone_pqc | 25 | +0.014 | [-0.079, +0.107] | [-0.063, +0.091] | 0.762 | no | no |
| drop18 | last | C08_pqc2q_zz_cnot | 25 | -0.017 | [-0.080, +0.047] | [-0.069, +0.036] | 0.592 | no | no |
| drop18 | last | C09_pqc3q_zz_cnot | 25 | +0.004 | [-0.081, +0.088] | [-0.066, +0.074] | 0.925 | no | no |
| drop18 | last | C10_val_frac_0 | 25 | -0.015 | [-0.088, +0.059] | [-0.076, +0.046] | 0.682 | no | no |
| drop18 | best_val | C01_kan_fourier14 | 25 | -0.014 | [-0.046, +0.018] | [-0.041, +0.012] | 0.37 | no | yes |
| drop18 | best_val | C02_kan_only | 25 | -0.002 | [-0.038, +0.035] | [-0.032, +0.029] | 0.931 | no | yes |
| drop18 | best_val | C03_no_class_weights | 25 | +0.001 | [-0.006, +0.007] | [-0.004, +0.006] | 0.815 | yes | yes |
| drop18 | best_val | C04_per_sample_weights | 25 | -0.011 | [-0.065, +0.043] | [-0.055, +0.034] | 0.679 | no | no |
| drop18 | best_val | C05_raw_features | 25 | +0.014 | [-0.048, +0.076] | [-0.038, +0.065] | 0.649 | no | no |
| drop18 | best_val | C06_no_xcosx | 25 | +0.004 | [-0.063, +0.072] | [-0.052, +0.060] | 0.898 | no | no |
| drop18 | best_val | C07_mlp_backbone_pqc | 25 | -0.031 | [-0.072, +0.010] | [-0.065, +0.003] | 0.133 | no | no |
| drop18 | best_val | C08_pqc2q_zz_cnot | 25 | -0.007 | [-0.041, +0.027] | [-0.035, +0.022] | 0.68 | no | yes |
| drop18 | best_val | C09_pqc3q_zz_cnot | 25 | -0.004 | [-0.047, +0.039] | [-0.039, +0.031] | 0.845 | no | yes |
| drop18 | best_val | C10_val_frac_0 | 25 | -0.000 | [-0.057, +0.056] | [-0.047, +0.046] | 0.988 | no | yes |
| keep18 | last | C01_kan_fourier14 | 25 | +0.004 | [-0.054, +0.061] | [-0.044, +0.052] | 0.891 | no | no |
| keep18 | last | C02_kan_only | 25 | +0.066 | [-0.000, +0.132] | [+0.011, +0.121] | 0.0508 | no | no |
| keep18 | best_val | C01_kan_fourier14 | 25 | -0.002 | [-0.050, +0.046] | [-0.042, +0.038] | 0.931 | no | yes |
| keep18 | best_val | C02_kan_only | 25 | +0.009 | [-0.013, +0.031] | [-0.009, +0.028] | 0.389 | no | yes |

## B. Lựa chọn protocol của C00 (ghép cặp)

| Branch | Yếu tố | Metric | n | Δ | 95% CI | p |
|---|---|---|---|---|---|---|
| drop18 | checkpoint best_val − last (Youden) | auroc | 25 | +0.085 | [+0.013, +0.158] | 0.0231 |
| drop18 | checkpoint best_val − last (Youden) | balanced_accuracy | 25 | +0.063 | [-0.005, +0.131] | 0.0686 |
| drop18 | threshold Youden − 0.5 (last) | balanced_accuracy | 25 | +0.022 | [-0.032, +0.075] | 0.416 |
| drop18 | threshold Youden − 0.5 (best_val) | balanced_accuracy | 25 | +0.004 | [-0.033, +0.041] | 0.811 |
| drop18 | checkpoint best_val − last (Youden) | recall | 25 | -0.061 | [-0.275, +0.153] | 0.564 |
| drop18 | threshold Youden − 0.5 (last) | recall | 25 | -0.210 | [-0.399, -0.020] | 0.0319 |
| drop18 | threshold Youden − 0.5 (best_val) | recall | 25 | -0.096 | [-0.217, +0.026] | 0.116 |
| drop18 | checkpoint best_val − last (Youden) | specificity | 25 | +0.186 | [-0.048, +0.421] | 0.114 |
| drop18 | threshold Youden − 0.5 (last) | specificity | 25 | +0.253 | [+0.049, +0.456] | 0.0171 |
| drop18 | threshold Youden − 0.5 (best_val) | specificity | 25 | +0.104 | [-0.063, +0.271] | 0.209 |
| drop18 | checkpoint best_val − last (Youden) | brier | 25 | -0.003 | [-0.038, +0.031] | 0.839 |
| keep18 | checkpoint best_val − last (Youden) | auroc | 25 | +0.095 | [+0.031, +0.159] | 0.00531 |
| keep18 | checkpoint best_val − last (Youden) | balanced_accuracy | 25 | +0.068 | [+0.010, +0.125] | 0.0233 |
| keep18 | threshold Youden − 0.5 (last) | balanced_accuracy | 25 | +0.002 | [-0.049, +0.054] | 0.935 |
| keep18 | threshold Youden − 0.5 (best_val) | balanced_accuracy | 25 | +0.004 | [-0.030, +0.038] | 0.813 |
| keep18 | checkpoint best_val − last (Youden) | recall | 25 | -0.062 | [-0.332, +0.208] | 0.639 |
| keep18 | threshold Youden − 0.5 (last) | recall | 25 | -0.211 | [-0.441, +0.019] | 0.0704 |
| keep18 | threshold Youden − 0.5 (best_val) | recall | 25 | -0.052 | [-0.186, +0.082] | 0.43 |
| keep18 | checkpoint best_val − last (Youden) | specificity | 25 | +0.198 | [-0.087, +0.482] | 0.165 |
| keep18 | threshold Youden − 0.5 (last) | specificity | 25 | +0.215 | [-0.020, +0.450] | 0.0706 |
| keep18 | threshold Youden − 0.5 (best_val) | specificity | 25 | +0.060 | [-0.084, +0.204] | 0.398 |
| keep18 | checkpoint best_val − last (Youden) | brier | 25 | -0.014 | [-0.047, +0.019] | 0.397 |

## C. Table 1 đã hiệu chỉnh (KQML-Liver vs tham chiếu)

| Nguồn | Protocol | n test | AUROC | Acc | Sens | Spec | Bal.Acc |
|---|---|---|---|---|---|---|---|
| Paper/README gốc | 1 split (seed 42), ngưỡng 0.5, loại 18 dòng | 111 | không báo cáo | 0.820 | 1.000 | không báo cáo | không báo cáo |
| Tái lập chính xác (E010) | như trên | 111 | 0.700 | 0.820 | 1.000 | 0.333 | 0.667 |
| KQML-Liver, protocol gốc (epoch cố định, ngưỡng 0.5) [drop18] | 5×5 CV seed 2026, n=25 folds | ~111 | 0.623 [0.554, 0.692] | 0.680 | 0.810 | 0.335 | 0.573 [0.525, 0.620] |
| KQML-Liver, checkpoint theo val + ngưỡng Youden(val) [drop18] | 5×5 CV seed 2026, n=25 folds | ~111 | 0.708 [0.652, 0.765] | 0.604 | 0.540 | 0.775 | 0.657 [0.594, 0.721] |
| KAN-only (bỏ PQC), cùng protocol sửa [drop18] | 5×5 CV seed 2026, n=25 folds | ~111 | 0.707 [0.652, 0.762] | 0.608 | 0.543 | 0.782 | 0.663 [0.607, 0.718] |
| Logistic regression (nested CV) [drop18] | 5×5 CV seed 2026, n=25 folds | ~111 | 0.764 [0.726, 0.803] | 0.647 | 0.557 | 0.886 | 0.722 [0.687, 0.757] |
| SVM-RBF (nested CV) [drop18] | 5×5 CV seed 2026, n=25 folds | ~111 | 0.775 [0.728, 0.822] | 0.657 | 0.569 | 0.893 | 0.731 [0.692, 0.770] |
| EBM (nested CV) [drop18] | 5×5 CV seed 2026, n=25 folds | ~111 | 0.768 [0.726, 0.809] | 0.649 | 0.574 | 0.849 | 0.712 [0.672, 0.751] |
| KQML-Liver, protocol gốc (epoch cố định, ngưỡng 0.5) [keep18] | 5×5 CV seed 2026, n=25 folds | ~114 | 0.582 [0.514, 0.651] | 0.661 | 0.792 | 0.335 | 0.564 [0.516, 0.611] |
| KQML-Liver, checkpoint theo val + ngưỡng Youden(val) [keep18] | 5×5 CV seed 2026, n=25 folds | ~114 | 0.677 [0.628, 0.727] | 0.585 | 0.519 | 0.748 | 0.634 [0.590, 0.677] |
| KAN-only (bỏ PQC), cùng protocol sửa [keep18] | 5×5 CV seed 2026, n=25 folds | ~114 | 0.687 [0.632, 0.741] | 0.577 | 0.502 | 0.765 | 0.633 [0.586, 0.680] |
| Logistic regression (nested CV) [keep18] | 5×5 CV seed 2026, n=25 folds | ~114 | 0.751 [0.706, 0.796] | 0.617 | 0.512 | 0.877 | 0.695 [0.656, 0.733] |
| SVM-RBF (nested CV) [keep18] | 5×5 CV seed 2026, n=25 folds | ~114 | 0.754 [0.699, 0.810] | 0.636 | 0.554 | 0.840 | 0.697 [0.644, 0.750] |
| EBM (nested CV) [keep18] | 5×5 CV seed 2026, n=25 folds | ~114 | 0.748 [0.697, 0.799] | 0.635 | 0.544 | 0.860 | 0.702 [0.667, 0.737] |
