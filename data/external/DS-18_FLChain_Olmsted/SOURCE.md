# SOURCE — DS-18 Serum free light chain & mortality, Olmsted County (50% stratified sample, n=7874)

> Sinh tự động bởi `datasets/download_external.py` (hàm `cran`). Không sửa file dữ liệu trong thư mục này.
> Đánh giá độ tin cậy + định nghĩa nhãn: `datasets/REPUTABLE_DATASET_REVIEW.md`.

| Trường | Giá trị |
|---|---|
| Nguồn | CRAN: `survival` 3.8-13 (phân phối có phiên bản, md5 tarball khớp CRAN PACKAGES) |
| Ngày tải | 2026-12-09 |
| License (trường `License` trong DESCRIPTION) | survival: LGPL (>= 2) |
| Trích dẫn nghiên cứu gốc (đã xác minh Crossref/PubMed 2026-12-09) | Dispenzieri A, Katzmann JA, Kyle RA, et al. Use of nonclonal serum immunoglobulin free light chains to predict overall survival in the general population. Mayo Clin Proc 2012;87(6):517-523. doi:10.1016/j.mayocp.2012.03.009; Kyle RA et al. N Engl J Med 2006;354:1362-1369. doi:10.1056/NEJMoa054494 |
| Mô tả / biến | file `*.Rd` trong thư mục này (tài liệu gói, nguyên văn) |
| File loader đọc | CSV chuyển định dạng (xem bảng); `.rda` là bản gốc byte-đúng từ tarball |

## Tarball CRAN (không lưu trong repo)
| Tarball | URL | bytes | checksum |
|---|---|---|---|
| `survival_3.8-13.tar.gz` | https://cran.r-project.org/src/contrib/survival_3.8-13.tar.gz | 8460405 | md5 `f6593695c00b6ee6f23190fff95691f2` (= CRAN PACKAGES) ; sha256 `c3a3781103abd8296bea42a7295852f2f4a5a1e10819ca5096ed01797ad040de` |

## File đã lưu
| File | Nguồn | bytes | sha256 |
|---|---|---|---|
| `survival_flchain.rda` | https://cran.r-project.org/src/contrib/survival_3.8-13.tar.gz#survival/data/flchain.rda | 54240 | `c515cd351432508ec661f21cf96bf16a0030b924d476e6c16a44e32d0ce13878` |
| `survival_flchain.Rd` | https://cran.r-project.org/src/contrib/survival_3.8-13.tar.gz#survival/man/flchain.Rd | 3944 | `a1818a0e0eab0ea9489cdfa5d346f5d214920dbe5ec924506b15a2757e14344e` |
| `survival_DESCRIPTION` | https://cran.r-project.org/src/contrib/survival_3.8-13.tar.gz#survival/DESCRIPTION | 1250 | `8bcd2e8d783a3b73a81591638f497bd82d05ba1c042f33c7d388b1512de5ac9f` |
| `flchain.csv` | chuyển định dạng xác định từ `survival_flchain.rda` (object `flchain`) bằng rdata==1.1.0 | 379937 | `c419d4759e647f93e2367cbe42e5e4f9d58df1d303ac3439cbf32a37c75dc617` |
