# Claim–Evidence Matrix

## A. Claim của paper gốc (OC) — đánh giá sơ bộ
Phân loại: confirmed-within-scope / partially supported / preliminary / inconclusive / rejected / untested.

| ID | Claim gốc | Bằng chứng hiện có | Đánh giá sơ bộ | Việc cần làm |
|---|---|---|---|---|
| OC-01 | Mô hình đạt Acc 82%, Recall 100% trên ILPD | output notebook; nhưng 18 dòng bị loại không báo cáo (F-002), single split, threshold 0.5 | **partially supported** (số tái hiện từ output, nhưng điều kiện đánh giá không như paper mô tả) | P2.1, P2.2 |
| OC-02 | "Outperforming existing baselines" | F-003; 5×5 CV: −0.141 AUROC vs LR (p_Holm 0.010), mọi baseline cây/kernel/EBM > KQML (F-010) | **rejected** dưới AUROC/balanced acc; inconclusive dưới accuracy vì CI rộng | P2.4 |
| OC-03 | PQC (2–3 qubit, ZZ, CNOT) mô hình hoá tương tác bậc cao bổ sung | F-001; C08/C09 (2–3 qubit như paper mô tả) ≈ C00, bỏ PQC ≈ C00 (F-011) | **rejected** | P2.1 xác nhận; hỏi tác giả |
| OC-04 | Đánh giá leakage-free, giữ nguyên phân phối dữ liệu gốc | preprocessing fit trên train (đúng); nhưng loại 18 dòng (giàu ca âm) trước split; epochs/psi không được chọn qua val | **partially supported** | P2.2 |
| OC-05 | KAN cho diễn giải nội tại theo feature gốc (Table 2, Fig. 5) | input là PCA/FA/LDA; không có code back-projection | **untested** (không tái lập được từ repo) | P1.2 |
| OC-06 | Symbolic formula cho triển khai nhẹ | không có code/biểu thức trong repo | **untested** | P1.2 |
| OC-07 | Feature augmentation (PCA+FA+LDA, x·cos x) tăng năng lực biểu diễn | C05 raw +0.014 [−0.048, +0.076], C06 +0.004: không phát hiện lợi ích | **not supported** | P2.3 |
| OC-08 | ENS + focal xử lý mất cân bằng hiệu quả | spec 0.33 với threshold 0.5 | **inconclusive / dấu hiệu ngược** | P1.3, P2.2 |

## B. Claim của dự án Enhanced (C-NN)
Chưa có — sẽ tạo từ P6 trở đi.
