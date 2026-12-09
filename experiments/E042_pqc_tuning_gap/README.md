# E042 — Robustness của F-011: tune PQC có đóng được khoảng cách với EBM cùng cặp? (thăm dò, synthetic)

- Trạng thái: ✅ 40/40 unit (Kaggle), **seed mới 5–9** (replication held-out của E040), 4 family × n ∈ {200, 1000}.
- `pqc_matched_tuned`: lưới n_layers ∈ {1,2,3,4} × lr ∈ {0.01, 0.05}, ≤ 400 epoch, early stop trên val; chọn cấu hình theo **val AUROC** (không nhìn test). Đối chứng: cấu hình mặc định E040 (L=2, lr=0.05), "test-oracle" (cấu hình tốt nhất theo test — cận trên lạc quan, *không* phải thủ tục hợp lệ), `ebm_matched`, `ebm_auto`; twin Fourier từ E043 (cùng seed).
- Script `run.py`; dữ liệu `runs/*.jsonl` (10 fit/unit).

## Kết quả (test AUROC trung bình 5 seed; paired t qua seed, không hiệu chỉnh)
| family | n | PQC tuned | PQC mặc định | PQC test-oracle | ebm_matched | Fourier twin | tuned − ebm_matched (+/5, p) | tuned − twin (+/5) |
|---|---|---|---|---|---|---|---|---|
| chain | 200 | 0.653 | 0.598 | 0.668 | 0.729 | 0.715 | −0.076 (0/5, 0.005) | −0.062 (0/5) |
| chain | 1000 | 0.776 | 0.773 | 0.782 | 0.811 | 0.802 | −0.035 (0/5, 0.004) | −0.026 (0/5) |
| pairwise_sparse_low | 200 | 0.717 | 0.696 | 0.722 | 0.715 | 0.722 | +0.002 (3/5, 0.92) | −0.005 (2/5) |
| pairwise_sparse_low | 1000 | 0.802 | 0.797 | 0.807 | 0.808 | 0.803 | −0.005 (2/5, 0.39) | −0.000 (3/5) |
| star | 200 | 0.680 | 0.602 | 0.705 | 0.742 | 0.726 | −0.061 (0/5, 0.048) | −0.046 (0/5) |
| star | 1000 | 0.795 | 0.790 | 0.799 | 0.810 | 0.795 | −0.015 (2/5, 0.13) | +0.001 (2/5) |
| xor_pairwise | 200 | 0.799 | 0.753 | 0.805 | 0.836 | 0.799 | −0.036 (0/5, 0.0007) | +0.000 (2/5) |
| xor_pairwise | 1000 | 0.833 | 0.831 | 0.836 | 0.861 | 0.836 | −0.028 (0/5, 8e−5) | −0.003 (1/5) |
Cấu hình được chọn (40 unit): L=3 lr .05 ×9, L=1 lr .05 ×8, L=4 lr .05 ×7, L=3 lr .01 ×5, L=2 ×8, khác ×3 — không có cấu hình trội.

## Kết luận (thăm dò)
1. Tuning giúp PQC ở n nhỏ (+0.02…+0.08 so với mặc định), nhưng **không đóng khoảng cách với EBM cùng cặp** ở chain/star/xor (0/5 seed PQC hơn ở 5/8 ô); ngay cả cận trên test-oracle vẫn dưới EBM. Ngang EBM ở pairwise_sparse_low.
2. PQC tuned ≈ Fourier twin cùng cấu trúc ở n = 1000 (|Δ| ≤ 0.026) và ≤ twin ở n = 200 (chain/star) — nhất quán với "PQC ≈ một mô hình lượng giác cùng support, tham số hoá kém hiệu quả hơn ở n nhỏ".
3. Replication seed 5–9 tái hiện hướng của E040 (seed 0–4). F-011 đứng vững trước phản biện "PQC chưa được tune".
