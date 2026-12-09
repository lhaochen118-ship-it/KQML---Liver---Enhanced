# E014 — AUROC theo bậc link r (drop18, 5×5 CV, ngưỡng Youden val; tự sinh, không sửa tay)

| Family | r | Model | n | AUROC last [95% CI] | AUROC best_val [95% CI] | Δ vs identity (last) [95% CI] | Δ vs identity (best_val) [95% CI] | median best epoch |
|---|---|---|---|---|---|---|---|---|
| identity | 0 | C02_kan_only | 25 | 0.686 [0.635, 0.736] | 0.707 [0.652, 0.762] | — | — | 17 |
| fourier | 1 | C11_fourier_r1 | 0 | — | — | — | — | nan |
| fourier | 2 | C12_fourier_r2 | 0 | — | — | — | — | nan |
| fourier | 4 | C13_fourier_r4 | 0 | — | — | — | — | nan |
| fourier | 8 | C14_fourier_r8 | 0 | — | — | — | — | nan |
| fourier | 14 | C01_kan_fourier14 | 25 | 0.613 [0.549, 0.678] | 0.694 [0.631, 0.757] | -0.072 [-0.124, -0.021] | -0.013 [-0.056, +0.031] | 11 |
| pqc | 2 | C15_pqc_L1_r2 | 0 | — | — | — | — | nan |
| pqc | 4 | C16_pqc_L3_r4 | 0 | — | — | — | — | nan |
| pqc | 8 | C17_pqc_L7_r8 | 0 | — | — | — | — | nan |
| pqc | 14 | C00_original | 25 | 0.623 [0.554, 0.692] | 0.708 [0.652, 0.765] | -0.062 [-0.120, -0.005] | +0.002 [-0.035, +0.038] | 19 |

Xu hướng (mô tả): Spearman ρ giữa r và AUROC(last) theo từng fold, gộp các family có link tuần hoàn:
