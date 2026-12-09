# P2 tables (tự sinh bởi `aggregate_p2.py`; không sửa tay)

Mean [95% CI corrected-resampled-t] trên outer folds (5×5, seed 2026). Ngưỡng: `thr_val_youden` = Youden J trên validation (KQML) / inner OOF (baselines).


## Nhánh `drop18` — ngưỡng Youden (val)

| Họ | Model | State | n | AUROC | AUPRC | Bal.Acc | MCC | Sens | Spec | Brier | s/fold |
|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | svm_rbf | - | 25 | 0.775 [0.728, 0.822] | 0.908 | 0.731 [0.692, 0.770] | 0.417 | 0.569 | 0.893 | 0.162 | 2.0 |
| baseline | ebm | - | 25 | 0.768 [0.726, 0.809] | 0.907 | 0.712 [0.672, 0.751] | 0.381 | 0.574 | 0.849 | 0.165 | 98.0 |
| baseline | logreg | - | 25 | 0.764 [0.726, 0.803] | 0.908 | 0.722 [0.687, 0.757] | 0.401 | 0.557 | 0.886 | 0.202 | 4.2 |
| baseline | catboost | - | 25 | 0.758 [0.712, 0.805] | 0.904 | 0.708 [0.669, 0.746] | 0.374 | 0.577 | 0.838 | 0.194 | 7.4 |
| baseline | rf | - | 25 | 0.755 [0.710, 0.800] | 0.905 | 0.703 [0.651, 0.756] | 0.365 | 0.599 | 0.808 | 0.181 | 23.9 |
| baseline | lightgbm | - | 25 | 0.745 [0.700, 0.790] | 0.896 | 0.694 [0.650, 0.738] | 0.350 | 0.567 | 0.820 | 0.204 | 2.9 |
| baseline | xgboost | - | 25 | 0.744 [0.697, 0.790] | 0.895 | 0.684 [0.635, 0.732] | 0.331 | 0.565 | 0.802 | 0.175 | 6.9 |
| kqml | C05_raw_features | best_val | 25 | 0.722 [0.671, 0.773] | 0.883 | 0.668 [0.620, 0.716] | 0.304 | 0.557 | 0.779 | 0.218 | 17.7 |
| kqml | C06_no_xcosx | best_val | 25 | 0.713 [0.650, 0.775] | 0.875 | 0.672 [0.616, 0.728] | 0.313 | 0.530 | 0.813 | 0.220 | 19.3 |
| kqml | C08_pqc2q_zz_cnot | best_val | 18 | 0.711 [0.648, 0.774] | 0.877 | 0.653 [0.590, 0.717] | 0.278 | 0.568 | 0.739 | 0.223 | 36.3 |
| kqml | C03_no_class_weights | best_val | 25 | 0.709 [0.654, 0.764] | 0.872 | 0.654 [0.593, 0.714] | 0.281 | 0.548 | 0.760 | 0.221 | 22.8 |
| kqml | C00_original | best_val | 25 | 0.708 [0.652, 0.765] | 0.871 | 0.657 [0.594, 0.721] | 0.287 | 0.540 | 0.775 | 0.225 | 26.3 |
| kqml | C02_kan_only | best_val | 25 | 0.707 [0.652, 0.762] | 0.874 | 0.663 [0.607, 0.718] | 0.294 | 0.543 | 0.782 | 0.213 | 7.8 |
| kqml | C04_per_sample_weights | best_val | 25 | 0.698 [0.645, 0.750] | 0.869 | 0.660 [0.605, 0.715] | 0.291 | 0.552 | 0.767 | 0.339 | 20.3 |
| kqml | C01_kan_fourier14 | best_val | 25 | 0.694 [0.631, 0.757] | 0.864 | 0.647 [0.590, 0.703] | 0.268 | 0.512 | 0.781 | 0.225 | 7.9 |
| kqml | C02_kan_only | last | 25 | 0.686 [0.635, 0.736] | 0.862 | 0.638 [0.590, 0.686] | 0.254 | 0.539 | 0.737 | 0.277 | 7.8 |
| kqml | C07_mlp_backbone_pqc | best_val | 25 | 0.677 [0.607, 0.748] | 0.857 | 0.629 [0.562, 0.695] | 0.235 | 0.491 | 0.766 | 0.226 | 12.9 |
| kqml | C07_mlp_backbone_pqc | last | 25 | 0.637 [0.567, 0.707] | 0.829 | 0.619 [0.564, 0.673] | 0.219 | 0.507 | 0.731 | 0.234 | 12.9 |
| kqml | C06_no_xcosx | last | 25 | 0.626 [0.561, 0.690] | 0.802 | 0.595 [0.546, 0.644] | 0.183 | 0.653 | 0.537 | 0.225 | 19.3 |
| kqml | C00_original | last | 25 | 0.623 [0.554, 0.692] | 0.804 | 0.594 [0.540, 0.648] | 0.179 | 0.600 | 0.588 | 0.228 | 26.3 |
| kqml | C04_per_sample_weights | last | 25 | 0.622 [0.562, 0.681] | 0.803 | 0.590 [0.541, 0.639] | 0.163 | 0.557 | 0.623 | 0.250 | 20.3 |
| kqml | C03_no_class_weights | last | 25 | 0.620 [0.540, 0.701] | 0.804 | 0.589 [0.516, 0.661] | 0.171 | 0.642 | 0.535 | 0.231 | 22.8 |
| baseline | mlp | - | 25 | 0.614 [0.501, 0.726] | 0.817 | 0.575 [0.508, 0.642] | 0.150 | 0.458 | 0.693 | 0.216 | 1.4 |
| kqml | C01_kan_fourier14 | last | 25 | 0.613 [0.549, 0.678] | 0.802 | 0.568 [0.501, 0.634] | 0.126 | 0.579 | 0.556 | 0.294 | 7.9 |
| kqml | C08_pqc2q_zz_cnot | last | 18 | 0.610 [0.534, 0.685] | 0.803 | 0.588 [0.526, 0.651] | 0.163 | 0.589 | 0.588 | 0.261 | 36.3 |
| kqml | C05_raw_features | last | 25 | 0.609 [0.546, 0.671] | 0.801 | 0.580 [0.520, 0.639] | 0.150 | 0.579 | 0.580 | 0.235 | 17.7 |
| baseline | majority | - | 25 | 0.500 [0.500, 0.500] | 0.727 | 0.500 [0.500, 0.500] | 0.000 | 1.000 | 0.000 | 0.198 | 0.1 |

### Nhánh `drop18` — ngưỡng 0.5 (như paper gốc)

| Họ | Model | State | Acc | Sens | Spec | Bal.Acc | F1 |
|---|---|---|---|---|---|---|---|
| baseline | logreg | - | 0.649 | 0.574 | 0.848 | 0.711 | 0.703 |
| baseline | catboost | - | 0.688 | 0.679 | 0.714 | 0.696 | 0.759 |
| baseline | lightgbm | - | 0.673 | 0.659 | 0.708 | 0.684 | 0.744 |
| kqml | C05_raw_features | best_val | 0.644 | 0.616 | 0.718 | 0.667 | 0.715 |
| kqml | C06_no_xcosx | best_val | 0.661 | 0.653 | 0.681 | 0.667 | 0.734 |
| baseline | rf | - | 0.704 | 0.750 | 0.582 | 0.666 | 0.784 |
| kqml | C08_pqc2q_zz_cnot | best_val | 0.627 | 0.590 | 0.726 | 0.658 | 0.696 |
| kqml | C03_no_class_weights | best_val | 0.660 | 0.665 | 0.646 | 0.655 | 0.737 |
| kqml | C00_original | best_val | 0.645 | 0.635 | 0.670 | 0.653 | 0.719 |
| kqml | C02_kan_only | best_val | 0.638 | 0.625 | 0.673 | 0.649 | 0.714 |
| kqml | C01_kan_fourier14 | best_val | 0.620 | 0.591 | 0.698 | 0.644 | 0.690 |
| kqml | C07_mlp_backbone_pqc | best_val | 0.606 | 0.576 | 0.687 | 0.632 | 0.679 |
| kqml | C07_mlp_backbone_pqc | last | 0.618 | 0.647 | 0.542 | 0.595 | 0.709 |
| kqml | C02_kan_only | last | 0.681 | 0.789 | 0.392 | 0.591 | 0.782 |
| kqml | C04_per_sample_weights | last | 0.655 | 0.742 | 0.423 | 0.583 | 0.756 |
| kqml | C01_kan_fourier14 | last | 0.658 | 0.752 | 0.409 | 0.581 | 0.761 |
| kqml | C06_no_xcosx | last | 0.682 | 0.804 | 0.355 | 0.580 | 0.785 |
| kqml | C00_original | last | 0.680 | 0.810 | 0.335 | 0.573 | 0.785 |
| baseline | svm_rbf | - | 0.735 | 0.933 | 0.208 | 0.570 | 0.837 |
| kqml | C04_per_sample_weights | best_val | 0.391 | 0.181 | 0.951 | 0.566 | 0.268 |
| kqml | C03_no_class_weights | last | 0.677 | 0.815 | 0.309 | 0.562 | 0.785 |
| kqml | C08_pqc2q_zz_cnot | last | 0.666 | 0.801 | 0.306 | 0.553 | 0.777 |
| kqml | C05_raw_features | last | 0.679 | 0.831 | 0.276 | 0.553 | 0.789 |
| baseline | xgboost | - | 0.720 | 0.925 | 0.174 | 0.549 | 0.827 |
| baseline | ebm | - | 0.723 | 0.932 | 0.167 | 0.549 | 0.830 |
| baseline | mlp | - | 0.649 | 0.788 | 0.277 | 0.533 | 0.739 |
| baseline | majority | - | 0.727 | 1.000 | 0.000 | 0.500 | 0.842 |

### Nhánh `drop18` — so sánh cặp AUROC vs `logreg[-]` (corrected resampled t, Holm trong họ)

| Model | State | ΔAUROC | p | p_Holm | n |
|---|---|---|---|---|---|
| svm_rbf | - | +0.010 | 0.43 | 1 | 25 |
| ebm | - | +0.003 | 0.767 | 1 | 25 |
| catboost | - | -0.006 | 0.725 | 1 | 25 |
| rf | - | -0.010 | 0.51 | 1 | 25 |
| lightgbm | - | -0.020 | 0.259 | 1 | 25 |
| xgboost | - | -0.021 | 0.235 | 1 | 25 |
| C05_raw_features | best_val | -0.042 | 0.115 | 0.802 | 25 |
| C06_no_xcosx | best_val | -0.052 | 0.0701 | 0.561 | 25 |
| C08_pqc2q_zz_cnot | best_val | -0.054 | 0.0584 | 0.525 | 18 |
| C03_no_class_weights | best_val | -0.055 | 0.0303 | 0.364 | 25 |
| C00_original | best_val | -0.056 | 0.0315 | 0.364 | 25 |
| C02_kan_only | best_val | -0.057 | 0.0382 | 0.382 | 25 |
| C04_per_sample_weights | best_val | -0.067 | 0.0167 | 0.218 | 25 |
| C01_kan_fourier14 | best_val | -0.070 | 0.0136 | 0.218 | 25 |
| C02_kan_only | last | -0.079 | 0.0144 | 0.218 | 25 |
| C07_mlp_backbone_pqc | best_val | -0.087 | 0.0143 | 0.218 | 25 |
| C07_mlp_backbone_pqc | last | -0.127 | 0.00217 | 0.0412 | 25 |
| C06_no_xcosx | last | -0.139 | 0.000198 | 0.00475 | 25 |
| C00_original | last | -0.141 | 0.000487 | 0.0104 | 25 |
| C04_per_sample_weights | last | -0.143 | 0.000383 | 0.00882 | 25 |
| C03_no_class_weights | last | -0.144 | 0.00222 | 0.0412 | 25 |
| mlp | - | -0.151 | 0.0125 | 0.212 | 25 |
| C01_kan_fourier14 | last | -0.151 | 0.000472 | 0.0104 | 25 |
| C08_pqc2q_zz_cnot | last | -0.155 | 0.000544 | 0.0109 | 18 |
| C05_raw_features | last | -0.156 | 8.01e-05 | 0.002 | 25 |
| majority | - | -0.264 | 4.06e-13 | 1.06e-11 | 25 |

### Nhánh `drop18` — so sánh cặp AUROC vs `C00_original[last]` (corrected resampled t, Holm trong họ)

| Model | State | ΔAUROC | p | p_Holm | n |
|---|---|---|---|---|---|
| C02_kan_only | last | +0.062 | 0.0357 | 0.286 | 25 |
| C07_mlp_backbone_pqc | last | +0.014 | 0.762 | 1 | 25 |
| C06_no_xcosx | last | +0.003 | 0.95 | 1 | 25 |
| C04_per_sample_weights | last | -0.002 | 0.965 | 1 | 25 |
| C03_no_class_weights | last | -0.003 | 0.888 | 1 | 25 |
| C01_kan_fourier14 | last | -0.010 | 0.748 | 1 | 25 |
| C05_raw_features | last | -0.014 | 0.71 | 1 | 25 |
| C08_pqc2q_zz_cnot | last | -0.017 | 0.617 | 1 | 18 |

### Nhánh `drop18` — so sánh cặp AUROC vs `C00_original[best_val]` (corrected resampled t, Holm trong họ)

| Model | State | ΔAUROC | p | p_Holm | n |
|---|---|---|---|---|---|
| C05_raw_features | best_val | +0.014 | 0.649 | 1 | 25 |
| C06_no_xcosx | best_val | +0.004 | 0.898 | 1 | 25 |
| C03_no_class_weights | best_val | +0.001 | 0.815 | 1 | 25 |
| C02_kan_only | best_val | -0.002 | 0.931 | 1 | 25 |
| C08_pqc2q_zz_cnot | best_val | -0.003 | 0.84 | 1 | 18 |
| C04_per_sample_weights | best_val | -0.011 | 0.679 | 1 | 25 |
| C01_kan_fourier14 | best_val | -0.014 | 0.37 | 1 | 25 |
| C07_mlp_backbone_pqc | best_val | -0.031 | 0.133 | 1 | 25 |

## Nhánh `keep18` — ngưỡng Youden (val)

| Họ | Model | State | n | AUROC | AUPRC | Bal.Acc | MCC | Sens | Spec | Brier | s/fold |
|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | svm_rbf | - | 15 | 0.759 [0.703, 0.815] | 0.897 | 0.702 [0.655, 0.749] | 0.371 | 0.551 | 0.854 | 0.171 | 1.4 |
| baseline | logreg | - | 15 | 0.752 [0.699, 0.805] | 0.895 | 0.690 [0.646, 0.734] | 0.354 | 0.521 | 0.860 | 0.207 | 1.5 |
| baseline | ebm | - | 14 | 0.745 [0.690, 0.800] | 0.891 | 0.700 [0.656, 0.744] | 0.368 | 0.546 | 0.854 | 0.174 | 58.6 |
| baseline | rf | - | 15 | 0.728 [0.680, 0.777] | 0.885 | 0.692 [0.642, 0.743] | 0.353 | 0.576 | 0.809 | 0.192 | 16.5 |
| baseline | catboost | - | 15 | 0.728 [0.682, 0.774] | 0.884 | 0.685 [0.649, 0.720] | 0.339 | 0.542 | 0.827 | 0.205 | 5.1 |
| baseline | lightgbm | - | 15 | 0.720 [0.675, 0.764] | 0.876 | 0.683 [0.642, 0.725] | 0.337 | 0.527 | 0.839 | 0.208 | 2.2 |
| baseline | xgboost | - | 15 | 0.718 [0.669, 0.768] | 0.877 | 0.684 [0.629, 0.739] | 0.338 | 0.543 | 0.826 | 0.181 | 3.3 |
| kqml | C02_kan_only | best_val | 25 | 0.687 [0.632, 0.741] | 0.853 | 0.633 [0.586, 0.680] | 0.249 | 0.502 | 0.765 | 0.224 | 8.6 |
| kqml | C00_original | best_val | 25 | 0.677 [0.628, 0.727] | 0.840 | 0.634 [0.590, 0.677] | 0.251 | 0.519 | 0.748 | 0.232 | 28.2 |
| kqml | C01_kan_fourier14 | best_val | 25 | 0.675 [0.619, 0.732] | 0.843 | 0.627 [0.576, 0.678] | 0.239 | 0.494 | 0.760 | 0.235 | 8.7 |
| kqml | C02_kan_only | last | 25 | 0.648 [0.601, 0.696] | 0.830 | 0.609 [0.565, 0.653] | 0.204 | 0.527 | 0.691 | 0.298 | 8.6 |
| baseline | mlp | - | 15 | 0.598 [0.486, 0.710] | 0.803 | 0.564 [0.501, 0.626] | 0.128 | 0.448 | 0.680 | 0.225 | 1.1 |
| kqml | C01_kan_fourier14 | last | 25 | 0.586 [0.521, 0.651] | 0.772 | 0.570 [0.511, 0.628] | 0.136 | 0.611 | 0.528 | 0.311 | 8.7 |
| kqml | C00_original | last | 25 | 0.582 [0.514, 0.651] | 0.763 | 0.566 [0.506, 0.626] | 0.130 | 0.581 | 0.551 | 0.246 | 28.2 |
| baseline | majority | - | 15 | 0.500 [0.500, 0.500] | 0.712 | 0.500 [0.500, 0.500] | 0.000 | 1.000 | 0.000 | 0.205 | 0.1 |

### Nhánh `keep18` — ngưỡng 0.5 (như paper gốc)

| Họ | Model | State | Acc | Sens | Spec | Bal.Acc | F1 |
|---|---|---|---|---|---|---|---|
| baseline | logreg | - | 0.632 | 0.556 | 0.819 | 0.688 | 0.682 |
| baseline | lightgbm | - | 0.651 | 0.617 | 0.736 | 0.676 | 0.715 |
| baseline | catboost | - | 0.654 | 0.629 | 0.718 | 0.674 | 0.719 |
| baseline | rf | - | 0.677 | 0.698 | 0.624 | 0.661 | 0.752 |
| kqml | C02_kan_only | best_val | 0.606 | 0.563 | 0.713 | 0.638 | 0.670 |
| kqml | C01_kan_fourier14 | best_val | 0.591 | 0.531 | 0.740 | 0.635 | 0.644 |
| kqml | C00_original | best_val | 0.605 | 0.571 | 0.688 | 0.630 | 0.670 |
| kqml | C02_kan_only | last | 0.659 | 0.758 | 0.415 | 0.586 | 0.760 |
| kqml | C00_original | last | 0.661 | 0.792 | 0.335 | 0.564 | 0.768 |
| kqml | C01_kan_fourier14 | last | 0.634 | 0.738 | 0.377 | 0.558 | 0.742 |
| baseline | svm_rbf | - | 0.720 | 0.943 | 0.166 | 0.555 | 0.827 |
| baseline | ebm | - | 0.714 | 0.944 | 0.146 | 0.545 | 0.825 |
| baseline | mlp | - | 0.636 | 0.762 | 0.326 | 0.544 | 0.710 |
| baseline | xgboost | - | 0.697 | 0.916 | 0.155 | 0.535 | 0.811 |
| baseline | majority | - | 0.712 | 1.000 | 0.000 | 0.500 | 0.832 |

### Nhánh `keep18` — so sánh cặp AUROC vs `logreg[-]` (corrected resampled t, Holm trong họ)

| Model | State | ΔAUROC | p | p_Holm | n |
|---|---|---|---|---|---|
| svm_rbf | - | +0.007 | 0.484 | 0.969 | 15 |
| ebm | - | -0.003 | 0.799 | 0.969 | 14 |
| rf | - | -0.023 | 0.112 | 0.449 | 15 |
| catboost | - | -0.024 | 0.118 | 0.449 | 15 |
| lightgbm | - | -0.032 | 0.0645 | 0.323 | 15 |
| xgboost | - | -0.033 | 0.0249 | 0.174 | 15 |
| C02_kan_only | best_val | -0.054 | 0.0262 | 0.174 | 15 |
| C01_kan_fourier14 | best_val | -0.066 | 0.0164 | 0.131 | 15 |
| C00_original | best_val | -0.067 | 0.0124 | 0.124 | 15 |
| C02_kan_only | last | -0.103 | 0.000687 | 0.00756 | 15 |
| mlp | - | -0.154 | 0.0128 | 0.124 | 15 |
| C00_original | last | -0.164 | 0.000354 | 0.00425 | 15 |
| C01_kan_fourier14 | last | -0.165 | 0.000262 | 0.00341 | 15 |
| majority | - | -0.252 | 7.35e-08 | 1.03e-06 | 15 |

### Nhánh `keep18` — so sánh cặp AUROC vs `C00_original[last]` (corrected resampled t, Holm trong họ)

| Model | State | ΔAUROC | p | p_Holm | n |
|---|---|---|---|---|---|
| C02_kan_only | last | +0.066 | 0.0508 | 0.102 | 25 |
| C01_kan_fourier14 | last | +0.004 | 0.891 | 0.891 | 25 |

### Nhánh `keep18` — so sánh cặp AUROC vs `C00_original[best_val]` (corrected resampled t, Holm trong họ)

| Model | State | ΔAUROC | p | p_Holm | n |
|---|---|---|---|---|---|
| C02_kan_only | best_val | +0.009 | 0.389 | 0.777 | 25 |
| C01_kan_fourier14 | best_val | -0.002 | 0.931 | 0.931 | 25 |
