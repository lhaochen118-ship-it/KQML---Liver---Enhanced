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
