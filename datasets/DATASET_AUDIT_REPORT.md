# Dataset Audit Report — P4.1

| | |
|---|---|
| Ngày | 2026-12-09 |
| Phase | P4.1 (thu thập & audit) — phục vụ P4.2 (E020) và P4.3 (phân vùng) |
| Trạng thái | **sơ bộ, đã kiểm chứng bằng script** cho mọi con số dưới đây; mục ghi `[UNVERIFIED]` là chưa xác minh |
| Script | `datasets/download_external.py` (tải + SHA256 + SOURCE.md), `datasets/loaders.py` (làm sạch xác định + self-test), `datasets/audit_datasets.py` (thống kê → `datasets/audit_stats.json`) |
| Dữ liệu raw | `data/external/<DS-ID>_<name>/` (không sửa; loader kiểm tra sha256 mỗi lần đọc); ILPD ở `data/raw/` |

Mọi con số (n, d, missing, trùng lặp, AUROC đơn biến …) lấy từ `datasets/audit_stats.json`
(tái tạo: `.venv/bin/python datasets/audit_datasets.py`). AUROC đơn biến chỉ là sàng lọc leakage mô tả trên toàn bộ dữ liệu,
**không** dùng để chọn feature/mô hình.

## 1. Tóm tắt

| ID | Dataset | Cơ quan | n | d (cont/bin/ord/nom) | dương (%) | Nhãn nhị phân đề xuất | License (theo nguồn) | Audit |
|---|---|---|---|---|---|---|---|---|
| DS-01 | ILPD drop18 (D-010) | gan | 554 | 10 (9/1/0/0) | 403 (72.7) | liver patient vs không | CC BY 4.0 (UCI 225) | ✅ đạt, có lưu ý |
| DS-01-keep18 | ILPD keep18 (sensitivity) | gan | 570 | 10 | 406 (71.2) | như trên | như trên | ✅ |
| DS-02 | HCV data | gan | 608 | 12 (11/1/0/0) | 75 (12.3) | bệnh nhân HCV (viêm gan/xơ hoá/xơ gan) vs người hiến máu | CC BY 4.0 (UCI 571) | ⚠️ đạt có điều kiện |
| DS-03 | Hepatitis | gan | 155 | 19 (6/13/0/0) | 32 (20.6) | tử vong (DIE) vs sống | CC BY 4.0 (UCI 46) | ⚠️ đạt có điều kiện |
| DS-04 | Cirrhosis (Mayo PBC, RCT subset) | gan | 269 | 17 (10/5/2/0) | 75 (27.9) | tử vong trong 4 năm (loại kiểm duyệt trước mốc) | CC BY 4.0 (UCI 878) | ✅ đạt, có lưu ý |
| DS-05 | BUPA Liver Disorders | gan (liên quan rượu) | 341 | 5 (5/0/0/0) | 173 (50.7) | `drinks ≥ 3` (median split); **không dùng `selector`** | CC BY 4.0 (UCI 60) | ⚠️ đạt có điều kiện (không phải nhãn bệnh) |
| DS-07 | Chronic Kidney Disease | thận | 400 | 24 (11/10/3/0) | 250 (62.5) | ckd vs notckd | CC BY 4.0 (UCI 336) | ⚠️ đạt có điều kiện (ceiling, missing mang thông tin) |
| DS-08 | Heart Disease Cleveland | tim | 303 | 13 (5/3/2/3) | 139 (45.9) | `num > 0` | CC BY 4.0 (UCI 45) | ✅ |
| DS-09 | Pima Indians Diabetes | nội tiết | 768 | 8 (8/0/0/0) | 268 (34.9) | tested_positive | OpenML `licence: Public` (OpenML 37); bản UCI không còn | ⚠️ đạt có điều kiện |
| DS-10 | Breast Cancer Wisconsin (Diagnostic) | vú | 569 | 30 (30/0/0/0) | 212 (37.3) | malignant | CC BY 4.0 (UCI 17) | ✅ (ceiling) |
| DS-11 | Haberman's Survival | vú (sống còn) | 306 | 3 | 81 (26.5) | chết trong 5 năm sau mổ | OpenML `Public` (OpenML 43); UCI 43 = CC BY 4.0 | ✅ |
| DS-12 | Vertebral Column 2C | cột sống | 310 | 6 | 210 (67.7) | abnormal vs normal | OpenML `Public` (OpenML 1524); UCI 212 = CC BY 4.0 | ✅ có lưu ý |
| DS-13 | Thoracic Surgery | phổi (phẫu thuật) | 470 | 16 (3/10/2/1) | 70 (14.9) | tử vong trong 1 năm | OpenML `Public` (OpenML 4329); UCI 277 = CC BY 4.0 | ⚠️ đạt có điều kiện |
| DS-14 | Heart Failure Clinical Records | tim | 290 | 11 (6/5/0/0) | 54 (18.6) | tử vong trong 60 ngày (loại kiểm duyệt trước mốc) | CC BY 4.0 (UCI 519) | ⚠️ đạt có điều kiện |
| DS-15 | Diabetic Retinopathy Debrecen | mắt | 1146 | 19 (16/3/0/0) | 606 (52.9) | có dấu hiệu DR | CC BY 4.0 (UCI 329) | ⚠️ đạt có điều kiện |

**Tiêu chí hoàn thành P4.1 (≥ 4 dataset y sinh đạt audit, ≥ 2 liver): đạt** — liver: DS-01, DS-02, DS-03, DS-04 (+ DS-05 là
bài toán liên quan gan nhưng nhãn không phải bệnh gan); ngoài gan: DS-07..DS-15.
"Đạt có điều kiện" = dùng được nếu tuân thủ ghi chú (định nghĩa nhãn, xử lý missing, diễn giải giới hạn).

License: với dataset UCI, câu license được trích tự động từ trang dataset (ngày 2026-12-09) vào `SOURCE.md`:
"This dataset is licensed under a Creative Commons Attribution 4.0 International (CC BY 4.0) license …". Với OpenML,
giá trị là trường `licence` của API OpenML (`Public`). Haberman, Vertebral Column, Thoracic Surgery cũng có trên UCI
(id 43, 212, 277) với CC BY 4.0 (đã kiểm tra trang UCI cùng ngày) nhưng file dùng ở đây là bản OpenML (ARFF, md5 khớp
`md5_checksum` của OpenML). Pima: UCI hiện **không** còn host (UCI id 34 "Diabetes" là dataset khác); điều kiện sử dụng
gốc của NIDDK `[UNVERIFIED]` — chỉ có nhãn `Public` của OpenML.

## 2. Bị loại / chưa thu thập

| Ứng viên | Quyết định | Lý do |
|---|---|---|
| BUPA với `selector` làm nhãn | ❌ loại | Metadata UCI (lưu trong `uci_api_metadata.json`) ghi rõ: "The 7th field (selector) … was created by BUPA researchers as a train/test selector. It is not suitable as a dependent variable … The dataset does not contain any variable representing presence or absence of a liver disorder"; khuyến nghị dùng `drinks` sau khi dichotomise (Forsyth & Rada 1986; Turney 1995 — chưa đọc, ngưỡng của họ `[UNVERIFIED]`). Khớp L-024 (McDermott & Forsyth 2016); ghi chú UCI trích "[1]" — việc [1] = L-024 là suy luận `[UNVERIFIED]`. |
| Parkinsons (UCI 174 / OpenML 1488) | ❌ không thu thập | 195 bản ghi giọng nói từ 31 người (mô tả OpenML) → CV theo dòng rò rỉ danh tính người; cần GroupKFold theo subject — để sau nếu cần. |
| Breast-w (OpenML 15) | ❌ không thu thập | Trùng miền với WDBC (cùng nguồn Wisconsin), ceiling; không thêm thông tin cho câu hỏi interaction. |
| Heart-statlog (OpenML 53), hepatitis (OpenML 55), ILPD (OpenML 1480) | ❌ | Trùng/chồng lấn với DS-08, DS-03, DS-01. |
| DS-06 NHANES NAFLD | ⏸ hoãn | Cần xây nhãn từ elastography/chỉ số (thiết kế riêng) + điều kiện dùng dữ liệu CDC; ngoài phạm vi lượt này. |
| Cirrhosis — 106 bệnh nhân ngoài RCT | loại khỏi DS-04 | Thiếu cấu trúc 9 biến (Drug, Ascites, Hepatomegaly, Spiders, Cholesterol, Copper, Alk_Phos, SGOT, Tryglicerides). |
| HCV — 7 "0s=suspect Blood Donor" | loại khỏi DS-02 | Nhãn mơ hồ. |

## 3. Audit từng dataset

Ký hiệu cơ chế missing: MCAR/MAR/MNAR là **giả thuyết hợp lý**, không kiểm định được hoàn toàn từ dữ liệu.
"Fisher p" = kiểm định chính xác Fisher cho bảng (missing × nhãn) — mô tả.

### DS-01 ILPD (UCI 225) — gan
- **Provenance**: file `data/raw/IndianLiverPatientDataset(ILPD).csv` (sha256 `087742ae…`) **trùng khớp giá trị 100%** với file
  trong zip UCI tải ngày 2026-12-09 (583 × 11; file UCI không có header, nhãn cột `Selector`) → `audit_stats.json: ilpd_repo_vs_uci`.
  Xác minh license **CC BY 4.0** (trang UCI). UCI DOI 10.24432/C5D02C. Intro paper theo UCI: Straw & Wu 2022 (BMJ Health Care Inform.);
  trích dẫn gốc theo UCI: Ramana et al. 2012.
- **Nhãn**: UCI mô tả cột target "Selector … (labeled by the experts)" — 416 liver patient / 167 non-patient; tiêu chí chẩn đoán không công bố (hạn chế lớn về label validity).
- **Làm sạch** (giữ nguyên `src/kqml/data.py`, D-010): Gender Male→0/Female→1; 2→0; drop 18 dòng (drop18) ; drop_duplicates (11 dòng trùng sau khi drop18; 13 ở keep18).
- **Missing**: 4 ô ở A/G (0.7%); không liên hệ nhãn (Fisher p = 0.30) → MCAR hợp lý.
- **Leakage**: không phát hiện (AUROC đơn biến max 0.71 — TB). TB–DB Spearman 0.96 (DB là thành phần của TB).
- **Vấn đề đã biết**: tuổi > 89 mã hoá 90 (UCI); không có patient ID; 18 dòng loại thủ công (PF-03, Q-07).

### DS-02 HCV data (UCI 571) — gan
- Lichtinghagen, Klawonn, Hoffmann; DOI 10.24432/C5D612; Hoffmann et al. 2018 (J. Lab. Precis. Med.). CC BY 4.0. File: `hcv_data.zip:hcvdat0.csv`.
- **Nhãn đề xuất**: y=1 nếu Category ∈ {1=Hepatitis (24), 2=Fibrosis (21), 3=Cirrhosis (30)}, y=0 = Blood Donor (533); loại 7 suspect donor.
  Lý do: đây là định nghĩa nhị phân duy nhất có đủ ca dương; tách giai đoạn bệnh (fibrosis/cirrhosis vs hepatitis) chỉ có 75 bệnh nhân → quá nhỏ.
- **Thiết kế**: case–control (người hiến máu vs bệnh nhân) → **spectrum bias**, phân biệt dễ hơn thực tế lâm sàng; AST đơn biến AUROC 0.947.
- **Missing (MNAR/leakage-prone)**: ALP thiếu 18 ô, **100% ở bệnh nhân** (24% bệnh nhân, 0% donor; Fisher p = 6e-18) → missingness gần như là nhãn.
  CHOL 10 (4% vs 1.3%). ⇒ Mọi pipeline phải **không dùng missing-indicator** và tránh mô hình học "giá trị impute"; E020 dùng median-impute không indicator.
- Trùng lặp: 0. Sex f→1. Giới/tuổi khác nhau giữa nhóm (bệnh nhân viêm gan trẻ hơn, nhiều nam hơn).
- **Ceiling risk**: cao (xem E020).

### DS-03 Hepatitis (UCI 46) — gan
- Donor G. Gong (CMU) qua B. Cestnik, 1988; nguồn gốc lâm sàng ghi **"unknown"** trong `hepatitis.names`. DOI 10.24432/C5Q59J. CC BY 4.0.
- **Nhãn**: DIE (32) vs LIVE (123); khung thời gian theo dõi tử vong **không được mô tả** → nhãn mơ hồ về thời gian.
- Mã hoá 1/2 → 0/1 (SEX male=1→0, female=2→1; no=1→0, yes=2→1) theo `hepatitis.names`. 13 biến nhị phân.
- **Missing**: 167 ô, 75/155 dòng (48%) có missing; PROTIME 67 (43%, không liên hệ nhãn p = 1.0); LIVER_BIG/LIVER_FIRM thiếu nhiều hơn ở ca tử vong (p ≈ 0.03–0.05) → MAR/MNAR khả dĩ.
- HISTOLOGY = có sinh thiết hay không (biến quy trình). n rất nhỏ (155, 32 sự kiện) → phương sai CV lớn.

### DS-04 Cirrhosis Patient Survival (UCI 878; Mayo PBC) — gan
- Intro paper (theo UCI): Dickson, Grambsch, Fleming, Fisher, Langworthy 1989, Hepatology. DOI 10.24432/C5R02G. CC BY 4.0.
- Dữ liệu gốc là **survival** (N_Days, Status C/CL/D). Dùng `Status = D` làm nhãn nhị phân bỏ qua kiểm duyệt là **sai**.
- **Nhãn đề xuất**: chỉ 312 bệnh nhân RCT (D-penicillamine vs placebo); y=1 tử vong với N_Days ≤ 1461 (4 năm); y=0 theo dõi > 4 năm;
  loại 43 người kiểm duyệt (C) hoặc ghép gan (CL, coi là kiểm duyệt) trước 4 năm → n = 269 (75 sự kiện).
  Mốc 4 năm chọn **a priori từ số lượng nhãn** (quy tắc: mốc tròn năm lớn nhất với tỉ lệ loại ≤ 15%): 3 năm 59/240/loại 13; 4 năm 75/194/43 (13.8%); 5 năm 85/159/68 (21.8%) — không dựa trên hiệu năng mô hình. Loại có điều kiện theo kiểm duyệt có thể gây bias nhẹ.
- **Leakage đã loại**: `N_Days` (thời gian theo dõi), `Status`, `ID`.
- Missing: Cholesterol 27, Tryglicerides 29, Copper 2, Platelets 4 — không liên hệ nhãn (p ≥ 0.48) → MAR/MCAR hợp lý.
- Mã hoá: Age ngày→năm; Edema N/S/Y → 0/0.5/1 (ordinal); Stage 1–4 ordinal; Drug (ngẫu nhiên hoá) giữ làm feature.
- Dữ liệu 1974–1984 → khả năng tổng quát hoá cho thực hành hiện đại hạn chế.

### DS-05 BUPA Liver Disorders (UCI 60) — liên quan gan (rượu)
- BUPA Medical Research Ltd., donor R. S. Forsyth 1990. DOI 10.24432/C54G67. CC BY 4.0. 345 nam giới; 5 xét nghiệm máu + `drinks` + `selector`.
- **Nhãn đề xuất**: y = 1{drinks ≥ 3 half-pint/ngày} = median split (median = 3.0; 173/168 sau dedup). Chọn median vì UCI không nêu ngưỡng;
  `bupa.names` ghi "It appears that drinks>5 is some sort of a selector" (ngưỡng thay thế, 88 ca); ngưỡng của Turney 1995 `[UNVERIFIED]`.
  **Không phải nhãn bệnh gan** — là dự đoán mức uống rượu từ xét nghiệm; không tính vào tiêu chí "≥ 2 liver".
- `selector` bị loại (không phải nhãn). 4 cặp trùng chính xác (UCI librarian đã ghi `noteDuplicates.txt`) → loại 4.
- Không missing. Tín hiệu yếu (AUROC đơn biến max 0.65 — gammagt).

### DS-07 Chronic Kidney Disease (UCI 336)
- DOI 10.24432/C5G020. CC BY 4.0. Zip UCI chỉ chứa `Chronic_Kidney_Disease.rar` (không giải nén được trong môi trường này — không có `unrar`)
  → dùng `uci_data.csv` do UCI phục vụ (sha256 trong SOURCE.md). File vẫn còn lỗi định dạng đã biết: `'\tno'` (dm), `'ckd\t'` (class) → strip.
- **Nhãn**: ckd (250) vs notckd (150).
- **Missing mang thông tin mạnh (MNAR / leakage quy trình)**: 1012 ô, 242/400 dòng; tỉ lệ missing ở ckd ≫ notckd cho hầu hết cột
  (vd. rbc 57% vs 6%, rbcc 50% vs 5%, sod/pot 33% vs 3%); **AUROC của "số ô missing/dòng" vs nhãn = 0.82**. → nhóm notckd được đo đầy đủ hơn (khả năng thu thập khác nhau giữa nhóm).
- AUROC đơn biến: hemo 0.967, pcv 0.952 → gần tách được (ceiling).
- Giá trị phi sinh lý: pot = 47 (2 dòng > 10 mEq/L), sod = 4.5 → lỗi nhập liệu khả dĩ (giữ nguyên, không sửa raw).

### DS-08 Heart Disease — Cleveland (UCI 45)
- Detrano et al. 1989 (Am. J. Cardiol.) theo UCI; DOI 10.24432/C52P4X. CC BY 4.0. File `processed.cleveland.data` (file `WARNING` trong zip: bản `cleveland.data` 76 thuộc tính bị hỏng; bản processed "seems to be in good shape").
- **Nhãn**: num > 0 (139) vs num = 0 (164) — chuẩn trong tài liệu.
- Missing: ca 4, thal 2 (không liên hệ nhãn). Nominal: cp, restecg, thal (mã 0..k-1); ordinal: slope, ca.
- Không trùng lặp, không leakage rõ.

### DS-09 Pima Indians Diabetes (OpenML 37)
- NIDDK; donor V. Sigillito; Smith et al. 1988. OpenML licence "Public"; md5 khớp.
- **Nhãn**: tested_positive (268) / negative (500), tiêu chí WHO (glucose 2h sau nạp ≥ 200 mg/dl ở bất kỳ lần khám nào hoặc phát hiện khi chăm sóc định kỳ — theo mô tả).
  `plas` là glucose 2h trong OGTT → **chồng lấn khái niệm feature–nhãn**; không rõ đo cùng lần khám với nhãn hay không `[UNVERIFIED]` → nguy cơ leakage một phần.
- **Missing ẩn**: số 0 phi sinh lý → NaN: insu 374 (49%), skin 227 (30%), pres 35, mass 11, plas 5. Không liên hệ mạnh với nhãn (p ≥ 0.16).
- Chỉ nữ ≥ 21 tuổi gốc Pima (mô tả) → tổng quát hoá hẹp.

### DS-10 Breast Cancer Wisconsin Diagnostic (UCI 17)
- Street, Wolberg, Mangasarian 1993; DOI 10.24432/C5DW2B. CC BY 4.0. Không missing, không trùng (cả ID).
- 30 feature = mean/se/worst của 10 đặc trưng nhân tế bào → đa cộng tuyến cực mạnh (17 cặp |ρ| > 0.95, vd. radius–area 0.9996).
- AUROC đơn biến > 0.95 cho 5 feature (perimeter_worst 0.976) → **ceiling**; không phải leakage (đặc trưng hình thái hợp lệ).

### DS-11 Haberman's Survival (OpenML 43; UCI 43, DOI 10.24432/C5XK51)
- Billings Hospital (Chicago) 1958–1970; 3 biến nguyên (tuổi, năm mổ, số hạch dương). Nhãn: chết trong 5 năm (81).
- 17 dòng trùng chính xác (23 trùng theo feature, 6 nhóm nhãn mâu thuẫn) → **giữ lại**: với 3 biến nguyên độ phân giải thấp, trùng giữa các bệnh nhân khác nhau là hợp lý (quy tắc dedup trong `loaders.py`).
- Tín hiệu yếu (positive_axillary_nodes 0.70). Chỉ 3 cặp interaction khả dĩ.

### DS-12 Vertebral Column 2C (OpenML 1524; UCI 212, DOI 10.24432/C5K89B)
- Barreto, Rocha Neto, da Mota Filho (GARO, Lyon). ARFF OpenML có tên cột V1..V6, mã lớp 1/2; ánh xạ tên theo thứ tự mô tả và **1 = Abnormal** suy ra từ số lượng (210 vs 100, khớp mô tả) — assert trong loader.
- **Đẳng thức chính xác**: pelvic_incidence = pelvic_tilt + sacral_slope (sai số tuyệt đối max 1e-6) → phụ thuộc tuyến tính hoàn hảo (không phải interaction; ảnh hưởng diễn giải main effects).
- Không missing, không trùng.

### DS-13 Thoracic Surgery (OpenML 4329; UCI 277, DOI 10.24432/C5Z60N)
- Zięba, Tomczak, Lubicz, Świątek 2014 (Applied Soft Computing) theo UCI. Wroclaw 2007–2011.
- Nhãn Risk1Yr (tử vong 1 năm): 70/470 (14.9%) — mất cân bằng.
- **Lỗi dữ liệu khả dĩ**: PRE5 (FEV1) > PRE4 (FVC) ở 22 dòng — phi sinh lý (FEV1 ≤ FVC); PRE5 max 86.3 (median 2.4) → có thể lẫn đơn vị/%. Giữ nguyên (raw), ghi nhận.
- Feature gần hằng: PRE19 (2 ca dương), PRE32 (2), PRE25 (8). Tín hiệu yếu (AUROC đơn biến max 0.61).

### DS-14 Heart Failure Clinical Records (UCI 519, DOI 10.24432/C5Z89R)
- Chicco & Jurman 2020 (BMC MIDM) theo UCI; dữ liệu gốc Ahmad et al. 2017 PLoS ONE `[UNVERIFIED]`. CC BY 4.0.
- **Leakage**: `time` = thời gian theo dõi; người chết có time ngắn hơn rõ rệt (median 44.5 vs 172 ngày) → **phải loại**. `DEATH_EVENT` trong thời gian theo dõi biến thiên (4–285 ngày) là nhãn bị kiểm duyệt.
- **Nhãn đề xuất**: tử vong trong 60 ngày; loại 9 người kiểm duyệt trước 60 ngày → n = 290 (54 sự kiện). Quy tắc chọn mốc như DS-04 (mốc tròn lớn nhất với loại ≤ 15% trong {30, 60, 90, 180}: 90 ngày loại 15.05%).
- platelets = 263358.03 xuất hiện 25 lần → nhiều khả năng **giá trị impute bằng trung bình ở nguồn** `[UNVERIFIED]`.

### DS-15 Diabetic Retinopathy Debrecen (UCI 329, DOI 10.24432/C5XP4P)
- Antal & Hajdu 2014 (Knowledge-Based Systems, doi 10.1016/j.knosys.2013.12.023) theo UCI. Feature trích từ ảnh Messidor.
- Nhãn: có dấu hiệu DR (Messidor grade 1–3) 606/1146.
- Feature là output thuật toán (MA/exudate detection ở nhiều mức tin cậy → đa cộng tuyến mạnh: 12 cặp |ρ| > 0.95); `pre_screening`, `am_fm_classification` là output của bộ phân loại khác.
- 5 dòng trùng chính xác → loại. `quality` gần hằng (4 ảnh chất lượng kém, đều y=0).
- Nhiều ảnh/bệnh nhân (2 mắt) → không độc lập `[UNVERIFIED]`.

## 4. Quy ước làm sạch chung (datasets/loaders.py)
1. Đọc trực tiếp từ zip/ARFF raw, kiểm tra sha256 với `SHA256SUMS`; không giải nén, không ghi đè raw.
2. X chỉ gồm float64 (NaN = missing); không impute trong loader (impute fit trong train fold ở thí nghiệm).
3. Nhị phân → {0,1}; nominal nhiều mức → mã 0..k-1 + `meta["nominal_levels"]`; ordinal giữ số.
4. Loại cột id / thời gian theo dõi / nguồn nhãn (`meta["excluded_columns"]` ghi lý do); self-test kiểm tra không còn tên cột nhãn/thời gian.
5. Dedup dòng trùng chính xác (feature + nhãn), trừ dataset có < 3 biến liên tục độ phân giải cao (Haberman).
6. Self-test: `.venv/bin/python -m datasets.loaders` (xác định: load 2 lần bằng nhau; y ∈ {0,1}; dtype; cột cấm). Xuất bản sạch: `--export` → `data/processed/` (gitignored).

## 5. Rủi ro / việc mở
- Label validity yếu ở DS-01 (tiêu chí "expert"), DS-03 (khung thời gian), DS-05 (không phải bệnh), DS-09 (chồng lấn plas–nhãn).
- Missingness mang thông tin ở DS-02 (ALP) và DS-07 → báo cáo kết quả có/không missing-indicator nếu dùng ở P5+.
- Không có patient ID ở hầu hết dataset → không kiểm tra được nhiều bản ghi/bệnh nhân (DS-15 khả năng cao có).
- DS-06 (NHANES) chưa làm; nếu cần thêm dataset liver lớn có interaction thực, đây là ứng viên chính.
