# Method Registry

| ID | Phương pháp | Trạng thái | Ghi chú |
|---|---|---|---|
| M-orig | KQML-Liver gốc: IterativeImputer → StandardScaler → PCA(7)‖FA(7)‖LDA(1) → x·cos x·0.502π → KAN[15,16,8,1] (grid 7, k 3) → PQC 1 qubit (QAOAEmbedding 13 + BasicEntangler 2) → Linear → sigmoid; ENS weights (β 0.99, γ 4.5) × Focal (α 0.3, γ 1); Adam 1e-3, batch 32, 223 epochs, không early stopping | Implemented (gốc); **chưa tái lập** trong repo này | PF-01..PF-08; `original/notebooks/kqml-liver.ipynb` |
| M-orig-deq | M-orig với PQC thay bằng trig-poly link bậc 14 (exact dequantization) | Idea only | H-S01, P2.3(b) |
| M-α1 | KAN main effects + PQC residual, entanglement theo đồ thị tương tác | Idea only | I-02, I-03 |
| M-α2 | Quantum variational edge functions trong KAN | Idea only | I-04 |
| M-β1 | Fourier/interaction-structured KAN cổ điển (quantum-inspired) | Idea only | I-09 |
| M-β2 | KAN + ANOVA-constrained sparse interaction layer | Idea only | I-03 |
Ứng viên cuối cùng chỉ được chọn sau G2 (P8).
