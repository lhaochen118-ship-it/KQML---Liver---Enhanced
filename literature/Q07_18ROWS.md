# Q-07 — Nguồn và tiêu chí loại 18 dòng ILPD

| | |
|---|---|
| Ngày | 2026-12-09 |
| Câu hỏi | Paper Q1 nào khuyến nghị loại 18 dòng ILPD (D-010), theo tiêu chí gì; 18 chỉ số trong `src/kqml/data.py::DROP_IDX_18` khớp đến đâu? |
| Mức truy cập | **Toàn văn** Donaire et al. (2026) — PDF open access (CC BY-NC) từ kho Vilnius University: https://epublications.vu.lt/object/elaba:268901875/268901875.pdf (19 trang, header "Engineering Applications of Artificial Intelligence 164 (2026) 113240", tải và trích bằng `pdftotext -layout` ngày 2026-12-09). Không truy cập được GitHub repo của tác giả (LauraMDonaire/QML-Liver) từ phiên này. |
| Script | `literature/scripts/match_donaire_table8.py` (chỉ đọc `data/raw/`) |

## 1. Kết luận ngắn
1. **Nguồn**: L-028f — Donaire, Ortega, Orts, Martín Garzón, Filatovas, "A hybrid quantum-classical approach for liver disease detection using quantum machine learning", *Engineering Applications of Artificial Intelligence* 164, 113240 (2026; online 22-11-2025), DOI **10.1016/j.engappai.2025.113240** (Crossref verified). Xếp hạng "Q1" của tạp chí: theo các trang tổng hợp thứ cấp là SJR Q1 — **chưa kiểm tra trực tiếp trên SCImago/JCR** `[UNVERIFIED]`.
2. **Bài này không "khuyến nghị" người khác loại dòng.** Họ *báo cáo* rằng chính họ đã loại 18 bản ghi **khỏi test set** của họ, vì các bản ghi này **bị chính mô hình của họ phân loại sai trong cả 10 lần chạy** (p. 6, §4.2 bước 4; Table 8, p. 12; Appendix, p. 13). Table 8 được công bố "for reproducibility reasons".
3. **Tiêu chí là tiêu chí phụ thuộc kết quả trên test set** (outcome/performance-dependent exclusion), không phải tiêu chí chất lượng dữ liệu (không có lập luận lâm sàng, lỗi đo, hay giá trị ngoài miền sinh lý). [Interp] Đây là một dạng chọn lọc dựa trên test set → làm lạc quan hoá metric (trái với quy tắc dự án "không dùng test data để chọn bất cứ thứ gì", AGENTS.md) và không thể dùng làm căn cứ phương pháp luận để loại dòng trước khi chia dữ liệu.
4. **Đối chiếu với KQML**: 18 chỉ số `DROP_IDX_18` = **16/18 bản ghi** của Table 8 + **bản sao thứ hai** của 2 bản ghi bị trùng trong ILPD (33/34 và 105/106). **2 bản ghi trong Table 8 KHÔNG bị KQML loại**: R05 (CSV index 69) và R13 (CSV index 41), cả hai nhãn "healthy". Không có chỉ số nào KQML loại mà nằm ngoài Table 8.
5. KQML loại 18 dòng **khỏi toàn bộ dataset trước khi chia** (notebook cell 11 → split ở cell 13), trong khi Donaire loại **khỏi test set** của họ. Cách dùng khác nhau.
6. Paper gốc KQML trích dẫn bài Donaire **sai** (ref. 7): tiêu đề "Hybrid quantum-classical machine learning framework for liver disease detection", vol. 135 (2025), Art. 109327, DOI 10.1016/j.engappai.2025.109327 — **DOI này không tồn tại** (doi.org trả 404; Crossref 404, kiểm tra 2026-12-09).

## 2. Bằng chứng trong toàn văn Donaire et al. (trích nguyên văn)

**§4.2 Data preprocessing, bước 4 "Split and Deduplicate" — trang 6 (PDF page 6):**
> "We randomly selected an equal number of positive and negative cases for the test set. However, after conducting multiple evaluation runs, we observed that certain records were consistently misclassified across all 10 executions (see Appendix). This pattern suggested that these records could introduce ambiguity or inconsistencies in the evaluation process. To ensure a more reliable assessment of model performance, we decided to remove these cases from the test set and any duplicated rows (13 rows). The final datasets consist of 432 training cases (307 positive and 125 negative) and 146 test cases (80 positive and 66 negative)."

**Table 8 caption — trang 12 (PDF page 12):**
> "For reproducibility reasons, we present the deleted records from the original dataset, which were removed from the test set due to consistent misclassification across 10 executions. These cases exhibited ambiguous patterns that could negatively impact model evaluation."

**Appendix "Removed rows from the test dataset" — trang 13:** "See Table 8."

**§4.2 bước 1 (Dummy Encoding) — trang 5:** "'0' for Female and '1' for Male." **bước 3:** Selector re-coded "'0' represents 'healthy' and '1' represents 'sick'".

Bối cảnh: mô hình QML-Liver của họ dùng 2 qubit (Table 6), split 75/25, chọn siêu tham số bằng stratified 5-fold CV trên phần train; kết quả báo cáo trên test set đã loại 18 bản ghi: Acc 84, Pr 81, Rec 94, F1 87, Spec 73, ROC AUC 91 (Table 7, p. 12).

## 3. Kết quả chạy `match_donaire_table8.py` (2026-12-09)

```
record | CSV idx | CSV gender | label khớp | trong KQML drop
R01 | [134] | ['Male'] | True | [134]
R02 | [102] | ['Male'] | True | [102]
R03 | [496] | ['Male'] | True | [496]
R04 | [367] | ['Male'] | True | [367]
R05 | [69] | ['Male'] | True | []
R06 | [33, 34] | ['Female', 'Female'] | True | [33, 34]
R07 | [474] | ['Male'] | True | [474]
R08 | [417] | ['Male'] | True | [417]
R09 | [493] | ['Male'] | True | [493]
R10 | [105, 106] | ['Male', 'Male'] | True | [105, 106]
R11 | [413] | ['Male'] | True | [413]
R12 | [414] | ['Male'] | True | [414]
R13 | [41] | ['Male'] | True | []
R14 | [145] | ['Male'] | True | [145]
R15 | [36] | ['Female'] | True | [36]
R16 | [532] | ['Male'] | True | [532]
R17 | [182] | ['Male'] | True | [182]
R18 | [411] | ['Female'] | True | [411]
Tổng số dòng CSV khớp với 18 bản ghi: 20 [33, 34, 36, 41, 69, 102, 105, 106, 134, 145, 182, 367, 411, 413, 414, 417, 474, 493, 496, 532]
Có trong KQML drop nhưng không thuộc Table 8: []
Thuộc Table 8 nhưng KQML không drop: [41, 69]
Nhãn của 18 dòng KQML drop: {2: 15, 1: 3}
```

Kiểm tra bổ sung (cùng ngày, `.venv/bin/python`, chỉ đọc `data/raw/`):
- Mỗi bản ghi Table 8 khớp **duy nhất** một bản ghi (giá trị) trong CSV 583 dòng; R06 và R10 khớp 2 dòng vì là bản ghi trùng lặp sẵn có trong ILPD (ILPD có 13 dòng trùng).
- Nhãn khớp 18/18 (Selector 1 = sick ↔ CSV 1; 0 = healthy ↔ CSV 2). Table 8: 3 sick (R01–R03) + 15 healthy (R04–R18).
- **Mã hoá Gender trong Table 8 ngược với §4.2**: cả 16 dòng khớp có Gender = 0 trong Table 8 là "Male" trong CSV, cả 4 dòng có Gender = 1 là "Female" → Table 8 dùng 0 = Male, 1 = Female (trùng với mã hoá của notebook KQML: `{'Male': 0, 'Female': 1}`), trái với câu "'0' for Female and '1' for Male" ở p. 5.
- `DROP_IDX_18` (src/kqml/data.py, dòng 15) = `[134, 102, 496, 367, 33, 34, 474, 417, 493, 105, 106, 413, 414, 145, 36, 532, 182, 411]` — đúng thứ tự Table 8, bỏ qua R05 và R13; 16 bản ghi duy nhất; nhãn 3 sick + 15 healthy. CSV index 41 và 69 có nhãn healthy (2).
- Notebook gốc (cell 11) có sẵn đoạn khớp chính xác `(df == rows_18.iloc[i]).all(axis=1)`; chạy lại logic này cho R05/R13 trên CSV sau mã hoá của notebook cho kết quả khớp (69 và 41). Vậy danh sách hard-code bỏ sót 2 bản ghi **không** do lỗi khớp số. Nguyên nhân không xác định được từ mã/paper. [Interp, không kiểm chứng: có thể danh sách được chép tay để giữ đúng con số 18 sau khi gặp 2 cặp trùng.]

## 4. Bảng đối chiếu

| Table 8 | Age | Sex (CSV) | Nhãn | CSV index | KQML drop? |
|---|---|---|---|---|---|
| R01 | 18 | M | sick | 134 | có |
| R02 | 17 | M | sick | 102 | có |
| R03 | 24 | M | sick | 496 | có |
| R04 | 60 | M | healthy | 367 | có |
| R05 | 60 | M | healthy | 69 | **không** |
| R06 | 38 | F | healthy | 33, 34 (trùng) | có (cả 2) |
| R07 | 35 | M | healthy | 474 | có |
| R08 | 11 | M | healthy | 417 | có |
| R09 | 65 | M | healthy | 493 | có |
| R10 | 36 | M | healthy | 105, 106 (trùng) | có (cả 2) |
| R11 | 48 | M | healthy | 413 | có |
| R12 | 65 | M | healthy | 414 | có |
| R13 | 62 | M | healthy | 41 | **không** |
| R14 | 65 | M | healthy | 145 | có |
| R15 | 17 | F | healthy | 36 | có |
| R16 | 62 | M | healthy | 532 | có |
| R17 | 65 | M | healthy | 182 | có |
| R18 | 23 | F | healthy | 411 | có |

## 5. Mâu thuẫn nội tại trong Donaire et al. (quan sát số học, [Fact] từ toàn văn)
- 432 train + 146 test = 578 bản ghi, với 125 + 66 = **191 ca âm**; nhưng ILPD chỉ có **167 ca âm** (416/167, chính bài nêu ở §4.1). Nếu loại 18 bản ghi (15 âm) và 13 dòng trùng thì tổng còn 552, không phải 578. Không giải thích được từ văn bản (SMOTE theo bài chỉ áp dụng ở biến thể "+ SMOTE" và cho ra 832 mẫu train).
- "equal number of positive and negative cases for the test set" nhưng test cuối cùng là 80/66.
- Mã hoá Gender trong Table 8 ngược với mô tả §4.2 (xem trên).

## 6. Hệ quả cho dự án (đề xuất, cần người dùng quyết định)
1. [Interp] D-010 ("loại 18 dòng") dựa trên tiền đề "paper Q1 khuyến nghị". Bằng chứng toàn văn cho thấy: (a) đó là quyết định *nội bộ* của Donaire et al., (b) tiêu chí là "bị mô hình của họ phân loại sai trên test set", (c) chỉ áp dụng cho test set của họ. Loại các dòng này khỏi **toàn bộ** dữ liệu trước khi chia làm mất ca khó (15/18 là ca âm — đúng lớp thiểu số) và thổi phồng specificity/AUROC. Đề xuất: **giữ nhánh keep-all (chỉ dedup) làm phân tích chính**, nhánh drop-18 chỉ là sensitivity analysis để so sánh với bản gốc; ghi rõ trong báo cáo. (Số liệu P2 sơ bộ trong `RESEARCH_STATE.md`: LR AUROC 0.750 dedup-only vs 0.764 drop-18 — chưa chắc cùng protocol; nếu cùng protocol thì chênh lệch phù hợp với việc loại ca khó [Interp].)
2. Nếu vẫn tái lập bản gốc: ghi chính xác "16 bản ghi của Donaire Table 8 (+ 2 bản sao trùng); 2 bản ghi R05/R13 (CSV 69, 41) không bị loại".
3. Ghi vào Claim–Evidence/Findings (do agent chính): trích dẫn sai DOI/volume/tiêu đề ở ref. 7 của paper gốc; mâu thuẫn mã hoá Gender trong Table 8 của Donaire.
4. Q-07 có thể đóng ở mức "đã xác định nguồn và tiêu chí"; phần "có phải Q1" còn `[UNVERIFIED]`.
