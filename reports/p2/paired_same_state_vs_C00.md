# Ablation vs C00_original cùng state (tự sinh bởi `contrasts_same_state.py`)

ΔAUROC = config − C00 trên cùng fold; corrected resampled t; Holm trong (branch, state); TOST equivalence ±0.05 (90% CI).

| Branch | State | Model | n | ΔAUROC | 90% CI | p | p_Holm | Tương đương ±0.05 |
|---|---|---|---|---|---|---|---|---|
| drop18 | best_val | C05_raw_features | 25 | +0.014 | [-0.038, +0.065] | 0.649 | 1 | không |
| drop18 | best_val | C06_no_xcosx | 25 | +0.004 | [-0.052, +0.060] | 0.898 | 1 | không |
| drop18 | best_val | C03_no_class_weights | 25 | +0.001 | [-0.004, +0.006] | 0.815 | 1 | có |
| drop18 | best_val | C10_val_frac_0.2 | 25 | -0.000 | [-0.047, +0.046] | 0.988 | 1 | có |
| drop18 | best_val | C02_kan_only | 25 | -0.002 | [-0.032, +0.029] | 0.931 | 1 | có |
| drop18 | best_val | C09_pqc3q_zz_cnot | 25 | -0.004 | [-0.039, +0.031] | 0.845 | 1 | có |
| drop18 | best_val | C08_pqc2q_zz_cnot | 25 | -0.007 | [-0.035, +0.022] | 0.68 | 1 | có |
| drop18 | best_val | C04_per_sample_weights | 25 | -0.011 | [-0.055, +0.034] | 0.679 | 1 | không |
| drop18 | best_val | C01_kan_fourier14 | 25 | -0.014 | [-0.041, +0.012] | 0.37 | 1 | có |
| drop18 | best_val | C07_mlp_backbone_pqc | 25 | -0.031 | [-0.065, +0.003] | 0.133 | 1 | không |
| drop18 | last | C02_kan_only | 25 | +0.062 | [+0.014, +0.110] | 0.0357 | 0.357 | không |
| drop18 | last | C07_mlp_backbone_pqc | 25 | +0.014 | [-0.063, +0.091] | 0.762 | 1 | không |
| drop18 | last | C09_pqc3q_zz_cnot | 25 | +0.004 | [-0.066, +0.074] | 0.925 | 1 | không |
| drop18 | last | C06_no_xcosx | 25 | +0.003 | [-0.069, +0.074] | 0.949 | 1 | không |
| drop18 | last | C04_per_sample_weights | 25 | -0.002 | [-0.065, +0.061] | 0.958 | 1 | không |
| drop18 | last | C03_no_class_weights | 25 | -0.003 | [-0.037, +0.031] | 0.885 | 1 | có |
| drop18 | last | C01_kan_fourier14 | 25 | -0.010 | [-0.062, +0.042] | 0.753 | 1 | không |
| drop18 | last | C05_raw_features | 25 | -0.014 | [-0.080, +0.051] | 0.71 | 1 | không |
| drop18 | last | C10_val_frac_0.2 | 25 | -0.015 | [-0.077, +0.046] | 0.676 | 1 | không |
| drop18 | last | C08_pqc2q_zz_cnot | 25 | -0.017 | [-0.069, +0.036] | 0.592 | 1 | không |
| keep18 | best_val | C02_kan_only | 25 | +0.009 | [-0.009, +0.028] | 0.389 | 0.777 | có |
| keep18 | best_val | C01_kan_fourier14 | 25 | -0.002 | [-0.042, +0.038] | 0.931 | 0.931 | có |
| keep18 | last | C02_kan_only | 25 | +0.066 | [+0.011, +0.121] | 0.0508 | 0.102 | không |
| keep18 | last | C01_kan_fourier14 | 25 | +0.004 | [-0.044, +0.052] | 0.891 | 0.891 | không |
