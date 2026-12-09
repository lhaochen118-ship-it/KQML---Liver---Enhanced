# P2 tables (tự sinh bởi `aggregate_p2.py`; không sửa tay)

Mean [95% CI corrected-resampled-t] trên outer folds (5×5, seed 2026). Ngưỡng: `thr_val_youden` = Youden J trên validation (KQML) / inner OOF (baselines).


## Nhánh `drop18` — ngưỡng Youden (val)

| Họ | Model | State | n | AUROC | AUPRC | Bal.Acc | MCC | Sens | Spec | Brier | s/fold |
|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | svm_rbf | - | 20 | 0.773 [0.728, 0.819] | 0.907 | 0.729 [0.694, 0.763] | 0.413 | 0.568 | 0.889 | 0.162 | 2.1 |
| baseline | ebm | - | 19 | 0.766 [0.728, 0.805] | 0.906 | 0.712 [0.674, 0.749] | 0.381 | 0.576 | 0.847 | 0.165 | 95.2 |
| baseline | logreg | - | 20 | 0.766 [0.729, 0.803] | 0.909 | 0.722 [0.686, 0.758] | 0.401 | 0.560 | 0.884 | 0.202 | 3.8 |
| baseline | catboost | - | 20 | 0.759 [0.710, 0.808] | 0.904 | 0.705 [0.667, 0.743] | 0.370 | 0.574 | 0.836 | 0.194 | 7.5 |
| baseline | rf | - | 20 | 0.755 [0.712, 0.798] | 0.906 | 0.705 [0.656, 0.754] | 0.368 | 0.602 | 0.808 | 0.182 | 23.8 |
| baseline | xgboost | - | 20 | 0.747 [0.698, 0.796] | 0.898 | 0.685 [0.635, 0.735] | 0.335 | 0.572 | 0.798 | 0.174 | 6.7 |
| baseline | lightgbm | - | 20 | 0.746 [0.699, 0.793] | 0.899 | 0.695 [0.650, 0.741] | 0.353 | 0.566 | 0.825 | 0.204 | 2.9 |
| kqml | C00_original | best_val | 8 | 0.705 [0.632, 0.778] | 0.874 | 0.647 [0.574, 0.720] | 0.273 | 0.502 | 0.793 | 0.228 | 26.3 |
| kqml | C00_original | last | 8 | 0.627 [0.552, 0.701] | 0.811 | 0.592 [0.533, 0.652] | 0.181 | 0.619 | 0.565 | 0.232 | 26.3 |
| baseline | mlp | - | 20 | 0.613 [0.490, 0.735] | 0.816 | 0.576 [0.509, 0.642] | 0.151 | 0.464 | 0.687 | 0.217 | 1.4 |
| baseline | majority | - | 20 | 0.500 [0.500, 0.500] | 0.727 | 0.500 [0.500, 0.500] | 0.000 | 1.000 | 0.000 | 0.198 | 0.1 |

### Nhánh `drop18` — ngưỡng 0.5 (như paper gốc)

| Họ | Model | State | Acc | Sens | Spec | Bal.Acc | F1 |
|---|---|---|---|---|---|---|---|
| baseline | logreg | - | 0.648 | 0.574 | 0.844 | 0.709 | 0.703 |
| baseline | catboost | - | 0.692 | 0.680 | 0.722 | 0.701 | 0.762 |
| baseline | lightgbm | - | 0.674 | 0.660 | 0.710 | 0.685 | 0.745 |
| baseline | rf | - | 0.703 | 0.743 | 0.594 | 0.669 | 0.782 |
| kqml | C00_original | best_val | 0.629 | 0.601 | 0.706 | 0.653 | 0.701 |
| kqml | C00_original | last | 0.681 | 0.809 | 0.336 | 0.573 | 0.786 |
| baseline | svm_rbf | - | 0.733 | 0.932 | 0.200 | 0.566 | 0.835 |
| baseline | xgboost | - | 0.719 | 0.928 | 0.163 | 0.545 | 0.827 |
| baseline | ebm | - | 0.722 | 0.935 | 0.155 | 0.545 | 0.830 |
| baseline | mlp | - | 0.646 | 0.789 | 0.265 | 0.527 | 0.733 |
| baseline | majority | - | 0.727 | 1.000 | 0.000 | 0.500 | 0.842 |

### Nhánh `drop18` — so sánh cặp AUROC vs `logreg[-]` (corrected resampled t, Holm trong họ)

| Model | State | ΔAUROC | p | p_Holm | n |
|---|---|---|---|---|---|
| svm_rbf | - | +0.007 | 0.589 | 1 | 20 |
| ebm | - | +0.002 | 0.877 | 1 | 19 |
| catboost | - | -0.007 | 0.73 | 1 | 20 |
| rf | - | -0.011 | 0.502 | 1 | 20 |
| xgboost | - | -0.019 | 0.326 | 1 | 20 |
| lightgbm | - | -0.020 | 0.287 | 1 | 20 |
| C00_original | best_val | -0.064 | 0.0935 | 0.654 | 8 |
| C00_original | last | -0.142 | 0.00494 | 0.0445 | 8 |
| mlp | - | -0.153 | 0.0185 | 0.148 | 20 |
| majority | - | -0.266 | 5.2e-12 | 5.2e-11 | 20 |

### Nhánh `drop18` — so sánh cặp AUROC vs `C00_original[last]` (corrected resampled t, Holm trong họ)

| Model | State | ΔAUROC | p | p_Holm | n |
|---|---|---|---|---|---|
| C00_original | best_val | +0.078 | 0.0941 | 0.0941 | 8 |
