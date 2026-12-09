# E041 — Đối chứng cổ điển bậc ≥ 3 cho E040 (thăm dò, synthetic)

- Trạng thái: ✅ 70/70 unit (Kaggle; 2 unit chạy lại sau khi sửa lỗi regex orchestrator). Cùng task/split/test với E040 (seed 0–4).
- Mô hình: `hgb` (HistGradientBoosting, depth ∈ {2,3,4,6} × lr ∈ {0.05, 0.1} chọn trên val E040), `hgb_matched` (giới hạn vào feature của đồ thị thật — oracle tương tự `pqc_matched`), `mlp` (64-64, alpha chọn trên val). Refit chỉ trên train (cùng ngân sách dữ liệu với PQC). Script: `run.py`; dữ liệu: `runs/*.jsonl`.

## Kết quả (test AUROC trung bình 5 seed)
| family | n | pqc_matched | hgb_matched | hgb | mlp | ebm_matched |
|---|---|---|---|---|---|---|
| parity3 | 200 | **0.887** | 0.562 | 0.499 | 0.511 | 0.508 |
| parity3 | 1000 | 0.941 | **0.942** | 0.555 | 0.658 | 0.500 |
| chain | 1000 | 0.772 | 0.754 | 0.744 | 0.716 | **0.812** |
| xor_pairwise | 1000 | 0.831 | **0.839** | 0.811 | 0.703 | **0.860** |
(đầy đủ: bảng trong `experiments/E043_fourier_twin/README.md`)

- parity3 n = 1000: cây giới hạn vào 3 feature thật bắt kịp PQC → lợi thế ở n lớn là do cấu trúc (oracle), không do mạch.
- parity3 n = 200: PQC ≫ HGB/MLP — một lợi thế sample-efficiency *so với các học viên cổ điển dạng cây/MLP*; E043 kiểm tra nó bằng twin Fourier cùng cấu trúc.
- Trên family bậc 2, PQC khớp thường ≥ HGB khớp nhưng ≤ EBM khớp.
