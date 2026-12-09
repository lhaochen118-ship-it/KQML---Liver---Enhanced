# SOURCE — DS-01 ILPD (Indian Liver Patient Dataset)

> File này sinh tự động bởi `datasets/download_external.py` từ metadata của nguồn. Không sửa file dữ liệu trong thư mục này.

| Trường | Giá trị |
|---|---|
| Nguồn | UCI Machine Learning Repository, dataset id 225 |
| Trang dataset | https://archive.ics.uci.edu/dataset/225/ilpd+indian+liver+patient+dataset |
| API metadata | https://archive.ics.uci.edu/api/dataset?id=225 (lưu nguyên văn: `uci_api_metadata.json`) |
| Ngày tải | 2026-12-09 |
| DOI dataset | 10.24432/C5D02C |
| Creators (theo UCI) | Bendi Ramana, N. Venkateswarlu |
| Năm tạo (theo UCI) | 2022 ; last_updated: Fri Nov 03 2023 |
| n / số feature (theo UCI) | 583 / 10 ; has_missing_values: no |
| License (trích nguyên văn trang UCI) | License This dataset is licensed under a Creative Commons Attribution 4.0 International (CC BY 4.0) license. This allows for the sharing and adaptation of the datasets for any purpose, provided that the appropriate credit is given. By using the UCI Machine Learning Repository, you acknowledge and ac |
| License (rút gọn) | Creative Commons Attribution 4.0 International (CC BY 4.0) |
| Intro paper (theo UCI) | I. Straw, Honghan Wu (2022). Investigating for bias in healthcare algorithms: a sex-stratified analysis of supervised machine learning models in liver disease prediction. BMJ Health & Care Informatics. DOI: 10.1136%2Fbmjhci-2021-100457 |
| Trích dẫn dataset (đề xuất theo định dạng UCI) | Bendi Ramana, N. Venkateswarlu. ILPD (Indian Liver Patient Dataset). UCI Machine Learning Repository. https://doi.org/10.24432/C5D02C |

## File đã tải
| File | URL | bytes | sha256 |
|---|---|---|---|
| `uci_api_metadata.json` | https://archive.ics.uci.edu/api/dataset?id=225 | 5079 | `82458c6693a2f1b032ca5a914277bad31578782e072f799d0fdb68010a806ac8` |
| `ilpd_indian_liver_patient_dataset.zip` | https://archive.ics.uci.edu/static/public/225/ilpd+indian+liver+patient+dataset.zip | 23931 | `60e18fbfe7f84daf58c178ea280ba5fe8db7e2507aabce01b57425b3b822cf0b` |
| `uci_data.csv` | https://archive.ics.uci.edu/static/public/225/data.csv | 23817 | `dbb065e6bf2b226b6d9c04f066ddc0b45173861dfb3a4df83f3710d3927ef5de` |

## Ghi chú audit P4.1 (viết tay)
- File trong zip (`Indian Liver Patient Dataset (ILPD).csv`) không có dòng header; sau khi gán header của bản repo, giá trị **trùng 100%** với `data/raw/IndianLiverPatientDataset(ILPD).csv` (583 × 11) — kiểm tra bởi `datasets/audit_datasets.py` (`ilpd_repo_vs_uci`). Bản dùng trong dự án vẫn là `data/raw/` (D-010).
- UCI mô tả nhãn là "Selector field used to split the data into two sets (labeled by the experts)"; 1 = liver patient, 2 = non-patient.
