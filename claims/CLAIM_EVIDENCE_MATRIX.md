# Claim–Evidence Matrix

Cập nhật 2026-12-10 (chuyển giao). Bản đánh giá sơ bộ 2026-12-09 thay bằng đánh giá theo bằng chứng P2–P8. Phân loại: confirmed-within-scope / partially supported / preliminary / inconclusive / rejected / untested.

## A. Claim của paper gốc (OC)

| ID | Claim gốc | Bằng chứng | Đánh giá (2026-12-10) | Còn làm |
|---|---|---|---|---|
| OC-01 | Acc 82%, Recall 100% trên ILPD | E010 tái lập chính xác (TP81/FN0/TN10/FP20, AUROC 0.6996, F-005); nhưng single split, ngưỡng 0.5, 223 epoch không early stopping, 18 dòng loại trước split (F-002, F-007); CV 5×5: AUROC 0.708 (best_val) / 0.623 (last); accuracy/recall@0.5 không hơn majority classifier (H-S02) | **partially supported** (con số tái hiện được, nhưng là artifact protocol; không tổng quát hoá dưới CV) | — |
| OC-02 | "Outperforming existing baselines" | LR AUROC 0.815 vs 0.700 cùng split (F-003); CV 5×5: kém LR −0.141 (last, p_Holm 0.011) / −0.056 (best_val); SVM 0.775, EBM 0.768, LR 0.764 (E013, F-010) | **rejected** | — |
| OC-03 | PQC (2–3 qubit, ZZ, CNOT) mô hình hoá tương tác bậc cao bổ sung | code chạy 1 qubit, 0 cổng 2-qubit (F-001); link = trig poly bậc 14, ~14 bậc tự do (F-009, proved); bỏ/thay PQC không mất AUROC (F-010, F-014); 2–3 qubit ≈ 1 qubit (E012 C08/C09) | **rejected** | — |
| OC-04 | Đánh giá leakage-free, giữ nguyên phân phối dữ liệu gốc | preprocessing fit trên train (đúng); nhưng 18 dòng loại trước split theo lỗi phân loại trên test set của Donaire et al. 2026 (F-007), tập loại giàu ca âm khó (F-002); loại 18 dòng tăng AUROC KQML +0.03/+0.04, LR +0.013 (F-010, H-P23) | **rejected** (phần "giữ nguyên phân phối"); leakage preprocessing: không phát hiện | — |
| OC-05 | KAN cho diễn giải nội tại theo feature gốc (Table 2, Fig. 5) | input KAN là PCA/FA/LDA trộn mọi feature (PF), không có code back-projection | **untested**; lập luận cho thấy không trung thực (H-S07) | I-07 nếu cần |
| OC-06 | Symbolic formula cho triển khai nhẹ | không có code/biểu thức | **untested** | — |
| OC-07 | Feature augmentation (PCA+FA+LDA, x·cos x) tăng năng lực biểu diễn | E012 C05 (raw features), C06 (bỏ x·cos x): không khác biệt có ý nghĩa, CI rộng | **not supported** (không phát hiện lợi ích; chưa chứng minh tương đương) | — |
| OC-08 | ENS + focal xử lý mất cân bằng hiệu quả | class weighting gần như không hoạt động: bỏ weighting C03 Δ +0.001 [−0.004, +0.006] (F-006); spec 0.335 ở ngưỡng 0.5 | **rejected** (weighting); calibration chưa đo riêng (H-S08) | — |
| OC-09 | Trích dẫn nguồn cho việc loại 18 dòng | DOI trong paper KQML không tồn tại (…109327); nguồn thật là Donaire et al. EAAI 164:113240 (2026), bài **không** khuyến nghị loại dòng (F-007) | **rejected** (trích dẫn sai) | — |

## B. Claim ứng viên của dự án Enhanced (C-NN) — **chưa claim nào confirmatory** (vùng confirmatory khoá tới G3)

| ID | Claim ứng viên | Bằng chứng | Mức hiện tại | Điều kiện để claim trong paper |
|---|---|---|---|---|
| C-01 | KQML-Liver như đã chạy là KAN + link trig-poly 1-D; mọi thành phần lượng tử bỏ/thay cổ điển được không mất AUROC, và mô hình kém baseline cổ điển | F-001, F-005, F-009, F-010, F-014, F-016 | development (5 dataset) — **mạnh** | báo cáo kèm sensitivity keep-all (D-024); TOST ±0.02 hình thức cần power lớn hơn |
| C-02 | Việc loại 18 dòng ILPD dựa trên lỗi phân loại trên test set của một bài khác và thổi phồng AUROC phụ thuộc mô hình | F-002, F-007, E011–E013 | verified (tài liệu) + development | trình bày trung thực, không cáo buộc |
| C-03 | Tập term ANOVA biểu diễn được của PQC re-uploading nhiều lớp với CZ = light cone đại số / graph ball (Thm C), tiêu chuẩn path-signature (Thm T) và chiều ngược (Thm T\* dưới A1–A6) | `theory/`, E030, E032, review + người đọc thứ hai | proved (reviewed) | nêu "độ đo đều", "có W₀"; hoàn tất novelty Pauli-path |
| C-04 | Lợi ích topology khớp của PQC nhiều qubit là lợi ích cấu trúc: twin cổ điển cùng support/bậc (Fourier, CP hạng thấp) tái tạo mọi lợi ích (twin certification) | F-011, F-012, F-013 | exploratory (synthetic, 10 seed) | chạy lại trên synthetic confirmatory 1000–1019 ở P11 |
| C-05 | Phương pháp quantum-inspired cổ điển (LCAM/AFLR) non-inferior với baseline mạnh nhất nhưng không vượt trội trên dữ liệu lâm sàng uy tín | F-015 | development | chỉ dùng như negative/benchmark result (γ) trừ khi vòng 2 thay đổi |
| C-06 | Tín hiệu tương tác trong dữ liệu y sinh dạng bảng uy tín yếu; mô hình cộng tính (LR) mạnh nhất | E020, F-014, F-015, H-S06 | development | đo hồ sơ cấu trúc trực tiếp (I-44) nếu dùng làm claim chính |
