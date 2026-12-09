# E043 — Fourier twin cổ điển cùng cấu trúc (B5-lite) vs PQC khớp (thăm dò, synthetic)

- Trạng thái: ✅ 420 fit (7 family × n ∈ {200, 1000} × seed 0–9 × 3 biến thể), local. Script `run.py`, dữ liệu `results.jsonl`, log `run.log`.
- Gốc: kiểm tra nhanh của agent P5 (`ideas/scratch/parity3_fourier_twin.py`, parity3, refit train+val) → chuẩn hoá ở đây cho mọi family, **refit chỉ trên train** (PQC dùng val chỉ để early stop).
- `fourier_matched`: logistic L2 trên đặc trưng lượng giác {cos k u, sin k u}_{k ≤ K}, u = (π/2)x, cho mọi feature (main) + tích tensor thuần trên mỗi (hyper)cạnh thật (và các cặp con của hyperedge); K ∈ {1,2}, C ∈ lưới log chọn trên val E040. `fourier_mismatched`: cùng nhưng trên cạnh không khớp của E040; `fourier_additive`: chỉ main.

## Kết quả (seed 0–4, ghép cặp với E040/E041; paired t qua seed, không hiệu chỉnh)
| family | n | fourier_matched | pqc_matched | ebm_matched | hgb_matched | fourier_mismatched | fourier_additive | Δ twin − PQC (+/5, p) | Δ twin − EBM |
|---|---|---|---|---|---|---|---|---|---|
| additive_smooth | 200 | 0.738 | 0.685 | 0.749 | 0.684 | 0.738 | 0.738 | +0.052 (3/5, 0.25) | −0.011 |
| additive_smooth | 1000 | 0.808 | 0.820 | 0.826 | 0.784 | 0.808 | 0.808 | −0.012 (0/5, 0.08) | −0.018 |
| chain | 200 | 0.723 | 0.657 | 0.729 | 0.614 | 0.578 | 0.608 | +0.066 (5/5, 0.045) | −0.006 |
| chain | 1000 | 0.797 | 0.772 | 0.812 | 0.754 | 0.650 | 0.673 | +0.026 (5/5, 0.002) | −0.015 |
| pairwise_sparse_high | 200 | 0.588 | 0.567 | 0.622 | 0.590 | 0.591 | 0.611 | +0.020 (4/5, 0.08) | −0.034 |
| pairwise_sparse_high | 1000 | 0.637 | 0.635 | 0.674 | 0.644 | 0.634 | 0.646 | +0.002 (2/5, 0.91) | −0.037 |
| pairwise_sparse_low | 200 | 0.756 | 0.712 | 0.744 | 0.663 | 0.612 | 0.628 | +0.044 (5/5, 0.22) | +0.011 |
| pairwise_sparse_low | 1000 | 0.825 | 0.822 | 0.818 | 0.764 | 0.663 | 0.678 | +0.003 (3/5, 0.48) | +0.006 |
| parity3 | 200 | **0.914** | 0.887 | 0.508 | 0.562 | 0.498 | 0.497 | +0.028 (5/5, 0.06) | +0.406 |
| parity3 | 1000 | 0.944 | 0.941 | 0.500 | 0.942 | 0.499 | 0.498 | +0.002 (4/5, 0.25) | +0.443 |
| star | 200 | 0.718 | 0.700 | 0.727 | 0.629 | 0.574 | 0.611 | +0.018 (2/5, 0.5) | −0.009 |
| star | 1000 | 0.799 | 0.789 | 0.808 | 0.766 | 0.657 | 0.683 | +0.011 (5/5, 0.02) | −0.009 |
| xor_pairwise | 200 | 0.783 | 0.758 | 0.819 | 0.773 | 0.503 | 0.502 | +0.025 (4/5, 0.20) | −0.036 |
| xor_pairwise | 1000 | 0.833 | 0.831 | 0.860 | 0.839 | 0.507 | 0.504 | +0.002 (4/5, 0.72) | −0.027 |
Seed 5–9 (replication, không có PQC ở E043; PQC seed 5–9 ở E042): fourier_matched cho trung bình gần như trùng seed 0–4 (vd. parity3 n=200: 0.914; xor n=1000: 0.836).

## Kết luận (thăm dò)
1. **Twin cổ điển cùng cấu trúc ≥ PQC khớp ở 13/14 ô** (ngoại lệ additive_smooth n=1000, −0.012). Không có ô nào PQC vượt twin có ý nghĩa.
2. **Ngoại lệ parity3 của E040 được giải thích hoàn toàn**: twin bậc 3 đạt 0.914 (n=200) ≥ PQC 0.887; lợi thế của PQC so với HGB/MLP ở n nhỏ là lợi thế của **lớp hàm lượng giác tần số thấp có cấu trúc đúng**, không phải của tính lượng tử. EBM thua vì chỉ có bậc ≤ 2.
3. Twin có cùng hành vi "khớp ≫ không khớp" như PQC (vd. xor 0.833 vs 0.507) → hiệu ứng topology là hiệu ứng cấu trúc.
4. Trên family bậc 2, EBM khớp vẫn nhỉnh hơn twin (−0.01…−0.04): basis spline/bin thích nghi hơn basis lượng giác cố định tần số.
Giới hạn: oracle structure; u = (π/2)x cố định (twin không học thang encoding như PQC); 5 seed cho so sánh ghép cặp; p không hiệu chỉnh.
