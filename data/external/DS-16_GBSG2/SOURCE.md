# SOURCE — DS-16 German Breast Cancer Study Group 2 (GBSG2) — 686 bệnh nhân hoàn chỉnh

> Sinh tự động bởi `datasets/download_external.py` (hàm `cran`). Không sửa file dữ liệu trong thư mục này.
> Đánh giá độ tin cậy + định nghĩa nhãn: `datasets/REPUTABLE_DATASET_REVIEW.md`.

| Trường | Giá trị |
|---|---|
| Nguồn | CRAN: `survival` 3.8-13, `TH.data` 1.1-5 (phân phối có phiên bản, md5 tarball khớp CRAN PACKAGES) |
| Ngày tải | 2026-12-09 |
| License (trường `License` trong DESCRIPTION) | survival: LGPL (>= 2); TH.data: GPL-3 |
| Trích dẫn nghiên cứu gốc (đã xác minh Crossref/PubMed 2026-12-09) | Schumacher M, Bastert G, Bojar H, et al. Randomized 2x2 trial evaluating hormonal treatment and the duration of chemotherapy in node-positive breast cancer patients. J Clin Oncol 1994;12(10):2086-2093. doi:10.1200/JCO.1994.12.10.2086; Sauerbrei W, Royston P. JRSS A 1999;162(1):71-94. doi:10.1111/1467-985X.00122; Royston P, Altman DG. BMC Med Res Methodol 2013;13:33. doi:10.1186/1471-2288-13-33 |
| Mô tả / biến | file `*.Rd` trong thư mục này (tài liệu gói, nguyên văn) |
| File loader đọc | CSV chuyển định dạng (xem bảng); `.rda` là bản gốc byte-đúng từ tarball |

## Tarball CRAN (không lưu trong repo)
| Tarball | URL | bytes | checksum |
|---|---|---|---|
| `survival_3.8-13.tar.gz` | https://cran.r-project.org/src/contrib/survival_3.8-13.tar.gz | 8460405 | md5 `f6593695c00b6ee6f23190fff95691f2` (= CRAN PACKAGES) ; sha256 `c3a3781103abd8296bea42a7295852f2f4a5a1e10819ca5096ed01797ad040de` |
| `TH.data_1.1-5.tar.gz` | https://cran.r-project.org/src/contrib/TH.data_1.1-5.tar.gz | 8579955 | md5 `399d57a67a697c40c74a86db3678ae8a` (= CRAN PACKAGES) ; sha256 `c4dc350a34c674e6c96ee74c100a071a37a2fe924026f0ca1eed0958138e2660` |

## File đã lưu
| File | Nguồn | bytes | sha256 |
|---|---|---|---|
| `survival_cancer.rda` | https://cran.r-project.org/src/contrib/survival_3.8-13.tar.gz#survival/data/cancer.rda | 171118 | `31f15835cfc5cb7c3b1ba0556acc4c9a34f4ab318cb2a28ba47b2a6045cd773f` |
| `survival_gbsg.Rd` | https://cran.r-project.org/src/contrib/survival_3.8-13.tar.gz#survival/man/gbsg.Rd | 1861 | `131d18e3c2840625c46dba2cab1f5d539255b11f8a7da1749aca0e3c73dd73f0` |
| `survival_DESCRIPTION` | https://cran.r-project.org/src/contrib/survival_3.8-13.tar.gz#survival/DESCRIPTION | 1250 | `8bcd2e8d783a3b73a81591638f497bd82d05ba1c042f33c7d388b1512de5ac9f` |
| `TH.data_GBSG2.rda` | https://cran.r-project.org/src/contrib/TH.data_1.1-5.tar.gz#TH.data/data/GBSG2.rda | 6535 | `38e83c3389c42c47d92cfb69f37421c02016cf63d2ec8ba8602c5e51ee366730` |
| `TH.data_GBSG2.Rd` | https://cran.r-project.org/src/contrib/TH.data_1.1-5.tar.gz#TH.data/man/GBSG2.Rd | 1912 | `02b4ae9281f7b9e33f11683c47efc2171f1218f4f19bb48f6fb631888f0219d4` |
| `TH.data_DESCRIPTION` | https://cran.r-project.org/src/contrib/TH.data_1.1-5.tar.gz#TH.data/DESCRIPTION | 716 | `72f95b257a98a407a8097736a5276b07c71626940d7693d54018e4490fa717e9` |
| `gbsg.csv` | chuyển định dạng xác định từ `survival_cancer.rda` (object `gbsg`) bằng rdata==1.1.0 | 21407 | `5c57a35219b3b7b5edd86534df028f3a7117e9293376da9b37682ebbb73cfdb4` |
| `GBSG2_THdata.csv` | chuyển định dạng xác định từ `TH.data_GBSG2.rda` (object `GBSG2`) bằng rdata==1.1.0 | 21819 | `695954dbed9eaa619f9854f6c945bdccf5b21b12ea3fb46bd28797b9e8284d49` |
