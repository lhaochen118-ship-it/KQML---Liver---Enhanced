# E040 summary (tự sinh bởi `aggregate.py`; thăm dò, synthetic)

Số dòng: 630; unit (family, n, seed): 70

## Test AUROC trung bình qua seed

| family | n | lr | ebm_add | ebm_auto | ebm_matched | ebm_mismatched | pqc_none | pqc_matched | pqc_mismatched | pqc_all2all |
|---|---|---|---|---|---|---|---|---|---|---|
| additive_smooth | 200 | 0.657 | **0.749** | 0.741 | **0.749** | **0.749** | 0.685 | 0.685 | 0.685 | 0.645 |
| additive_smooth | 1000 | 0.679 | **0.826** | 0.822 | **0.826** | **0.826** | 0.820 | 0.820 | 0.820 | 0.779 |
| chain | 200 | 0.570 | 0.601 | 0.673 | **0.729** | 0.603 | 0.579 | 0.657 | 0.581 | 0.556 |
| chain | 1000 | 0.603 | 0.679 | 0.807 | **0.812** | 0.680 | 0.664 | 0.772 | 0.663 | 0.642 |
| pairwise_sparse_high | 200 | 0.575 | 0.611 | 0.606 | **0.622** | 0.605 | 0.560 | 0.567 | 0.566 | 0.567 |
| pairwise_sparse_high | 1000 | 0.594 | 0.670 | 0.667 | **0.674** | 0.670 | 0.656 | 0.635 | 0.627 | 0.625 |
| pairwise_sparse_low | 200 | 0.552 | 0.631 | 0.690 | **0.744** | 0.624 | 0.597 | 0.712 | 0.596 | 0.585 |
| pairwise_sparse_low | 1000 | 0.587 | 0.683 | 0.806 | 0.818 | 0.681 | 0.668 | **0.822** | 0.659 | 0.663 |
| parity3 | 200 | 0.503 | 0.499 | 0.496 | 0.508 | 0.501 | 0.502 | **0.887** | 0.497 | 0.672 |
| parity3 | 1000 | 0.503 | 0.502 | 0.501 | 0.500 | 0.503 | 0.504 | 0.941 | 0.500 | **0.948** |
| star | 200 | 0.554 | 0.615 | 0.683 | **0.727** | 0.602 | 0.587 | 0.700 | 0.570 | 0.562 |
| star | 1000 | 0.601 | 0.690 | 0.799 | **0.808** | 0.690 | 0.686 | 0.789 | 0.669 | 0.687 |
| xor_pairwise | 200 | 0.501 | 0.500 | 0.790 | **0.819** | 0.499 | 0.499 | 0.758 | 0.500 | 0.504 |
| xor_pairwise | 1000 | 0.501 | 0.501 | 0.858 | **0.860** | 0.501 | 0.502 | 0.831 | 0.500 | 0.755 |

## Interaction recovery (AP vs đồ thị thật, thang logit) trung bình qua seed

| family | n | lr | ebm_add | ebm_auto | ebm_matched | ebm_mismatched | pqc_none | pqc_matched | pqc_mismatched | pqc_all2all |
|---|---|---|---|---|---|---|---|---|---|---|
| chain | 200 | 0.26 | 0.28 | 0.57 | 1.00 | 0.17 | 0.27 | 0.89 | 0.20 | 0.21 |
| chain | 1000 | 0.23 | 0.21 | 1.00 | 1.00 | 0.15 | 0.25 | 0.98 | 0.25 | 0.22 |
| pairwise_sparse_high | 200 | 0.11 | 0.12 | 0.20 | 1.00 | 0.09 | 0.09 | 1.00 | 0.09 | 0.13 |
| pairwise_sparse_high | 1000 | 0.18 | 0.12 | 0.13 | 1.00 | 0.10 | 0.10 | 1.00 | 0.18 | 0.10 |
| pairwise_sparse_low | 200 | 0.18 | 0.10 | 0.76 | 1.00 | 0.12 | 0.11 | 1.00 | 0.08 | 0.16 |
| pairwise_sparse_low | 1000 | 0.11 | 0.24 | 1.00 | 1.00 | 0.12 | 0.09 | 1.00 | 0.09 | 0.16 |
| parity3 | 200 | 0.16 | 0.15 | 0.22 | 1.00 | 0.10 | 0.15 | 1.00 | 0.13 | 0.58 |
| parity3 | 1000 | 0.16 | 0.23 | 0.11 | 1.00 | 0.12 | 0.23 | 1.00 | 0.11 | 1.00 |
| star | 200 | 0.17 | 0.26 | 0.66 | 1.00 | 0.16 | 0.29 | 0.98 | 0.14 | 0.27 |
| star | 1000 | 0.27 | 0.24 | 1.00 | 1.00 | 0.15 | 0.27 | 1.00 | 0.21 | 0.40 |
| xor_pairwise | 200 | 0.19 | 0.24 | 1.00 | 1.00 | 0.14 | 0.14 | 1.00 | 0.14 | 0.12 |
| xor_pairwise | 1000 | 0.21 | 0.12 | 1.00 | 1.00 | 0.14 | 0.24 | 1.00 | 0.13 | 0.73 |

## Contrast cặp qua seed (ΔAUROC = A − B; dấu dương / số seed; paired t, không hiệu chỉnh)

| family | n | A − B | mean Δ | +/n | p |
|---|---|---|---|---|---|
| additive_smooth | 200 | pqc_matched − pqc_mismatched | +0.000 | 0/5 | nan |
| additive_smooth | 200 | pqc_matched − pqc_none | +0.000 | 0/5 | nan |
| additive_smooth | 200 | pqc_matched − pqc_all2all | +0.040 | 3/5 | 0.26 |
| additive_smooth | 200 | pqc_matched − ebm_matched | -0.063 | 2/5 | 0.156 |
| additive_smooth | 200 | ebm_matched − ebm_mismatched | +0.000 | 0/5 | nan |
| additive_smooth | 200 | pqc_none − ebm_add | -0.063 | 2/5 | 0.156 |
| additive_smooth | 1000 | pqc_matched − pqc_mismatched | +0.000 | 0/5 | nan |
| additive_smooth | 1000 | pqc_matched − pqc_none | +0.000 | 0/5 | nan |
| additive_smooth | 1000 | pqc_matched − pqc_all2all | +0.041 | 5/5 | 0.0103 |
| additive_smooth | 1000 | pqc_matched − ebm_matched | -0.006 | 1/5 | 0.349 |
| additive_smooth | 1000 | ebm_matched − ebm_mismatched | +0.000 | 0/5 | nan |
| additive_smooth | 1000 | pqc_none − ebm_add | -0.006 | 1/5 | 0.349 |
| chain | 200 | pqc_matched − pqc_mismatched | +0.077 | 4/5 | 0.0737 |
| chain | 200 | pqc_matched − pqc_none | +0.078 | 5/5 | 0.111 |
| chain | 200 | pqc_matched − pqc_all2all | +0.102 | 5/5 | 0.0242 |
| chain | 200 | pqc_matched − ebm_matched | -0.072 | 0/5 | 0.0379 |
| chain | 200 | ebm_matched − ebm_mismatched | +0.126 | 5/5 | 0.000154 |
| chain | 200 | pqc_none − ebm_add | -0.022 | 3/5 | 0.402 |
| chain | 1000 | pqc_matched − pqc_mismatched | +0.108 | 5/5 | 0.00171 |
| chain | 1000 | pqc_matched − pqc_none | +0.107 | 5/5 | 0.000221 |
| chain | 1000 | pqc_matched − pqc_all2all | +0.129 | 5/5 | 0.000284 |
| chain | 1000 | pqc_matched − ebm_matched | -0.040 | 0/5 | 2.22e-05 |
| chain | 1000 | ebm_matched − ebm_mismatched | +0.132 | 5/5 | 2.47e-06 |
| chain | 1000 | pqc_none − ebm_add | -0.014 | 3/5 | 0.255 |
| pairwise_sparse_high | 200 | pqc_matched − pqc_mismatched | +0.001 | 3/5 | 0.91 |
| pairwise_sparse_high | 200 | pqc_matched − pqc_none | +0.007 | 3/5 | 0.409 |
| pairwise_sparse_high | 200 | pqc_matched − pqc_all2all | -0.000 | 2/5 | 0.998 |
| pairwise_sparse_high | 200 | pqc_matched − ebm_matched | -0.054 | 0/5 | 0.00297 |
| pairwise_sparse_high | 200 | ebm_matched − ebm_mismatched | +0.017 | 4/5 | 0.0437 |
| pairwise_sparse_high | 200 | pqc_none − ebm_add | -0.051 | 0/5 | 0.0261 |
| pairwise_sparse_high | 1000 | pqc_matched − pqc_mismatched | +0.008 | 4/5 | 0.376 |
| pairwise_sparse_high | 1000 | pqc_matched − pqc_none | -0.021 | 1/5 | 0.234 |
| pairwise_sparse_high | 1000 | pqc_matched − pqc_all2all | +0.010 | 4/5 | 0.552 |
| pairwise_sparse_high | 1000 | pqc_matched − ebm_matched | -0.039 | 0/5 | 0.0369 |
| pairwise_sparse_high | 1000 | ebm_matched − ebm_mismatched | +0.004 | 5/5 | 0.00174 |
| pairwise_sparse_high | 1000 | pqc_none − ebm_add | -0.014 | 2/5 | 0.254 |
| pairwise_sparse_low | 200 | pqc_matched − pqc_mismatched | +0.115 | 5/5 | 0.0209 |
| pairwise_sparse_low | 200 | pqc_matched − pqc_none | +0.115 | 5/5 | 0.0127 |
| pairwise_sparse_low | 200 | pqc_matched − pqc_all2all | +0.127 | 5/5 | 0.0182 |
| pairwise_sparse_low | 200 | pqc_matched − ebm_matched | -0.033 | 2/5 | 0.336 |
| pairwise_sparse_low | 200 | ebm_matched − ebm_mismatched | +0.121 | 5/5 | 0.000564 |
| pairwise_sparse_low | 200 | pqc_none − ebm_add | -0.034 | 0/5 | 0.0123 |
| pairwise_sparse_low | 1000 | pqc_matched − pqc_mismatched | +0.162 | 5/5 | 6.4e-05 |
| pairwise_sparse_low | 1000 | pqc_matched − pqc_none | +0.154 | 5/5 | 6.57e-06 |
| pairwise_sparse_low | 1000 | pqc_matched − pqc_all2all | +0.159 | 5/5 | 0.000856 |
| pairwise_sparse_low | 1000 | pqc_matched − ebm_matched | +0.003 | 4/5 | 0.243 |
| pairwise_sparse_low | 1000 | ebm_matched − ebm_mismatched | +0.137 | 5/5 | 2.2e-06 |
| pairwise_sparse_low | 1000 | pqc_none − ebm_add | -0.015 | 0/5 | 0.0378 |
| parity3 | 200 | pqc_matched − pqc_mismatched | +0.389 | 5/5 | 1.71e-06 |
| parity3 | 200 | pqc_matched − pqc_none | +0.385 | 5/5 | 2.8e-06 |
| parity3 | 200 | pqc_matched − pqc_all2all | +0.215 | 3/5 | 0.0836 |
| parity3 | 200 | pqc_matched − ebm_matched | +0.379 | 5/5 | 1.19e-05 |
| parity3 | 200 | ebm_matched − ebm_mismatched | +0.007 | 3/5 | 0.392 |
| parity3 | 200 | pqc_none − ebm_add | +0.003 | 3/5 | 0.333 |
| parity3 | 1000 | pqc_matched − pqc_mismatched | +0.442 | 5/5 | 1.01e-07 |
| parity3 | 1000 | pqc_matched − pqc_none | +0.437 | 5/5 | 2.42e-07 |
| parity3 | 1000 | pqc_matched − pqc_all2all | -0.006 | 1/5 | 0.113 |
| parity3 | 1000 | pqc_matched − ebm_matched | +0.441 | 5/5 | 1.58e-07 |
| parity3 | 1000 | ebm_matched − ebm_mismatched | -0.003 | 2/5 | 0.283 |
| parity3 | 1000 | pqc_none − ebm_add | +0.002 | 3/5 | 0.523 |
| star | 200 | pqc_matched − pqc_mismatched | +0.130 | 5/5 | 0.000116 |
| star | 200 | pqc_matched − pqc_none | +0.113 | 5/5 | 0.0129 |
| star | 200 | pqc_matched − pqc_all2all | +0.137 | 5/5 | 0.00126 |
| star | 200 | pqc_matched − ebm_matched | -0.027 | 1/5 | 0.289 |
| star | 200 | ebm_matched − ebm_mismatched | +0.125 | 5/5 | 0.000267 |
| star | 200 | pqc_none − ebm_add | -0.028 | 0/5 | 0.00885 |
| star | 1000 | pqc_matched − pqc_mismatched | +0.119 | 5/5 | 5.91e-05 |
| star | 1000 | pqc_matched − pqc_none | +0.103 | 5/5 | 1.19e-05 |
| star | 1000 | pqc_matched − pqc_all2all | +0.102 | 5/5 | 0.00929 |
| star | 1000 | pqc_matched − ebm_matched | -0.020 | 0/5 | 0.0136 |
| star | 1000 | ebm_matched − ebm_mismatched | +0.118 | 5/5 | 9.63e-06 |
| star | 1000 | pqc_none − ebm_add | -0.004 | 2/5 | 0.386 |
| xor_pairwise | 200 | pqc_matched − pqc_mismatched | +0.258 | 5/5 | 0.00031 |
| xor_pairwise | 200 | pqc_matched − pqc_none | +0.259 | 5/5 | 0.00022 |
| xor_pairwise | 200 | pqc_matched − pqc_all2all | +0.254 | 5/5 | 0.000348 |
| xor_pairwise | 200 | pqc_matched − ebm_matched | -0.061 | 0/5 | 0.0472 |
| xor_pairwise | 200 | ebm_matched − ebm_mismatched | +0.320 | 5/5 | 7.19e-08 |
| xor_pairwise | 200 | pqc_none − ebm_add | -0.001 | 2/5 | 0.522 |
| xor_pairwise | 1000 | pqc_matched − pqc_mismatched | +0.330 | 5/5 | 7.92e-07 |
| xor_pairwise | 1000 | pqc_matched − pqc_none | +0.329 | 5/5 | 9.21e-07 |
| xor_pairwise | 1000 | pqc_matched − pqc_all2all | +0.076 | 5/5 | 0.0315 |
| xor_pairwise | 1000 | pqc_matched − ebm_matched | -0.029 | 0/5 | 0.000154 |
| xor_pairwise | 1000 | ebm_matched − ebm_mismatched | +0.359 | 5/5 | 6.08e-08 |
| xor_pairwise | 1000 | pqc_none − ebm_add | +0.001 | 4/5 | 0.832 |
