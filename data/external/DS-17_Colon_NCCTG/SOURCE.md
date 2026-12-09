# SOURCE — DS-17 Colon cancer adjuvant chemotherapy trial (NCCTG/Intergroup 0035; levamisole ± 5-FU), stage B/C

> Sinh tự động bởi `datasets/download_external.py` (hàm `cran`). Không sửa file dữ liệu trong thư mục này.
> Đánh giá độ tin cậy + định nghĩa nhãn: `datasets/REPUTABLE_DATASET_REVIEW.md`.

| Trường | Giá trị |
|---|---|
| Nguồn | CRAN: `survival` 3.8-13 (phân phối có phiên bản, md5 tarball khớp CRAN PACKAGES) |
| Ngày tải | 2026-12-09 |
| License (trường `License` trong DESCRIPTION) | survival: LGPL (>= 2) |
| Trích dẫn nghiên cứu gốc (đã xác minh Crossref/PubMed 2026-12-09) | Moertel CG, Fleming TR, Macdonald JS, et al. Levamisole and fluorouracil for adjuvant therapy of resected colon carcinoma. N Engl J Med 1990;322(6):352-358. doi:10.1056/NEJM199002083220602; Laurie JA et al. J Clin Oncol 1989;7(10):1447-1456. doi:10.1200/JCO.1989.7.10.1447; Moertel CG et al. Ann Intern Med 1995;122(5):321-326. doi:10.7326/0003-4819-122-5-199503010-00001 |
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
| `survival_colon.Rd` | https://cran.r-project.org/src/contrib/survival_3.8-13.tar.gz#survival/man/colon.Rd | 3200 | `dc231706d01d695d8e35153acc49d79187df532318b3991dfada9dfa8ee22069` |
| `survival_DESCRIPTION` | https://cran.r-project.org/src/contrib/survival_3.8-13.tar.gz#survival/DESCRIPTION | 1250 | `8bcd2e8d783a3b73a81591638f497bd82d05ba1c042f33c7d388b1512de5ac9f` |
| `colon.csv` | chuyển định dạng xác định từ `survival_cancer.rda` (object `colon`) bằng rdata==1.1.0 | 131492 | `7b79308d8b5cd457392988ddf93fc5831420a83b20da82342277a05002db8903` |
