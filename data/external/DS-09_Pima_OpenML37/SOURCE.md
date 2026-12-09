# SOURCE — DS-09 diabetes (OpenML 37)

> File này sinh tự động bởi `datasets/download_external.py` từ metadata OpenML. Không sửa file dữ liệu trong thư mục này.

| Trường | Giá trị |
|---|---|
| Nguồn | OpenML dataset id 37, version 1, status active |
| Trang dataset | https://www.openml.org/d/37 |
| API metadata | https://www.openml.org/api/v1/json/data/37 (lưu nguyên văn: `openml_description.json`) |
| File dữ liệu | https://openml.org/data/v1/download/37/diabetes.arff |
| Ngày tải | 2026-12-09 |
| License (trường `licence` của OpenML) | Public |
| original_data_url (theo OpenML) | https://archive.ics.uci.edu/ml/datasets/pima+indians+diabetes |
| creator / collection_date (theo OpenML) | Peter D. Turney / 1995-03-01 |
| citation (theo OpenML) | https://www.jair.org/index.php/jair/article/view/10129 |
| default_target_attribute | class |
| md5 ARFF khớp OpenML `md5_checksum` | True (`3cbaa3e54586aa88cf6aacb4033e4470`) |

Mô tả đầy đủ (gồm nguồn gốc và trích dẫn yêu cầu bởi người tạo): trường `description` trong `openml_description.json`.

## File đã tải
| File | URL | bytes | sha256 |
|---|---|---|---|
| `openml_description.json` | https://www.openml.org/api/v1/json/data/37 | 4761 | `9c5737c190ab2ed1cfcc84bf1c0a281ece11acd3dce065706217d1b0f5e3d2e7` |
| `diabetes.arff` | https://openml.org/data/v1/download/37/diabetes.arff | 37419 | `4eddd5b2b64679e8888348e306520a393d6a28e1ddc9643cfb76fc5d912d6d40` |

## Ghi chú audit P4.1 (viết tay)
- UCI hiện không còn host Pima (UCI id 34 "Diabetes" là dataset khác). Điều kiện sử dụng gốc của chủ sở hữu (NIDDK) `[UNVERIFIED]`; chỉ có nhãn `licence: Public` của OpenML.
