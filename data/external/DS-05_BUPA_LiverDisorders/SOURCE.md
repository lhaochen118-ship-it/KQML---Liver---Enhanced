# SOURCE — DS-05 Liver Disorders

> File này sinh tự động bởi `datasets/download_external.py` từ metadata của nguồn. Không sửa file dữ liệu trong thư mục này.

| Trường | Giá trị |
|---|---|
| Nguồn | UCI Machine Learning Repository, dataset id 60 |
| Trang dataset | https://archive.ics.uci.edu/dataset/60/liver+disorders |
| API metadata | https://archive.ics.uci.edu/api/dataset?id=60 (lưu nguyên văn: `uci_api_metadata.json`) |
| Ngày tải | 2026-12-09 |
| DOI dataset | 10.24432/C54G67 |
| Creators (theo UCI) | (không liệt kê) |
| Năm tạo (theo UCI) | 2016 ; last_updated: Fri Nov 03 2023 |
| n / số feature (theo UCI) | 345 / 5 ; has_missing_values: no |
| License (trích nguyên văn trang UCI) | License This dataset is licensed under a Creative Commons Attribution 4.0 International (CC BY 4.0) license. This allows for the sharing and adaptation of the datasets for any purpose, provided that the appropriate credit is given. By using the UCI Machine Learning Repository, you acknowledge and ac |
| License (rút gọn) | Creative Commons Attribution 4.0 International (CC BY 4.0) |
| Intro paper (theo UCI) | (UCI không liệt kê intro paper) |
| Trích dẫn dataset (đề xuất theo định dạng UCI) | (không liệt kê). Liver Disorders. UCI Machine Learning Repository. https://doi.org/10.24432/C54G67 |

## File đã tải
| File | URL | bytes | sha256 |
|---|---|---|---|
| `uci_api_metadata.json` | https://archive.ics.uci.edu/api/dataset?id=60 | 3653 | `035bd0a019a070ab4138d82a01cd4db2cb6f7039fbf9010bd97263ed45f7b8d7` |
| `liver_disorders.zip` | https://archive.ics.uci.edu/static/public/60/liver+disorders.zip | 5985 | `839c8b8c3cd0383e2106afa9b97be01305a905c854813de054e87e9efaa52a1c` |
| `uci_data.csv` | https://archive.ics.uci.edu/static/public/60/data.csv | 7343 | `ab7c9f801a6fc0568605bda3796a3962d0b940a19ced4060fb1e2ff98438b5cc` |

## Ghi chú audit P4.1 (viết tay)
- Metadata UCI (trường `additional_info.summary` trong `uci_api_metadata.json`): cột 7 `selector` là biến chia train/test, **không** phải nhãn bệnh; khuyến nghị dùng `drinks` sau khi dichotomise. Dự án dùng y = 1{drinks ≥ 3} (median) — xem `datasets/DATASET_AUDIT_REPORT.md`.
- `noteDuplicates.txt` trong zip: 4 cặp dòng trùng (UCI librarian).
