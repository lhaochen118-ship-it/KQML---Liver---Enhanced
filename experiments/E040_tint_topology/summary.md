# E040 summary (tự sinh bởi `aggregate.py`; thăm dò, synthetic)

Số dòng: 225; unit (family, n, seed): 25

## Test AUROC trung bình qua seed

| family | n | lr | ebm_add | ebm_auto | ebm_matched | ebm_mismatched | pqc_none | pqc_matched | pqc_mismatched | pqc_all2all |
|---|---|---|---|---|---|---|---|---|---|---|
| chain | 200 | 0.570 | 0.601 | 0.673 | **0.729** | 0.603 | 0.579 | 0.657 | 0.581 | 0.556 |
| pairwise_sparse_high | 200 | 0.575 | 0.611 | 0.606 | **0.622** | 0.605 | 0.560 | 0.567 | 0.566 | 0.567 |
| pairwise_sparse_high | 1000 | 0.578 | 0.668 | 0.664 | **0.675** | 0.669 | 0.625 | 0.646 | 0.634 | 0.646 |
| pairwise_sparse_low | 200 | 0.552 | 0.631 | 0.690 | **0.744** | 0.624 | 0.597 | 0.712 | 0.596 | 0.585 |
| star | 200 | 0.554 | 0.615 | 0.683 | **0.727** | 0.602 | 0.587 | 0.700 | 0.570 | 0.562 |
| star | 1000 | 0.591 | 0.680 | 0.804 | **0.814** | 0.681 | 0.687 | 0.800 | 0.691 | 0.777 |
| xor_pairwise | 200 | 0.502 | 0.500 | 0.788 | **0.819** | 0.498 | 0.497 | 0.741 | 0.499 | 0.505 |

## Interaction recovery (AP vs đồ thị thật, thang logit) trung bình qua seed

| family | n | lr | ebm_add | ebm_auto | ebm_matched | ebm_mismatched | pqc_none | pqc_matched | pqc_mismatched | pqc_all2all |
|---|---|---|---|---|---|---|---|---|---|---|
| chain | 200 | 0.26 | 0.28 | 0.57 | 1.00 | 0.17 | 0.27 | 0.89 | 0.20 | 0.21 |
| pairwise_sparse_high | 200 | 0.11 | 0.12 | 0.20 | 1.00 | 0.09 | 0.09 | 1.00 | 0.09 | 0.13 |
| pairwise_sparse_high | 1000 | 0.05 | 0.07 | 0.09 | 1.00 | 0.10 | 0.14 | 1.00 | 0.50 | 0.06 |
| pairwise_sparse_low | 200 | 0.18 | 0.10 | 0.76 | 1.00 | 0.12 | 0.11 | 1.00 | 0.08 | 0.16 |
| star | 200 | 0.17 | 0.26 | 0.66 | 1.00 | 0.16 | 0.29 | 0.98 | 0.14 | 0.27 |
| star | 1000 | 0.11 | 0.11 | 1.00 | 1.00 | 0.16 | 0.37 | 1.00 | 0.27 | 1.00 |
| xor_pairwise | 200 | 0.20 | 0.12 | 1.00 | 1.00 | 0.15 | 0.11 | 1.00 | 0.13 | 0.13 |

## Contrast cặp qua seed (ΔAUROC = A − B; dấu dương / số seed; paired t, không hiệu chỉnh)

| family | n | A − B | mean Δ | +/n | p |
|---|---|---|---|---|---|
| chain | 200 | pqc_matched − pqc_mismatched | +0.077 | 4/5 | 0.0737 |
| chain | 200 | pqc_matched − pqc_none | +0.078 | 5/5 | 0.111 |
| chain | 200 | pqc_matched − pqc_all2all | +0.102 | 5/5 | 0.0242 |
| chain | 200 | pqc_matched − ebm_matched | -0.072 | 0/5 | 0.0379 |
| chain | 200 | ebm_matched − ebm_mismatched | +0.126 | 5/5 | 0.000154 |
| chain | 200 | pqc_none − ebm_add | -0.022 | 3/5 | 0.402 |
| pairwise_sparse_high | 200 | pqc_matched − pqc_mismatched | +0.001 | 3/5 | 0.91 |
| pairwise_sparse_high | 200 | pqc_matched − pqc_none | +0.007 | 3/5 | 0.409 |
| pairwise_sparse_high | 200 | pqc_matched − pqc_all2all | -0.000 | 2/5 | 0.998 |
| pairwise_sparse_high | 200 | pqc_matched − ebm_matched | -0.054 | 0/5 | 0.00297 |
| pairwise_sparse_high | 200 | ebm_matched − ebm_mismatched | +0.017 | 4/5 | 0.0437 |
| pairwise_sparse_high | 200 | pqc_none − ebm_add | -0.051 | 0/5 | 0.0261 |
| pairwise_sparse_low | 200 | pqc_matched − pqc_mismatched | +0.115 | 5/5 | 0.0209 |
| pairwise_sparse_low | 200 | pqc_matched − pqc_none | +0.115 | 5/5 | 0.0127 |
| pairwise_sparse_low | 200 | pqc_matched − pqc_all2all | +0.127 | 5/5 | 0.0182 |
| pairwise_sparse_low | 200 | pqc_matched − ebm_matched | -0.033 | 2/5 | 0.336 |
| pairwise_sparse_low | 200 | ebm_matched − ebm_mismatched | +0.121 | 5/5 | 0.000564 |
| pairwise_sparse_low | 200 | pqc_none − ebm_add | -0.034 | 0/5 | 0.0123 |
| star | 200 | pqc_matched − pqc_mismatched | +0.130 | 5/5 | 0.000116 |
| star | 200 | pqc_matched − pqc_none | +0.113 | 5/5 | 0.0129 |
| star | 200 | pqc_matched − pqc_all2all | +0.137 | 5/5 | 0.00126 |
| star | 200 | pqc_matched − ebm_matched | -0.027 | 1/5 | 0.289 |
| star | 200 | ebm_matched − ebm_mismatched | +0.125 | 5/5 | 0.000267 |
| star | 200 | pqc_none − ebm_add | -0.028 | 0/5 | 0.00885 |
| xor_pairwise | 200 | pqc_matched − pqc_mismatched | +0.242 | 3/3 | 0.0212 |
| xor_pairwise | 200 | pqc_matched − pqc_none | +0.244 | 3/3 | 0.0173 |
| xor_pairwise | 200 | pqc_matched − pqc_all2all | +0.236 | 3/3 | 0.0218 |
| xor_pairwise | 200 | pqc_matched − ebm_matched | -0.078 | 0/3 | 0.156 |
| xor_pairwise | 200 | ebm_matched − ebm_mismatched | +0.321 | 3/3 | 0.000275 |
| xor_pairwise | 200 | pqc_none − ebm_add | -0.002 | 1/3 | 0.531 |
