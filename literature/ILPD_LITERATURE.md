# P3.6 — ILPD literature: protocol đánh giá và số liệu báo cáo (bản đầu)

| | |
|---|---|
| Ngày | 2026-12-09 |
| Nguồn | `literature/search_raw/ilpd_abs.txt` (OpenAlex abstracts), toàn văn Donaire et al. 2026 (L-028f), paper gốc KQML (L-073) |
| Mức đọc | ghi từng dòng; "abstract" nghĩa là protocol chỉ suy ra được từ abstract — **thiếu thông tin ≠ không có** |

## 1. Bảng protocol

| ID | Công trình | Dữ liệu | Protocol đánh giá | Resampling / tiền xử lý so với split | Dedup | Số liệu báo cáo | Đọc |
|---|---|---|---|---|---|---|---|
| L-086 | Ugwumba & Ndeekor 2026 (Research Square preprint) | ILPD, 570 sau khi bỏ 13 dòng trùng | **nested CV**: 3 × stratified 5-fold outer, 5-fold inner grid search | imputation, log, scaling, oversampling **fit trong train fold** | có (13) | **LR ROC AUC 0.754 (95% CI 0.717–0.790)**; SVM 0.741 (0.683–0.800); không khác biệt có ý nghĩa (corrected resampled t-test + Holm); single split SVM 0.806 ⇒ minh hoạ inflation; SVM không xử lý mất cân bằng 0.690; AUC nữ < nam (0.629 vs 0.785) | abstract |
| L-087 | Idrees 2026, PLoS ONE | 9 dataset lâm sàng gồm ILPD | 10 × 10 repeated stratified CV | so sánh SMOTE trong fold vs SMOTE trước CV | ? | inflation do SMOTE-leak nhỏ hơn nhưng "still relevant" với ILPD; LR hầu như không bị ảnh hưởng | abstract |
| L-028f | Donaire et al. 2026, EAAI 164:113240 | ILPD; **loại 18 bản ghi khỏi test set vì bị mô hình phân loại sai trong 10 lần chạy** + 13 dòng trùng | split 75/25; stratified 5-fold CV trên train để chọn cấu hình | StandardScaler fit trên train/fold; SMOTE chỉ trên train (biến thể) | có | QML-Liver (2 qubit): Acc 84, Pr 81, Rec 94, F1 87, Spec 73, ROC AUC 91 (trên test đã loại 18 ca khó) | **full** |
| L-073 | KQML-Liver 2026, arXiv:2611.15241 | ILPD; loại 18 dòng (16 bản ghi Table 8 Donaire + 2 bản trùng) **trước khi split** + dedup | single split 80/20, train chia đôi train/val | preprocessing fit trên train (theo paper) | có | Acc 0.8198, Prec 0.8020, Rec 1.000, F1 0.8901; audit của dự án: AUC 0.700, LR cùng split 0.815 (F-003) | full |
| L-028e | Safriandono et al. 2024 | ILPD | ? | QFE + SMOTE-Tomek (vị trí so với split không rõ từ abstract) | ? | XGB+QFE+SMOTE-Tomek: acc 81%, recall 90%, F1 83%; LR-QFE recall/specificity "up to 99%" | abstract |
| L-028b | Amin et al. 2023, IMU 36:101155 | ILPD 583 | ? | imputation + outlier, projection (PCA/FA/LDA) — vị trí so với split không rõ | ? | acc 88.10%, prec 85.33%, recall 92.30%, F1 88.68%, **AUC 88.20%** | abstract |
| L-088 | Mohamed et al. 2024, IEEE Access 12 | ILPD | 10-fold CV | balancing, skew transform, feature selection — vị trí so với CV không rõ | ? | stacking 2 tầng: acc 94.01%, **AUC 94.25%** | abstract |
| L-089 | Rani et al. 2025, Front. Med. 12 | ILPD + BUPA | ? | SMOTE-ENN + RFE (vị trí không rõ) | ? | ILPD acc 93.2%, Brier 0.032 | abstract |
| L-074 | Raubitzek & Mallinger 2023, Entropy 25:992 | 6 dataset (Donaire Table 2: có ILPD) | hyperparameter search | ? | ? | VQC/QKE thua boosting; ILPD VQC acc 74% (theo Donaire Table 2 — nguồn thứ cấp) | abstract |
| L-090 | Bhaskaran & Prasanna 2024, KAIS | ILPD + 4 dataset | ? | ? | ? | QKNN (K=5) acc 72.64% (theo Donaire §3.2 — nguồn thứ cấp) | metadata |
| L-028d | Kumar & Thakur 2021, MTAP 80 | ILPD | ? | TL-RUS (Tomek link + random undersampling) | ? | theo Donaire Table 1 (thứ cấp): V-NWFKNN 78/90/82/86; với TL-RUS 88/95/90/93 (Acc/Pr/Rec/F1) | metadata |
| L-028c | Alyasin & Ata 2024, LNNS | ILPD | ? | balancing "Yes" (theo Donaire Table 1) | ? | theo Donaire Table 1 (thứ cấp): Stacking 90/90/90/90; ExtraTrees 88/92/82/87 | metadata |
| L-028a | Md (Quadir) et al. 2023, Biomedicines 11:581 | ILPD | ? | multivariate imputation, skewness reduction, upsampling (theo mô tả trong paper KQML) | ? | chưa có số gốc | metadata |
| L-091 | Ganie et al. 2024, BMC MIDM 24:160 | **không phải ILPD** (30,691 mẫu, 11 feature) | ? | ? | ? | GB acc 98.80% — **không so sánh trực tiếp được với ILPD** | abstract |

Dự án (tham chiếu nội bộ, không phải literature): LR class-balanced CV AUROC ≈ 0.75 (dedup-only) — **khớp** với L-086 (0.754, CI 0.717–0.790) dù protocol không giống hệt [Fact về số; mức khớp là Interp]. Ước lượng trần ILPD ≈ AUROC 0.75–0.76 dưới CV (F-004) nhất quán với L-086.

[Interp] Quy luật: các báo cáo acc/AUC ≥ 0.88 (L-028b, L-088, L-089, L-028f) đều (i) không nêu rõ vị trí resampling/feature selection so với split trong abstract, hoặc (ii) đánh giá trên single split, hoặc (iii) loại ca khó khỏi test (L-028f). Các nghiên cứu leakage-free (L-086, L-087) cho AUC ≈ 0.74–0.76. Cần đọc toàn văn L-028b, L-088, L-089 trước khi khẳng định leakage cụ thể.

Ghi chú mã hoá (được `scripts/match_donaire_table8.py` tham chiếu): cột Gender trong Table 8 của L-028f dùng 0 = Male, 1 = Female (kiểm bằng khớp với CSV: 16/16 và 4/4), ngược với mô tả "'0' for Female and '1' for Male" ở §4.2 (p. 5) của chính bài đó. Chi tiết: `Q07_18ROWS.md` §3.

## 2. So sánh Table 1 của KQML với số liệu gốc

KQML (L-073, §4.2) tuyên bố "we reproduced all reported methods under a strict leakage-free protocol". Đối chiếu với số mà công trình gốc báo cáo (nguồn: abstract hoặc Donaire Tables 1–2/7 làm nguồn thứ cấp):

| Dòng trong KQML Table 1 | KQML (Acc/Prec/Rec/F1) | Số báo cáo gốc (Acc/Pr/Rec/F1) | Nguồn số gốc | Nhận xét |
|---|---|---|---|---|
| Safriandono et al. LR-QFE | 0.7400 / 0.7500 / 0.9900 / 0.8500 | 74 / 75 / 99 / 85 | Donaire Table 2 & Table 7 (thứ cấp); abstract L-028e ("up to 99%") | **trùng khớp cả 4 chỉ số** với số gốc [Fact]; [Interp] khó là kết quả tái lập độc lập — có thể chép lại |
| Donaire et al. QML-Liver | 0.75 / 0.75 / 0.94 / 0.8343 | 84 / 81 / 94 / 87 | L-028f Table 7 (full) | khác |
| Kumar & Thakur V-NWFKNN | 0.8100 / 0.8073 / 0.9424 / 0.88 | 78 / 90 / 82 / 86 | Donaire Table 1 (thứ cấp) | khác |
| Kumar & Thakur V-NWFKNN (TL-RUS) | 0.8173 / 0.7982 / 0.9601 / 0.89 | 88 / 95 / 90 / 93 | Donaire Table 1 (thứ cấp) | khác |
| Alyasin & Ata "Hybrid baseline" | 0.8003 / 0.8028 / 0.9572 / 0.87 | Stacking 90/90/90/90; ET 88/92/82/87 | Donaire Table 1 (thứ cấp) | khác |
| Amin et al. RF+PCA+LDA+FA | 0.72 / 0.771 / 0.868 / 0.816 | 88.10 / 85.33 / 92.30 / 88.68 (AUC 88.20) | abstract L-028b | khác |
| Quadir et al. Extra Trees | 0.7402 / 0.7647 / 0.9218 / 0.8354 | chưa có | — | — |

Đề xuất (cho agent chính): ghi nhận như một quan sát audit (Claim–Evidence Matrix) — "ít nhất 1/7 dòng baseline trong Table 1 trùng khớp số báo cáo gốc thay vì là số tái lập", kèm trích dẫn sai DOI của Donaire (xem `Q07_18ROWS.md`). Chưa đủ để kết luận về các dòng khác.
