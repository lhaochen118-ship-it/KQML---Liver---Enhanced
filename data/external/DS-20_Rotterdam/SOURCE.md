# SOURCE — DS-20 Rotterdam tumour bank primary breast cancer (n=2982) — RESERVE, không dùng để tuning

> Sinh tự động bởi `datasets/download_external.py` (hàm `cran`). Không sửa file dữ liệu trong thư mục này.
> Đánh giá độ tin cậy + định nghĩa nhãn: `datasets/REPUTABLE_DATASET_REVIEW.md`.

| Trường | Giá trị |
|---|---|
| Nguồn | CRAN: `survival` 3.8-13 (phân phối có phiên bản, md5 tarball khớp CRAN PACKAGES) |
| Ngày tải | 2026-12-09 |
| License (trường `License` trong DESCRIPTION) | survival: LGPL (>= 2) |
| Trích dẫn nghiên cứu gốc (đã xác minh Crossref/PubMed 2026-12-09) | Foekens JA, Peters HA, Look MP, et al. The urokinase system of plasminogen activation and prognosis in 2780 breast cancer patients. Cancer Res 2000;60(3):636-643. PMID 10676647; Royston P, Altman DG. BMC Med Res Methodol 2013;13:33. doi:10.1186/1471-2288-13-33 |
| Mô tả / biến | file `*.Rd` trong thư mục này (tài liệu gói, nguyên văn) |
| File loader đọc | CSV chuyển định dạng (xem bảng); `.rda` là bản gốc byte-đúng từ tarball |

## Tarball CRAN (không lưu trong repo)
| Tarball | URL | bytes | checksum |
|---|---|---|---|
| `survival_3.8-13.tar.gz` | https://cran.r-project.org/src/contrib/survival_3.8-13.tar.gz | 8460405 | md5 `f6593695c00b6ee6f23190fff95691f2` (= CRAN PACKAGES) ; sha256 `c3a3781103abd8296bea42a7295852f2f4a5a1e10819ca5096ed01797ad040de` |

## File đã lưu
| File | Nguồn | bytes | sha256 |
|---|---|---|---|
| `survival_cancer.rda` | https://cran.r-project.org/src/contrib/survival_3.8-13.tar.gz#survival/data/cancer.rda | 171118 | `31f15835cfc5cb7c3b1ba0556acc4c9a34f4ab318cb2a28ba47b2a6045cd773f` |
| `survival_rotterdam.Rd` | https://cran.r-project.org/src/contrib/survival_3.8-13.tar.gz#survival/man/rotterdam.Rd | 4077 | `0b0205cc2aac95edfddc4d70d9182d32767547d10121349b9f2339184a593e96` |
| `survival_DESCRIPTION` | https://cran.r-project.org/src/contrib/survival_3.8-13.tar.gz#survival/DESCRIPTION | 1250 | `8bcd2e8d783a3b73a81591638f497bd82d05ba1c042f33c7d388b1512de5ac9f` |
| `rotterdam.csv` | chuyển định dạng xác định từ `survival_cancer.rda` (object `rotterdam`) bằng rdata==1.1.0 | 154725 | `bea2d12e7b8189c61737fd27dc8e6a8ccd53942d0fc496616ed414e1b61badba` |
