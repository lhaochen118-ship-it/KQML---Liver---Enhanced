# SOURCE — DS-19 Heart Disease

> File này sinh tự động bởi `datasets/download_external.py` từ metadata của nguồn. Không sửa file dữ liệu trong thư mục này.

| Trường | Giá trị |
|---|---|
| Nguồn | UCI Machine Learning Repository, dataset id 45 |
| Trang dataset | https://archive.ics.uci.edu/dataset/45/heart+disease |
| API metadata | https://archive.ics.uci.edu/api/dataset?id=45 (lưu nguyên văn: `uci_api_metadata.json`) |
| Ngày tải | 2026-12-09 |
| DOI dataset | 10.24432/C52P4X |
| Creators (theo UCI) | Andras Janosi, William Steinbrunn, Matthias Pfisterer, Robert Detrano |
| Năm tạo (theo UCI) | 1989 ; last_updated: Fri Nov 03 2023 |
| n / số feature (theo UCI) | 303 / 13 ; has_missing_values: yes |
| License (trích nguyên văn trang UCI) | License This dataset is licensed under a Creative Commons Attribution 4.0 International (CC BY 4.0) license. This allows for the sharing and adaptation of the datasets for any purpose, provided that the appropriate credit is given. By using the UCI Machine Learning Repository, you acknowledge and ac |
| License (rút gọn) | Creative Commons Attribution 4.0 International (CC BY 4.0) |
| Intro paper (theo UCI) | R. Detrano, A. Jánosi, W. Steinbrunn, M. Pfisterer, J. Schmid, S. Sandhu, K. Guppy, S. Lee, V. Froelicher (1989). International application of a new probability algorithm for the diagnosis of coronary artery disease.. American Journal of Cardiology. DOI: None |
| Trích dẫn dataset (đề xuất theo định dạng UCI) | Andras Janosi, William Steinbrunn, Matthias Pfisterer, Robert Detrano. Heart Disease. UCI Machine Learning Repository. https://doi.org/10.24432/C52P4X |

## File đã tải
| File | URL | bytes | sha256 |
|---|---|---|---|
| `uci_api_metadata.json` | https://archive.ics.uci.edu/api/dataset?id=45 | 9622 | `88cbc5a8918cb2f0103134233989b71efc52178dc3f2c197c32711e300c3d14b` |
| `heart_disease.zip` | https://archive.ics.uci.edu/static/public/45/heart+disease.zip | 128894 | `b17cd273da9ce1caa4710fce80227ea454d4dbf9fcbc8e6a9121672751563adc` |
| `uci_data.csv` | https://archive.ics.uci.edu/static/public/45/data.csv | 11334 | `868cd646a53ffbc55611192bae7496911a163937c185710f6b8aa11549b88df1` |

## Ghi chú DS-19 (thêm tay, REPUTABLE_DATASET_REVIEW 2026-12-09)
- Cùng file zip UCI 45 với DS-08 (sha256 `heart_disease.zip` giống hệt). DS-19 dùng thành viên `processed.hungarian.data`
  (Hungarian Institute of Cardiology, Budapest; PI Andras Janosi), KHÔNG dùng Cleveland.
- Yêu cầu của tác giả (heart-disease.names): công bố phải nêu tên PI của từng cơ sở (Budapest: Andras Janosi, M.D.).
- Nghiên cứu gốc: Detrano R et al. Am J Cardiol 1989;64(5):304-310. doi:10.1016/0002-9149(89)90524-9 (đã xác minh Crossref).
