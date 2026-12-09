# SOURCE — DS-07 Chronic Kidney Disease

> File này sinh tự động bởi `datasets/download_external.py` từ metadata của nguồn. Không sửa file dữ liệu trong thư mục này.

| Trường | Giá trị |
|---|---|
| Nguồn | UCI Machine Learning Repository, dataset id 336 |
| Trang dataset | https://archive.ics.uci.edu/dataset/336/chronic+kidney+disease |
| API metadata | https://archive.ics.uci.edu/api/dataset?id=336 (lưu nguyên văn: `uci_api_metadata.json`) |
| Ngày tải | 2026-12-09 |
| DOI dataset | 10.24432/C5G020 |
| Creators (theo UCI) | L. Rubini, P. Soundarapandian, P. Eswaran |
| Năm tạo (theo UCI) | 2015 ; last_updated: Mon Mar 04 2024 |
| n / số feature (theo UCI) | 400 / 24 ; has_missing_values: yes |
| License (trích nguyên văn trang UCI) | License This dataset is licensed under a Creative Commons Attribution 4.0 International (CC BY 4.0) license. This allows for the sharing and adaptation of the datasets for any purpose, provided that the appropriate credit is given. By using the UCI Machine Learning Repository, you acknowledge and ac |
| License (rút gọn) | Creative Commons Attribution 4.0 International (CC BY 4.0) |
| Intro paper (theo UCI) | (UCI không liệt kê intro paper) |
| Trích dẫn dataset (đề xuất theo định dạng UCI) | L. Rubini, P. Soundarapandian, P. Eswaran. Chronic Kidney Disease. UCI Machine Learning Repository. https://doi.org/10.24432/C5G020 |

## File đã tải
| File | URL | bytes | sha256 |
|---|---|---|---|
| `uci_api_metadata.json` | https://archive.ics.uci.edu/api/dataset?id=336 | 6786 | `e30f1f6e3dae91c6924c6b2cdbdc9bda213680e552adc16146c72f9fd2bd7522` |
| `chronic_kidney_disease.zip` | https://archive.ics.uci.edu/static/public/336/chronic+kidney+disease.zip | 19410 | `3f0d0e5bab0f453165acfa2c77eae695393089c5b338cb4cd98339c96a26a585` |
| `uci_data.csv` | https://archive.ics.uci.edu/static/public/336/data.csv | 45092 | `0eeea8d17f5ad8792d854999d6ddf1602ec4e116616f6ccdfdaef0ba8109e694` |

## Ghi chú audit P4.1 (viết tay)
- Zip UCI chỉ chứa `Chronic_Kidney_Disease.rar`; môi trường không có `unrar` → loader dùng `uci_data.csv` (bản CSV do UCI phục vụ). Bản này còn lỗi định dạng đã biết (`'\tno'`, `'ckd\t'`) — loader strip khoảng trắng; raw không bị sửa.
