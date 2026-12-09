# ILPD Literature — Q-07: nguồn gốc 18 dòng bị loại (P3.6)

| | |
|---|---|
| Ngày truy cập / phân tích | 2026-12-09 |
| Người thực hiện | agent P3 (literature) |
| Mức đọc | **Toàn văn** Donaire et al. (14 trang, bản publisher CC BY-NC) + **code & data công bố** của tác giả (GitHub) |
| Trạng thái | Trích dẫn **đã xác minh**; tiêu chí loại dòng **đã xác minh từ toàn văn**; phát hiện về code **đã kiểm chứng bằng tái lập** (xem §4) |
| Không sửa | `original/`, `data/raw/` (chỉ đọc). Các script tái lập ở §4 chạy trong scratch, không lưu vào repo |

---

## 0. Trả lời ngắn cho Q-07

1. **Nguồn của danh sách 18 dòng** là **Table 8 (Appendix)** của Donaire et al. (2026), *Engineering Applications of Artificial Intelligence* 164:113240, DOI `10.1016/j.engappai.2025.113240` — **đã xác minh** (Crossref, doi.org, OpenAlex, PDF toàn văn).
2. **Tiêu chí**: các bản ghi **trong test set** bị mô hình của chính tác giả **phân loại sai nhất quán qua 10 lần chạy** ("consistently misclassified across all 10 executions"). Đây là tiêu chí **dựa trên lỗi dự đoán trên test set** — *không* phải thuật toán phát hiện label noise / outlier, *không* có thẩm định lâm sàng.
3. **Không phải khuyến nghị**: paper chỉ nói *"we decided to remove these cases from the test set"* và công bố Table 8 *"for reproducibility reasons"*. Không có câu nào khuyến nghị người khác loại các dòng này khỏi ILPD. **Không báo cáo** hiệu năng trước/sau khi loại.
4. **Thời điểm**: loại **sau khi chia** train/test và **chỉ khỏi test set** (không phải khỏi toàn bộ dataset trước khi chia như KQML-Liver làm).
5. **Phát hiện phụ (đã kiểm chứng bằng tái lập code công bố)**: code của Donaire et al. có lỗi index khiến **100/146 dòng test có bản sao y hệt trong training set** → các metric test của họ (Acc 84%, AUC 91%) không phải ước lượng held-out hợp lệ. Ngoài ra trích dẫn Donaire trong paper KQML-Liver **sai** (DOI không tồn tại).
6. Danh sách drop của KQML (18 dòng CSV) **khác** danh sách Donaire thực sự loại (19 dòng CSV): KQML thiếu CSV 41, 69 và thêm CSV 33 (bản trùng của 34). Xem §7.

Nhận định Q1: tạp chí EAAI là Q1 — **[UNVERIFIED]** (SCImago trả 403, không kiểm tra được JCR/SJR).

---

## 1. Bản ghi thư mục (đã xác minh)

| Trường | Giá trị đã xác minh | Nguồn kiểm |
|---|---|---|
| Tiêu đề | **A hybrid quantum-classical approach for liver disease detection using quantum machine learning** | PDF p.1; Crossref; OpenAlex W4416535187 |
| Tác giả | Laura María Donaire (corresponding), Gloria Ortega, Francisco Orts, Ester Martín Garzón, Ernestas Filatovas | PDF p.1; Crossref (OpenAlex ghi "Francisco José Orts"; SSRN ghi "Gracia Ester Martín Garzón") |
| Đơn vị | Univ. of Almería (UAL-Health Research Center, CEINSA), Spain; Vilnius University, Lithuania | PDF p.1 |
| Tạp chí | Engineering Applications of Artificial Intelligence | PDF header; Crossref |
| Volume / Article | **164**, Article **113240** | PDF header "164 (2026) 113240"; Crossref `vol=164 art=113240` |
| Năm | **2026** (issue; Crossref issued 2026-01). Available online 22 Nov 2025 | PDF p.1: "Received 12 May 2025; Received in revised form 22 September 2025; Accepted 16 November 2025; Available online 22 November 2025" |
| DOI | **10.1016/j.engappai.2025.113240** (PII S0952197625032713) | doi.org handle API (responseCode 1 → linkinghub PII S0952197625032713) |
| License | Open access, CC BY-NC 4.0 | PDF p.1 |
| Code/data | https://github.com/LauraMDonaire/QML-Liver (commit `e50928c25f6e87b4b51a971418dc88358abdd1cb`, 2025-09-19) | PDF p.1 "Dataset link", p.10, p.13 |
| Preprint | SSRN, DOI 10.2139/ssrn.5274508 (cùng tiêu đề, 2025) | Crossref metadata only (chưa mở) |

Trích dẫn đề xuất (APA-like):
> Donaire, L. M., Ortega, G., Orts, F., Martín Garzón, E., & Filatovas, E. (2026). A hybrid quantum-classical approach for liver disease detection using quantum machine learning. *Engineering Applications of Artificial Intelligence, 164*, 113240. https://doi.org/10.1016/j.engappai.2025.113240

### 1.1 Trích dẫn Donaire trong paper KQML-Liver là SAI
- Paper KQML-Liver (bản PDF trong `original/KQML-Liver/…pdf`, ref [7]; và bản arXiv:2611.15241v1, ref [7] — đã grep toàn văn) ghi:
  *"Donaire, L.M., Ortega, G., Orts, F., Garzón, E.M., Filatovas, E.: Hybrid quantum-classical machine learning framework for liver disease detection (2025), Engineering Applications of Artificial Intelligence, 135 (2025), Article 109327. DOI: https://doi.org/10.1016/j.engappai.2025.109327"*
- Kiểm tra: `10.1016/j.engappai.2025.109327` → doi.org handle API `responseCode 100` (handle không tồn tại); Crossref `404 Resource not found`. Tiêu đề, volume (135), article number (109327) đều không khớp bản ghi thật.
- Table 1 của KQML ghi Donaire QML-Liver: Acc 0.7500 / Prec 0.7500 / Rec 0.9400 / F1 0.8343 ("under a unified evaluation protocol", tức số do KQML tự tái lập), **khác** số Donaire tự báo cáo (Table 7, p.12): Acc 84, Pr 81, Rec 94, F1 87, Spec 73, ROC AUC 91.

---

## 2. Table 8 là gì — trích nguyên văn (PDF publisher, số trang in trên bài)

**(Q1) §4.2 "Data preprocessing", bước 4 "Split and Deduplicate", p.6:**
> "4. Split and Deduplicate. We randomly selected an equal number of positive and negative cases for the test set. However, after conducting multiple evaluation runs, we observed that certain records were consistently misclassified across all 10 executions (see Appendix). This pattern suggested that these records could introduce ambiguity or inconsistencies in the evaluation process. To ensure a more reliable assessment of model performance, we decided to remove these cases from the test set and any duplicated rows (13 rows). The final datasets consist of 432 training cases (307 positive and 125 negative) and 146 test cases (80 positive and 66 negative)."

**(Q2) Caption Table 8, p.12:**
> "For reproducibility reasons, we present the deleted records from the original dataset, which were removed from the test set due to consistent misclassification across 10 executions. These cases exhibited ambiguous patterns that could negatively impact model evaluation."

**(Q3) Appendix, p.13:**
> "Appendix. Removed rows from the test dataset — See Table 8."

**(Q4) §6 Conclusion, p.12** (không nhắc tới việc loại dòng):
> "To ensure data quality, we implemented robust preprocessing techniques, including dummy encoding, data splitting and data standardization."

**(Q5) §5, p.10** (khi mô tả công trình khác, tác giả gọi việc loại "hard-to-classify instances" là một kỹ thuật cân bằng):
> "the XGB_QFE Tomek model, which employs QFE and the Tomek-Link technique to remove hard-to-classify instances and improve dataset balance"

Table 8 có 18 bản ghi (cột Age, Gender, TB, DB, Alkphos, Sgpt, Sgot, TP, ALB, A/G, Selector): 3 bản ghi Selector = 1 (sick), 15 bản ghi Selector = 0 (healthy).

---

## 3. Phân tích tiêu chí (đánh giá của agent, dựa trên Q1–Q5 và code)

| Câu hỏi | Trả lời | Bằng chứng |
|---|---|---|
| Phương pháp xác định | Bản ghi test bị mô hình QML-Liver của tác giả phân loại sai ở **cả 10 lần chạy** | Q1, Q2 |
| Thuộc loại nào | **Error-based exclusion trên test set**. Không phải outlier detection, không phải label-noise detection có kiểm định (ví dụ out-of-fold confident learning), không có review lâm sàng/nhãn | Q1, Q2; toàn văn không có thêm mô tả |
| "10 executions" là gì | **Không được định nghĩa** (seed? cùng split? cùng mô hình?). Notebook công bố **hard-code** `drop_idx`, không chứa quy trình 10 lần chạy → **không kiểm chứng được** | notebook cell 2 |
| Có khuyến nghị loại? | **Không.** Chỉ "we decided to remove … from the test set"; Table 8 công bố "for reproducibility reasons" | Q1, Q2 |
| Loại trước hay sau khi chia? | **Sau** khi chia; **chỉ khỏi test set** | Q1, Q2, Q3 (tiêu đề Appendix) |
| Báo cáo thay đổi hiệu năng? | **Không.** Mọi metric báo cáo (Table 7) là sau khi loại; không có ablation có/không loại | toàn văn (grep "remov", "delet", "duplic", "misclassif") |
| Hệ quả phương pháp luận | Loại các ca test mà mô hình đoán sai rồi báo cáo metric trên phần còn lại là **chọn lọc dựa trên test set** → thiên lệch lạc quan (xem L-020 Kapoor & Narayanan 2023, đã xác minh ở P3_VERIFICATION) | suy luận |

---

## 4. Kiểm tra code công bố của Donaire et al. (phát hiện mới — đã kiểm chứng bằng tái lập)

Nguồn: `git clone --depth 1 https://github.com/LauraMDonaire/QML-Liver` (commit `e50928c…`, 2025-09-19), notebook `model-notebook/model_with_2_qubits.ipynb`, file `data/Indian Liver Patient Dataset (ILPD).csv`, `data/preprocessed_dataset.npz` (chỉ chứa `X_test`, `y_test`). CSV của họ **giống hệt** `data/raw/IndianLiverPatientDataset(ILPD).csv` của dự án (`DataFrame.equals` = True).

Code nguyên văn (notebook cell 1–2, 11):
```python
df_cleaned['Gender'] = df_cleaned['Gender'].map({'Male': 0, 'Female': 1})
df_cleaned['A/G'] = df_cleaned['A/G'].fillna(df_cleaned['A/G'].mean())      # trên toàn bộ dữ liệu, trước khi chia
n_test = min(len(pos), len(neg)) // 2                                        # = 83
test_pos = pos.sample(n=n_test, random_state=42); test_neg = neg.sample(n=n_test, random_state=42)
test = pd.concat([test_pos, test_neg]).reset_index(drop=True)
drop_idx = [3, 31, 35, 89, 104, 106, 114, 115, 116, 124, 130, 132, 135, 139, 143, 150, 151, 157, 161]
test = test.drop(drop_idx, errors='ignore').reset_index(drop=True)
train = df_cleaned.drop(test.index).reset_index(drop=True)                   # test.index = 0..146 sau reset_index
test = test.drop_duplicates().reset_index(drop=True); train = train.drop_duplicates().reset_index(drop=True)
...
y_pred = (y_pred_prob > 0.45).astype("int")                                  # ngưỡng 0.45 trên test
```

Kết quả tái lập (pandas 3.1.2, numpy 2.2.6, `.venv` của dự án; scratch script, đọc `data/raw` read-only):

| Kiểm tra | Kết quả |
|---|---|
| Kích thước sau xử lý | train 432 (307 pos / 125 neg), test 146 (80 pos / 66 neg) — **khớp chính xác** paper (Q1) và output in trong notebook |
| 19 dòng in ra bởi `print(test.loc[drop_idx])` | **19/19** khớp giá trị với tái lập |
| `X_test` (chuẩn hoá bằng scaler fit trên train tái lập) so với `preprocessed_dataset.npz` | max \|Δ\| = **0.0**, `y_test` bằng nhau |
| `drop_idx` có 19 vị trí nhưng Table 8 có 18 bản ghi | vị trí 124 và 139 là 2 dòng CSV trùng nhau (105, 106 — cùng giá trị) → Table 8 gộp thành 1 bản ghi |
| CSV rows (0-based) Donaire thực sự loại | **[34, 36, 41, 69, 102, 105, 106, 134, 145, 182, 367, 411, 413, 414, 417, 474, 493, 496, 532]** (19 dòng; 16 healthy / 3 sick; 16 Male / 3 Female) |
| **Lỗi index**: `train = df_cleaned.drop(test.index)` | `test.index` là RangeIndex 0..146 sau `reset_index`, nên code loại **CSV rows 0..146** khỏi train thay vì loại các dòng test |
| Hệ quả: dòng test có bản sao y hệt (features + label) trong train cuối | **100 / 146** |
| Dòng "đã loại khỏi test" vẫn nằm trong train | 10/19 (CSV 182, 367, 411, 413, 414, 417, 474, 493, 496, 532) |
| "duplicated rows (13 rows)" | ILPD đầy đủ có đúng **13** dòng trùng (keep-first; 26 dòng liên quan), nhưng code chỉ dedup **trong** từng split: train −4, test −1 = **5** dòng |
| Metric notebook (khớp Table 7) | Acc 0.8425, Prec 0.8065, Rec 0.9375, Spec 0.7273, F1 0.8671, ROC AUC 0.9148 (ngưỡng 0.45) |

Kết luận §4: theo code công bố, metric test của Donaire et al. được tính trên test set mà ~68% dòng đã có trong training → **không phải ước lượng held-out hợp lệ**. (Giới hạn: paper có thể đã dùng code khác bản công bố; nhưng số lượng và metric in trong notebook khớp chính xác với paper.)

Đoạn tái lập tối thiểu (để chạy lại sau này):
```python
import pandas as pd
d = pd.read_csv("data/raw/IndianLiverPatientDataset(ILPD).csv"); df = d.copy()
df["Sickness"] = df["Sickness"].replace(2, 0)
pos, neg = df[df.Sickness == 1], df[df.Sickness == 0]; n = min(len(pos), len(neg)) // 2
orig = list(pos.sample(n=n, random_state=42).index) + list(neg.sample(n=n, random_state=42).index)
drop_pos = [3, 31, 35, 89, 104, 106, 114, 115, 116, 124, 130, 132, 135, 139, 143, 150, 151, 157, 161]
print(sorted(orig[p] for p in drop_pos))          # CSV rows Donaire loại
test_rows = [orig[p] for p in range(len(orig)) if p not in drop_pos]
train_rows = [i for i in df.index if i >= len(test_rows)]   # hệ quả của df.drop(test.index) sau reset_index
print(len(set(test_rows) & set(train_rows)))      # 100 (trước dedup; sau dedup: 100/146)
```

---

## 5. Mâu thuẫn mã hoá Gender (đã kiểm tra)

- **Text §4.2 bước 1 (p.5)**: *"these categories were encoded as binary values: '0' for Female and '1' for Male."*
- **Code** (notebook cell 1): `map({'Male': 0, 'Female': 1})` → **Male = 0, Female = 1** (ngược với text).
- **Table 8 theo mã hoá của code**: 3 bản ghi Gender = 1 (R06, R15, R18) khớp các dòng CSV **Female** (33/34, 36, 411); mọi bản ghi Gender = 0 khớp dòng CSV **Male** (output `match_donaire_table8.py`).
- Kết luận: Table 8 nhất quán với code; **câu mô tả trong §4.2 bị đảo**. Không ảnh hưởng việc khớp dòng (script khớp không dùng Gender).

---

## 6. Các bước làm sạch khác trong Donaire et al.

| Bước (p.5–6) | Nội dung | Ghi chú của agent |
|---|---|---|
| 1. Dummy encoding | Gender → 0/1 | mâu thuẫn mã hoá (§5) |
| 2. Imputation | "Only 4 out of 583 values in the A/G Ratio column were missing, which were imputed using the mean (0.947)" | code fit mean trên **toàn bộ** dữ liệu trước khi chia (leakage nhỏ) |
| 3. Re-code target | Selector 2→0 (healthy), 1→1 (sick) | |
| 4. Split & deduplicate | test cân bằng 83/83; loại 18 bản ghi (19 dòng) khỏi test; "any duplicated rows (13 rows)" | dedup thực tế 5 dòng, trong từng split; xem §4 |
| 5. Standardization | StandardScaler fit trên training (và trên training folds khi CV) | đúng nguyên tắc |
| 6. SMOTE | chỉ trên training, chỉ ở biến thể "QML-Liver + SMOTE" | |
| Class weight | `compute_class_weight('balanced')` + smoothing α = 0.7 | §4.3 p.9 |

Không thấy bước phát hiện outlier, phát hiện label noise, hay loại ca theo tiêu chí lâm sàng nào khác.

---

## 7. Đối chiếu với drop list KQML-Liver (`drop_idx` notebook cell 11)

Output `python literature/scripts/match_donaire_table8.py` (chạy 2026-12-09) + vị trí test của Donaire (§4):

| Record Table 8 | Tóm tắt (Age, Sex CSV, TB, Selector) | CSV idx khớp | Vị trí trong test Donaire | Donaire loại | KQML loại |
|---|---|---|---|---|---|
| R01 | 18, M, 1.8, sick | 134 | 3 | 134 | ✔ |
| R02 | 17, M, 0.9, sick | 102 | 31 | 102 | ✔ |
| R03 | 24, M, 1.0, sick | 496 | 35 | 496 | ✔ |
| R04 | 60, M, 2.2, healthy | 367 | 89 | 367 | ✔ |
| R05 | 60, M, 0.8, healthy | 69 | 104 | 69 | ✘ |
| R06 | 38, F, 2.6, healthy | 33, 34 (trùng nhau) | 106 → 34 | 34 | ✔ 33 và 34 |
| R07 | 35, M, 2.0, healthy | 474 | 114 | 474 | ✔ |
| R08 | 11, M, 0.7, healthy | 417 | 115 | 417 | ✔ |
| R09 | 65, M, 0.7, healthy | 493 | 116 | 493 | ✔ |
| R10 | 36, M, 5.3, healthy | 105, 106 (trùng nhau) | 124 → 105, 139 → 106 | 105, 106 | ✔ cả hai |
| R11 | 48, M, 0.7, healthy | 413 | 130 | 413 | ✔ |
| R12 | 65, M, 1.4, healthy | 414 | 132 | 414 | ✔ |
| R13 | 62, M, 0.6, healthy | 41 | 135 | 41 | ✘ |
| R14 | 65, M, 0.8, healthy | 145 | 143 | 145 | ✔ |
| R15 | 17, F, 0.7, healthy | 36 | 150 | 36 | ✔ |
| R16 | 62, M, 0.7, healthy | 532 | 151 | 532 | ✔ |
| R17 | 65, M, 1.9, healthy | 182 | 157 | 182 | ✔ |
| R18 | 23, F, 2.3, healthy | 411 | 161 | 411 | ✔ |

Tóm tắt tập hợp:
- 18 bản ghi Table 8 ↔ **20** dòng CSV: [33, 34, 36, 41, 69, 102, 105, 106, 134, 145, 182, 367, 411, 413, 414, 417, 474, 493, 496, 532].
- KQML drop (18 dòng; 15 healthy / 3 sick) ⊂ 20 dòng trên; **thiếu CSV 41 (R13) và 69 (R05)**.
- So với các dòng Donaire **thực sự** loại (19): KQML thiếu {41, 69}, thừa {33} (bản trùng của 34, không nằm trong test sample của Donaire).
- Tức KQML loại **mọi bản sao của 16/18 bản ghi** Table 8, và loại **trước khi chia / trước CV** trên toàn dataset — khác bản chất so với Donaire (chỉ khỏi một test split cụ thể).

---

## 8. Hệ quả cho dự án (đề xuất, chưa phải quyết định — cần người dùng xác nhận, liên quan D-010)

1. Có thể trích Donaire et al. (2026) làm **nguồn của danh sách** dòng bị loại, nhưng **không** thể trích như một khuyến nghị làm sạch dữ liệu: tiêu chí là "sai nhất quán trên test set" của một mô hình cụ thể, không có kiểm định nhãn.
2. Nếu giữ D-010 (drop18) cho mục tiêu **tái lập KQML**, nên báo cáo rõ: (a) nguồn Table 8; (b) KQML-18 ≠ Donaire-19; (c) loại trước split là quyết định của KQML, không phải của Donaire; (d) kết quả song song keep18 (E013) làm phân tích chính hoặc sensitivity.
3. Trong báo cáo/paper: sửa trích dẫn Donaire (DOI đúng `10.1016/j.engappai.2025.113240`) và lưu ý số liệu Donaire bị ảnh hưởng bởi train/test overlap (§4) nếu dùng làm baseline so sánh.
4. Cập nhật `RESEARCH_STATE.md` (Q-07), `DECISION_LOG.md`, `findings/` theo quy trình — **chưa làm** (nhiệm vụ này chỉ tạo file mới).

---

## 9. Câu hỏi mở

- Q-07a: Vì sao KQML bỏ R05 (CSV 69) và R13 (CSV 41) nhưng thêm CSV 33? (Không có giải thích trong notebook/paper KQML; cần hỏi tác giả KQML hoặc xem lịch sử git notebook.)
- Q-07b: "10 executions" của Donaire là gì (seed, split, mô hình)? Không có trong paper hay repo → có thể hỏi tác giả (corresponding: L. M. Donaire).
- Q-07c: Có nên báo cáo lỗi train/test overlap (§4) cho tác giả Donaire (erratum)? Quyết định của người dùng.
- Q-07d: EAAI có phải Q1 tại năm công bố? **[UNVERIFIED]** — cần kiểm JCR/SJR bằng trình duyệt.
- Một bản ghi khác trong kho Vilnius University: "Quantum machine learning for liver disease prediction" (Donaire et al., 2024; OpenAlex) — **chỉ thấy metadata qua OpenAlex, chưa mở**; chưa rõ có liên quan tới Table 8.

---

## 10. Nhật ký truy cập (2026-12-09)

| Nguồn | URL | Đã đọc |
|---|---|---|
| PDF toàn văn (bản publisher, 14 tr., sha256 `90b29ce3e4eb53c53df6976e3d2d7c84eb6f61d2daa35a7f7b5389f3919f5905`) | https://epublications.vu.lt/object/elaba:268901875/268901875.pdf | full text (pdftotext -layout) |
| Crossref | https://api.crossref.org/works/10.1016/j.engappai.2025.113240 | metadata |
| doi.org handle (đúng) | https://doi.org/api/handles/10.1016/j.engappai.2025.113240 | metadata (→ PII S0952197625032713) |
| doi.org handle (DOI KQML trích) | https://doi.org/api/handles/10.1016/j.engappai.2025.109327 | responseCode 100 = không tồn tại |
| Crossref (DOI KQML trích) | https://api.crossref.org/works/10.1016/j.engappai.2025.109327 | 404 |
| OpenAlex | https://api.openalex.org/works/doi:10.1016/j.engappai.2025.113240 | metadata |
| SSRN preprint (Crossref) | https://api.crossref.org/works/10.2139/ssrn.5274508 | metadata |
| GitHub repo tác giả | https://github.com/LauraMDonaire/QML-Liver (commit e50928c) | README, notebook (code + output), CSV, npz |
| KQML-Liver arXiv | https://arxiv.org/abs/2611.15241 (v1, 2026-11-11) | full text grep (ref [7], Table 1) |
| SCImago (quartile) | https://www.scimagojr.com/ | **403 — không truy cập được** |
