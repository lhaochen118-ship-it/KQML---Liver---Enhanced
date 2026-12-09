# Dataset Registry

## Có trong repo
| ID | Dataset | File | sha256 | Kích thước | Nhãn | Nguồn / license | Audit |
|---|---|---|---|---|---|---|---|
| DS-01 | ILPD (Indian Liver Patient Dataset) | `data/raw/IndianLiverPatientDataset(ILPD).csv` | `087742ae192b7391e194eba5b332cadbc230a7f847289a6a1684539a7905bac3` | 583 × 10 feature + nhãn | `Sickness`: 1 = liver patient (416), 2 → 0 = non-patient (167) | UCI ML Repository id 225 (Ramana, Prasad, Babu 2011); khôi phục từ git history repo gốc (commit trước `c49b57f`). License UCI: CC BY 4.0 — **xác minh ở P4.1** | sơ bộ (E000): 4 missing ở A/G; 13 dòng trùng chính xác; 18 dòng bị loại thủ công trong notebook gốc (PF-03) |

Biến: Age, Gender (Male→0, Female→1), TB, DB, Alkphos, Sgpt, Sgot, TP, ALB, A/G. Lưu ý audit P4.1: cùng bệnh nhân nhiều bản ghi? (không có patient ID — giới hạn); tuổi 90 bị cắt (theo mô tả UCI — xác minh).

## Ứng viên (chưa tải, chưa audit) — P4.1
| ID | Dataset | Bài toán | Ghi chú cần kiểm tra |
|---|---|---|---|
| DS-02 | HCV data (UCI) | blood donor vs hepatitis/fibrosis/cirrhosis (multi-class) | ~615 mẫu, xét nghiệm sinh hoá; định nghĩa nhãn, binary hoá hợp lý |
| DS-03 | Hepatitis (UCI) | sống/tử vong | 155 mẫu, nhiều missing |
| DS-04 | Cirrhosis Patient Survival Prediction (UCI, Mayo PBC) | status / survival | ~418 mẫu; có thể dùng survival |
| DS-05 | BUPA Liver Disorders (UCI) | — | **target thường bị dùng sai** (L-024); chỉ dùng nếu định nghĩa nhãn hợp lệ (vd. regression `drinks`) |
| DS-06 | NHANES-derived liver/NAFLD cohort | NAFLD (định nghĩa từ elastography/index) | cần xây nhãn cẩn thận; điều kiện sử dụng CDC |
| DS-07+ | Y sinh ngoài gan: CKD, Heart disease (Cleveland), Pima diabetes, WDBC | tổng quát hoá | dataset kinh điển, có vấn đề chất lượng đã biết |
| DS-OML | OpenML-CC18 / tabular benchmark subset | tổng quát hoá tabular | chọn theo n ≤ 2 000, d ≤ 50 |
| DS-SYN | Synthetic interaction suite | ground truth ANOVA | thiết kế ở P4.5 |
Phân vùng exploratory/development/confirmatory sẽ quyết định ở P4.3 và ghi ở đây.

## P4.1 — audit tự động (E020, 2026-12-09) — dữ liệu tải từ UCI vào `data/external/` (sha256 trong `experiments/E020_dataset_audit/results.json`)

| ID | Dataset (UCI id) | Nhãn nhị phân dùng | n | d (num/cat) | tỉ lệ dương | missing (ô / dòng) | trùng | LR AUROC 5×2 (headroom) | Nhận xét |
|---|---|---|---|---|---|---|---|---|---|
| DS-01 | ILPD (official UCI file) (225) | 1 = liver patient (Selector==1) | 583 | 10 (9/1) | 0.71 | 0.001 / 4 | 13 | 0.745 ± 0.034 | file UCI chính thức **trùng từng ô** với `data/raw` (chỉ khác tên cột A/G Ratio, Selector); API UCI ghi `has_missing_values: no` nhưng file có 4 ô trống ở A/G — mâu thuẫn metadata |
| DS-02 | HCV data (571) | 1 = hepatitis/fibrosis/cirrhosis, 0 = blood donor; '0s=suspect Blood Donor' (7) excluded | 608 | 12 (11/1) | 0.12 | 0.004 / 26 | 0 | 0.973 ± 0.022 | gần trần + mất cân bằng mạnh → ít giá trị so sánh AUROC; có thể dùng multi-class/fibrosis staging |
| DS-03 | Hepatitis (46) | 1 = DIE, 0 = LIVE | 155 | 19 (19/0) | 0.21 | 0.057 / 75 | 0 | 0.842 ± 0.079 | n nhỏ (155), missing nhiều nhất ở Protime → phù hợp small-data regime |
| DS-04 | Cirrhosis (Mayo PBC) (878) | 1 = histologic stage 4 vs 1-3 (diagnostic proxy); Status/N_Days are censored survival -> NOT used as a binary label (censoring); rows with missing Stage dropped | 412 | 16 (6/10) | 0.35 | 0.138 / 100 | 0 | 0.771 ± 0.059 | nhãn proxy (stage 4); Status/N_Days có kiểm duyệt (censoring) → không dùng làm nhãn nhị phân; còn headroom |
| DS-07a | Chronic Kidney Disease (336) | 1 = ckd | 400 | 24 (14/10) | 0.62 | 0.105 / 242 | 0 | 1.000 ± 0.000 | trần (AUROC ≈ 1) → loại khỏi so sánh hiệu năng (chỉ dùng sanity) |
| DS-07b | Heart Disease (Cleveland) (45) | 1 = num > 0 (Cleveland) | 303 | 13 (13/0) | 0.46 | 0.002 / 6 | 0 | 0.900 ± 0.040 | headroom vừa |
| DS-07c | Breast Cancer Wisconsin (Diagnostic) (17) | 1 = malignant | 569 | 30 (30/0) | 0.37 | 0.000 / 0 | 0 | 0.994 ± 0.005 | gần trần → hạn chế |
| DS-05 | BUPA Liver Disorders (60) | — | 345 | 5 | — | — | — | — | **loại** khỏi bài toán phân loại: `selector` không phải nhãn bệnh (L-024, chờ xác minh P3) |

License: API UCI không trả trường license; trang dataset UCI ghi CC BY 4.0 cho phần lớn dataset — **cần xác minh từng trang** trước khi phân phối lại (P4.1 còn mở). Headroom probe chỉ mô tả độ khó, không chọn mô hình; phân vùng exploratory/development/confirmatory quyết định ở P4.3 (chưa làm). Kết luận sơ bộ: dataset có headroom cho so sánh phương pháp = ILPD, Cirrhosis (stage), Hepatitis, Heart; CKD/WDBC/HCV gần trần.
