# Đề xuất phân vùng dataset — P4.3 (ĐỀ XUẤT, CHƯA QUYẾT ĐỊNH)

> **Lỗi thời (2026-12-10):** đề xuất này được chấp nhận ở D-026 rồi bị thay bởi D-028/D-029 (addendum A2 của `docs/PREREGISTRATION.md`). Phân vùng có hiệu lực: exploratory = synthetic 0–9 + DS-01 ILPD drop18; development = DS-08, DS-17, DS-18, DS-19; confirmatory = DS-04, DS-14, DS-16 + synthetic 1000–1019; sanity = DS-02, DS-10; dự trữ = DS-20.

| | |
|---|---|
| Ngày | 2026-12-09 |
| Trạng thái | **đề xuất** — cần người dùng duyệt; sau khi duyệt ghi vào `datasets/DATASET_REGISTRY.md` + `docs/DECISION_LOG.md` |
| Căn cứ | `datasets/DATASET_AUDIT_REPORT.md` (P4.1), `experiments/E020_interaction_screening/README.md` (P4.2), Master Plan P4.3 |
| Ràng buộc từ plan | exploratory = synthetic + ILPD + 1 dataset; development = 2–4 dataset; confirmatory locked = ≥ 2 dataset + synthetic seeds mới, không chạm tới trước G3 |

## 1. Tóm tắt bằng chứng dùng để phân vùng
- **Interaction**: không dataset thật nào có mô hình chứa interaction vượt LR có ý nghĩa (E020, post-hoc). Chỉ DS-15 có ΔAUROC
  EBM pair − main > 0 (+0.033 [+0.015, +0.050]) nhưng LR ≥ EBM_pair → nghi artifact cộng tuyến (chưa xác nhận). Các dataset còn lại:
  Δ ≈ 0, CI rộng (thiếu power) hoặc ceiling.
- **Ceiling** (EBM_main ≥ 0.97): DS-02 HCV, DS-07 CKD, DS-10 WDBC → không phân biệt phương pháp.
- **Chất lượng nhãn**: tốt nhất ở DS-04 (survival có mốc, RCT), DS-08, DS-14 (mốc 60 ngày), DS-13; yếu ở DS-01 ("expert"), DS-03 (không rõ
  khung thời gian), DS-05 (không phải bệnh), DS-09 (chồng lấn plas–nhãn `[UNVERIFIED]`).
- Vì **không có tầng "interaction-rich" thật** để phân bổ, đề xuất phân vùng theo (i) đa dạng miền/kích thước, (ii) chất lượng nhãn,
  (iii) giữ ít nhất 1 dataset liver cho confirmatory, (iv) đặt dataset duy nhất có tín hiệu pair (DS-15) ở exploratory để điều tra cơ chế.

## 2. Đề xuất
| Vùng | Dataset | Vai trò / lý do |
|---|---|---|
| **Exploratory** (tự do probing, chọn ý tưởng) | DS-SYN (synthetic, seed phát triển) | ground truth ANOVA cho T-INT; nơi chính để hỏi "PQC có biểu diễn interaction không" |
| | DS-01 ILPD drop18 (+ keep18 sensitivity) | bài toán gốc của dự án; additive-consistent trong biên 0.01 AUROC (góc nhìn EBM) |
| | DS-15 Diabetic Retinopathy | dataset thật duy nhất có ΔEBM pair > 0; dùng để kiểm tra "interaction thật hay artifact cộng tuyến" — chính vì đã bị "nhìn" nhiều nhất nên không thể là confirmatory |
| **Development** (chọn kiến trúc/siêu tham số, nested CV) | DS-03 Hepatitis (liver) | liver thứ hai, nhiều missing, n nhỏ — stress test sample-efficiency |
| | DS-08 Heart Disease Cleveland | nominal features, additive tham chiếu (ΔEBM −0.009) |
| | DS-12 Vertebral Column | đẳng thức tuyến tính chính xác (PI = PT + SS) — stress test diễn giải/identifiability |
| | DS-09 Pima | n lớn nhất (768) trong nhóm non-ceiling; missing ẩn (0 → NaN) |
| **Confirmatory locked** (không chạm tới trước G3) | DS-04 Cirrhosis (Mayo PBC, 4 năm) | liver với nhãn chất lượng cao nhất; non-ceiling (≈ 0.91) |
| | DS-14 Heart Failure (60 ngày) | miền khác, nhãn có mốc, non-ceiling |
| | DS-13 Thoracic Surgery (1 năm) | mất cân bằng (15%), tín hiệu yếu — kiểm tra calibration/robustness |
| | DS-SYN-confirm (seed synthetic mới) | sinh sau khi protocol frozen (P4.6) |
| **Sanity / phụ, không dùng cho claim chính** | DS-02 HCV, DS-07 CKD, DS-10 WDBC | ceiling; chỉ dùng kiểm tra "không tệ hơn baseline" |
| | DS-05 BUPA (drinks ≥ 3), DS-11 Haberman | nhãn không phải bệnh (DS-05) / d = 3 (DS-11); có thể thêm vào development nếu cần thêm dataset nhỏ |

Phương án thay thế (nếu người dùng muốn confirmatory thiên về liver hơn): DS-04 + DS-03 (Hepatitis) + DS-14, chuyển DS-13 sang
development — đổi lại confirmatory có power thấp hơn (DS-03 chỉ 155 mẫu, 32 sự kiện).

## 3. Quy tắc bảo vệ confirmatory (đề xuất đưa vào pre-registration P4.6)
1. **Phơi nhiễm đã xảy ra (ghi nhận trung thực)**: E020 đã chạy CV baseline chung (EBM, LR, HGB) trên *mọi* dataset, kể cả các dataset đề
   xuất confirmatory. Thông tin bị lộ chỉ là hiệu năng baseline chung + tầng interaction; **chưa có** phương pháp KAN/PQC nào được chạy
   trên DS-04/DS-13/DS-14. Kết quả E020 trên confirmatory **không được** dùng để chọn kiến trúc, siêu tham số, preprocessing hay ngưỡng.
2. Đóng băng phân vùng (hash file này + `datasets/loaders.py` + `config` protocol) vào Decision Log **trước** khi bắt đầu P5.
3. Không chạy bất kỳ thí nghiệm nào trên confirmatory trước G3 (kể cả "thử nhanh"); loader có thể thêm guard (biến môi trường
   `KQML_ALLOW_CONFIRMATORY=1` bắt buộc) — đề xuất, chưa cài.
4. Đánh giá confirmatory dùng **seed outer-CV mới** khai báo trong pre-registration (khác 2026), protocol nested CV cố định (P4.4),
   một lần chạy duy nhất cho mỗi phương pháp đã khoá; báo cáo mọi kết quả (kể cả âm).
5. Định nghĩa nhãn của confirmatory (mốc 4 năm DS-04, 60 ngày DS-14, Risk1Yr DS-13) đã cố định trong `loaders.py` trước khi có bất kỳ
   kết quả phương pháp nào; không thay đổi sau đó.
6. Synthetic confirm seeds sinh sau khi generator frozen; seed không được dùng ở exploratory/development.

## 4. Câu hỏi cho người dùng
- Q-P4-a: Duyệt phân vùng §2 (hoặc phương án thay thế)?
- Q-P4-b: Có muốn bổ sung dataset thật giàu interaction (n lớn hơn, vd. DS-06 NHANES hoặc dataset tabular OpenML n ≥ 2 000) trước G1,
  vì bộ hiện tại không có dataset interaction-rich đã xác nhận?
