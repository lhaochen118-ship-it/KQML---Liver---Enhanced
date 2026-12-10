# Method Registry

| ID | Phương pháp | Trạng thái | Ghi chú |
|---|---|---|---|
| M-orig | KQML-Liver gốc: IterativeImputer → StandardScaler → PCA(7)‖FA(7)‖LDA(1) → x·cos x·0.502π → KAN[15,16,8,1] (grid 7, k 3) → PQC 1 qubit (QAOAEmbedding 13 + BasicEntangler 2) → Linear → sigmoid; ENS weights (β 0.99, γ 4.5) × Focal (α 0.3, γ 1); Adam 1e-3, batch 32, 223 epochs, không early stopping | Implemented (gốc); **tái lập chính xác** (E010, F-005: TP81/FN0/TN10/FP20, AUROC 0.6996); CV 5×5 kém LR (F-010, H-S02) | PF-01..PF-09; `original/notebooks/kqml-liver.ipynb`; `src/kqml/` |
| M-orig-deq | M-orig với PQC thay bằng trig-poly link bậc 14 (exact dequantization, FourierLink đầy đủ / parity / MAP) | **Đã đánh giá**: E012 C01 (TOST ±0.05 đạt, ILPD), E044 (≈ PQC trên 5 dataset × 4 n, 0/60 khác biệt; F-014) | H-S01, H-P01..H-P03 |
| M-kan-only | M-orig bỏ link (KAN → Linear → sigmoid) | **Đã đánh giá**: tốt nhất trong họ KQML ở 20/20 ô E044 (F-014); vẫn kém LR/EBM ở E050 (F-015) | E044, E050 |
| M-α1 | KAN main effects + PQC residual, entanglement theo đồ thị tương tác | **Bỏ** sau G2 (D-034): mọi lợi ích PQC nhiều qubit bị twin cổ điển cùng cấu trúc tái tạo (F-011..F-013) | I-02, I-03 |
| M-α2 | Quantum variational edge functions trong KAN | **Bỏ** sau G2 (D-034); literature L-053/L-058/L-059 đã gần như trả lời âm (RQ-11) | I-04 |
| M-β1 | **LCAM** — logistic trên đặc trưng Fourier của u = (π/2)q(x), mains + tích thuần trên top-k cặp FAST (train) + triangle; twin cổ điển trên light cone đồ thị học | **Screened, không qua** (E050, D-035): non-inferior 3/4 dataset development, không lợi thế phụ; synthetic < EBM ở n ≥ 400 | I-29, I-09; spec `methods/P8_METHOD_PORTFOLIO.md` §2 |
| M-β2 | **AFLR** — additive Fourier + cặp CP hạng thấp (R ≤ 2) trên mọi cặp, group lasso + L2, Adam, early stopping inner | **Screened, không qua** (E050, D-035): non-inferior 1/4, không lợi thế phụ; recovery AP ≈ LCAM | I-03, I-20; spec `methods/P8_METHOD_PORTFOLIO.md` §2 |

Ứng viên vòng 2 (nếu phiên sau chọn vòng 2 thay vì γ, phải khai báo trước): LCAM-bag (bagging/boosting cặp kiểu EBM), LCAM bậc 3 (parity3), LCAM không class-balanced — xem `handoff/README_CHUYEN_GIAO.md` §8.
