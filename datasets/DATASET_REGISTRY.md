# Dataset Registry

Cập nhật P4.1: 2026-12-09. Chi tiết audit: `datasets/DATASET_AUDIT_REPORT.md`; thống kê: `datasets/audit_stats.json`;
loader thống nhất: `datasets/loaders.py` (`load(ds_id) -> (X, y, meta)`); tải lại raw: `datasets/download_external.py`.
Interaction screening: `experiments/E020_interaction_screening/`. Chỉ dùng dataset uy tín (D-028): `datasets/REPUTABLE_DATASET_REVIEW.md`. Phân vùng cuối: D-029 / PREREGISTRATION addendum A2.

## Có trong repo
| ID | Dataset | File | sha256 | Kích thước | Nhãn | Nguồn / license | Audit |
|---|---|---|---|---|---|---|---|
| DS-01 | ILPD (Indian Liver Patient Dataset) | `data/raw/IndianLiverPatientDataset(ILPD).csv` | `087742ae192b7391e194eba5b332cadbc230a7f847289a6a1684539a7905bac3` | 583 × 10 feature + nhãn | `Sickness`: 1 = liver patient (416), 2 → 0 = non-patient (167) | UCI ML Repository id 225 (Ramana, Prasad, Babu 2011); khôi phục từ git history repo gốc (commit trước `c49b57f`). License UCI: CC BY 4.0 — **đã xác minh P4.1** (trang UCI 2026-12-09); giá trị trùng 100% với file zip UCI (`data/external/DS-01_ILPD_UCI/`) | E000 + **P4.1 ✅**: 4 missing ở A/G (MCAR hợp lý); 13 dòng trùng chính xác; 18 dòng bị loại thủ công (PF-03); sau load_ilpd: drop18 554 (403/151), keep18 570 (406/164); tuổi > 89 mã hoá 90 (**đã xác minh** theo metadata UCI) |

Biến: Age, Gender (Male→0, Female→1), TB, DB, Alkphos, Sgpt, Sgot, TP, ALB, A/G. Lưu ý audit P4.1: cùng bệnh nhân nhiều bản ghi? (không có patient ID — giới hạn); tuổi 90 bị cắt (theo mô tả UCI — đã xác minh P4.1).

## Đã tải & audit — P4.1 (raw trong `data/external/<ID>_*/`, mỗi thư mục có `SOURCE.md` + `SHA256SUMS`)
| ID | Dataset | File raw dùng bởi loader | sha256 (file raw) | n × d (sau làm sạch) | Nhãn nhị phân (dương) | Nguồn / license | Audit |
|---|---|---|---|---|---|---|---|
| DS-02 | HCV data | `DS-02_HCV/hcv_data.zip:hcvdat0.csv` | `0fafa2c4ae94db98b95f35cd41e9f4cedbd1e105282ab0cd7b5ed3effe5a05d8` | 608 × 12 | HCV patient (hepatitis/fibrosis/cirrhosis) vs blood donor; loại 7 suspect donor (75) | UCI 571, doi 10.24432/C5D612; CC BY 4.0 | ⚠️ có điều kiện: case–control (spectrum bias); ALP missing 100% ở bệnh nhân (MNAR, không dùng missing-indicator) |
| DS-03 | Hepatitis | `DS-03_Hepatitis/hepatitis.zip:hepatitis.data` | `8573c2898714fb32ef8162291dcabd483a1ba9701123cab262f5acace3112d87` | 155 × 19 | DIE vs LIVE (32) | UCI 46, doi 10.24432/C5Q59J; CC BY 4.0; nguồn lâm sàng "unknown" | ⚠️ có điều kiện: n nhỏ; 48% dòng có missing (PROTIME 43%); khung thời gian tử vong không mô tả |
| DS-04 | Cirrhosis (Mayo PBC, RCT subset) | `DS-04_Cirrhosis_MayoPBC/cirrhosis_patient_survival_prediction_dataset-1.zip:cirrhosis.csv` | `f60d6eb4591cd5aa4a65ca6d3f1b054a9b09203ab219730288743cc2103655b8` | 269 × 17 | tử vong ≤ 4 năm vs sống > 4 năm; loại 43 kiểm duyệt/ghép gan trước mốc; chỉ 312 bệnh nhân RCT (75) | UCI 878, doi 10.24432/C5R02G; CC BY 4.0; Dickson et al. 1989 Hepatology | ✅ có lưu ý: loại N_Days/Status (leakage); dữ liệu 1974–84 |
| DS-05 | BUPA Liver Disorders | `DS-05_BUPA_LiverDisorders/liver_disorders.zip:bupa.data` | `839c8b8c3cd0383e2106afa9b97be01305a905c854813de054e87e9efaa52a1c` | 341 × 5 | `drinks ≥ 3` (median split) (173); **không dùng `selector`** | UCI 60, doi 10.24432/C54G67; CC BY 4.0; L-024 | ⚠️ có điều kiện: nhãn = mức uống rượu, **không phải bệnh gan**; 4 dòng trùng (UCI note) đã loại |
| DS-07 | Chronic Kidney Disease | `DS-07_CKD/uci_data.csv` (zip gốc chỉ có .rar) | `0eeea8d17f5ad8792d854999d6ddf1602ec4e116616f6ccdfdaef0ba8109e694` | 400 × 24 | ckd (250) | UCI 336, doi 10.24432/C5G020; CC BY 4.0 | ⚠️ có điều kiện: gần tách được (hemo AUROC 0.97); missingness dự đoán nhãn (AUROC #missing 0.82); giá trị phi sinh lý (pot 47, sod 4.5) |
| DS-08 | Heart Disease (Cleveland) | `DS-08_HeartDisease_Cleveland/heart_disease.zip:processed.cleveland.data` | `b17cd273da9ce1caa4710fce80227ea454d4dbf9fcbc8e6a9121672751563adc` | 303 × 13 | num > 0 (139) | UCI 45, doi 10.24432/C52P4X; CC BY 4.0; Detrano et al. 1989 | ✅ |
| DS-09 | Pima Indians Diabetes | `DS-09_Pima_OpenML37/diabetes.arff` | `4eddd5b2b64679e8888348e306520a393d6a28e1ddc9643cfb76fc5d912d6d40` | 768 × 8 | tested_positive (268) | OpenML 37 `licence: Public`; bản UCI không còn; điều kiện gốc NIDDK `[UNVERIFIED]` | ⚠️ có điều kiện: 0 → NaN (insu 49%, skin 30%); plas chồng lấn định nghĩa nhãn `[UNVERIFIED]` |
| DS-10 | Breast Cancer Wisconsin (Diagnostic) | `DS-10_WDBC/breast_cancer_wisconsin_diagnostic.zip:wdbc.data` | `bc154869ef13f753f9e2b5a17e248cfe1ba4b6721db7c4da9f4880e40b05d3af` | 569 × 30 | malignant (212) | UCI 17, doi 10.24432/C5DW2B; CC BY 4.0 | ✅ (ceiling; đa cộng tuyến mạnh) |
| DS-11 | Haberman's Survival | `DS-11_Haberman_OpenML43/haberman.arff` | `ace4afc95cd85865c060d2abebd9cd807da6bdfdeebf94fd44373d71ca9ee390` | 306 × 3 | chết ≤ 5 năm sau mổ (81) | OpenML 43 `Public`; UCI 43 doi 10.24432/C5XK51 CC BY 4.0 | ✅ (17 dòng trùng giữ lại — hợp lý với 3 biến nguyên) |
| DS-12 | Vertebral Column 2C | `DS-12_VertebralColumn_OpenML1524/vertebra-column.arff` | `53c237fab381bd34bf4a86f3eb5a345556a3f019baf331018af802a8987c2cad` | 310 × 6 | abnormal (210) | OpenML 1524 `Public`; UCI 212 doi 10.24432/C5K89B CC BY 4.0 | ✅ có lưu ý: pelvic_incidence = pelvic_tilt + sacral_slope (chính xác) |
| DS-13 | Thoracic Surgery | `DS-13_ThoracicSurgery_OpenML4329/thoracic_surgery.arff` | `a92b446b681138619ac3e210d5641744fe77b039c2b7219456a21533e36f3015` | 470 × 16 | tử vong ≤ 1 năm (70) | OpenML 4329 `Public`; UCI 277 doi 10.24432/C5Z60N CC BY 4.0; Zięba et al. 2014 | ⚠️ có điều kiện: PRE5 > PRE4 ở 22 dòng (phi sinh lý); 3 feature gần hằng |
| DS-14 | Heart Failure Clinical Records | `DS-14_HeartFailure/heart_failure_clinical_records.zip:heart_failure_clinical_records_dataset.csv` | `f0739603e2f9573ffc7d509573cbf9bcb4cc889e4eea0f35a75bec68fc9163d7` | 290 × 11 | tử vong ≤ 60 ngày; loại 9 kiểm duyệt trước mốc (54) | UCI 519, doi 10.24432/C5Z89R; CC BY 4.0; Chicco & Jurman 2020 | ⚠️ có điều kiện: `time` là leakage (đã loại); platelets 263358.03 × 25 (impute ở nguồn?) |
| DS-15 | Diabetic Retinopathy Debrecen | `DS-15_DiabeticRetinopathy/diabetic_retinopathy_debrecen.zip:messidor_features.arff` | `64ee2dbaffc69dab77cc0fb7458fa93cb21a20f15938cafacdc195a5e2226b2c` | 1146 × 19 | có dấu hiệu DR (606) | UCI 329, doi 10.24432/C5XP4P; CC BY 4.0; Antal & Hajdu 2014 | ⚠️ có điều kiện: feature là output thuật toán; 5 dòng trùng đã loại; nhiều ảnh/bệnh nhân `[UNVERIFIED]` |

sha256 đầy đủ: `SHA256SUMS` trong từng thư mục (loader kiểm tra mỗi lần đọc).

## Thêm sau thẩm định uy tín — D-028/D-029 (raw trong `data/external/DS-16..DS-20_*/`, loader `datasets/loaders.py`)
| ID | Dataset | n × d | Nhãn (dương) | Nguồn | Vùng |
|---|---|---|---|---|---|
| DS-16 | GBSG2 (German Breast Cancer Study Group RCT) | 555 × 8 | tái phát/tử vong ≤ 3 năm (40.4%) | Schumacher 1994 JCO, doi:10.1200/JCO.1994.12.10.2086 | **confirmatory** (chỉ thống kê mô tả) |
| DS-17 | Colon cancer adjuvant trial (NCCTG/Intergroup) | 915 × 11 | tái phát/tử vong ≤ 5 năm (52.2%) | Moertel 1990 NEJM, doi:10.1056/NEJM199002083220602 | development |
| DS-18 | FLChain (Olmsted County) | 7679 × 7 | tử vong ≤ 5 năm (12.2%) | Dispenzieri 2012 Mayo Clin Proc, doi:10.1016/j.mayocp.2012.03.009 | development (subsample 2000/fold, A2) |
| DS-19 | Heart Disease — Hungarian site | 293 × 10 | num > 0 (36.2%) | Detrano 1989 Am J Cardiol, doi:10.1016/0002-9149(89)90524-9 | development |
| DS-20 | Rotterdam breast cancer | 2837 × 10 | tái phát/tử vong ≤ 5 năm (44.6%) | Foekens 2000 Cancer Res, PMID 10676647 | dự trữ (không dùng cho claim) |

## Bị loại theo D-028 (không dùng ở bất kỳ vùng nào)
DS-03 Hepatitis, DS-05 BUPA, DS-07 CKD, DS-09 Pima, DS-11 Haberman, DS-12 Vertebral, DS-13 Thoracic, DS-15 Diabetic Retinopathy — lý do: D-028. File raw giữ lại để tái lập lịch sử E020.

## Bị loại / hoãn
| ID | Dataset | Quyết định | Lý do |
|---|---|---|---|
| — | BUPA với `selector` làm nhãn | ❌ | selector là biến chia train/test (metadata UCI; L-024) |
| — | Parkinsons (UCI 174 / OpenML 1488) | ❌ chưa thu thập | 195 bản ghi / 31 người → CV theo dòng rò rỉ danh tính; cần group CV |
| — | Breast-w (OpenML 15), Heart-statlog (OpenML 53), hepatitis (OpenML 55), ILPD (OpenML 1480) | ❌ | trùng/chồng lấn DS-10, DS-08, DS-03, DS-01 |
| DS-06 | NHANES-derived liver/NAFLD cohort | ⏸ hoãn | cần xây nhãn (elastography/index) + điều kiện CDC; chưa làm trong P4.1 lượt này |
| DS-OML | OpenML-CC18 subset | ◐ một phần | đã lấy 4 dataset OpenML y sinh (DS-09, DS-11..DS-13); chưa lấy subset tabular không y sinh |
| DS-SYN | Synthetic interaction suite | ⏸ P4.5 | ground truth ANOVA |

## Phân vùng exploratory/development/confirmatory (D-029, PREREGISTRATION A2 — khoá)
Exploratory: synthetic 0–9, DS-01 ILPD drop18 · Development: DS-08, DS-17, DS-18, DS-19 · Confirmatory: DS-04, DS-14, DS-16, synthetic 1000–1019 · Sanity: DS-02, DS-10 · Dự trữ: DS-20.

## Interaction screening (E020, P4.2 — sơ bộ)
ΔAUROC EBM pair − main [CI95, Nadeau–Bengio, 15 fold]: DS-15 +0.033 [+0.015, +0.050] (nhưng LR ≥ EBM_pair → nghi artifact cộng tuyến);
mọi dataset khác CI chứa 0 (ILPD drop18 −0.002 [−0.011, +0.007]); ceiling: DS-02, DS-07, DS-10. Chi tiết: `experiments/E020_interaction_screening/README.md`.
