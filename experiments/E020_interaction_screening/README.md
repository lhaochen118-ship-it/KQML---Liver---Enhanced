# E020 — Interaction screening per dataset (P4.2, H-S06)

| | |
|---|---|
| Phase | P4.2 |
| Hypothesis | H-S06 (tín hiệu interaction trong dữ liệu liver công khai yếu; chủ yếu additive) |
| Dữ liệu | 15 biến thể dataset từ `datasets/loaders.py` (DS-01 drop18 + keep18, DS-02..DS-05, DS-07..DS-15) |
| Seed | folds: `RepeatedStratifiedKFold(5, 5, random_state=2026)`; model `random_state = 1000·rep + fold`; full-data fits seed 2026 |
| Env | py3.11 `.venv` (pinned): interpret 0.7.8, scikit-learn 1.7.1, numpy 2.2.6, scipy 1.17.1, pandas 3.1.2 |
| CPU | 2 worker process, mỗi mô hình n_jobs=1 (máy 4 nhân dùng chung với E011/E012/E021) |
| Files | `run.py`, `config.json`, `run.log`, `results_folds.jsonl` (mỗi fold một dòng), `results.json` (tổng hợp) |

## Protocol (cố định trong `config.json` trước khi chạy)
1. **Outer CV** 5×5 repeated stratified (seed 2026). **Ngoại lệ khai báo trước:** DS-10 (WDBC) và DS-07 (CKD) chỉ chạy repeat 0
   (5 fold — trùng phân hoạch với repeat 0 của 5×5) vì (i) audit P4.1 cho thấy feature đơn biến AUROC > 0.95 (ứng viên ceiling) và
   (ii) EBM pair-stage trên dữ liệu gần tách được rất chậm (đo trước: 300 s/fit với 14 bags trên WDBC). CI của hai dataset này rộng hơn.
2. **Preprocessing fit trong train fold**: impute median (continuous/ordinal) hoặc mode (binary/nominal); **không** missing-indicator
   (để tránh khai thác missingness mang thông tin nhãn: HCV-ALP, CKD). Không scaling cho EBM/HGB; LR: StandardScaler + one-hot nominal.
3. **Mô hình** (siêu tham số cố định, không tuning ⇒ không có selection nào, kể cả trên train):
   - `EBM_main`: `ExplainableBoostingClassifier(interactions=0, outer_bags=8)`; `EBM_pair`: như trên với `interactions=10`.
     Hai mô hình cùng `random_state` ⇒ main-effect stage giống hệt (kiểm tra mỗi fold: `ebm_main_stage_identical`), nên
     Δ = đóng góp thuần của 10 pair terms (FAST chọn trên train fold). `outer_bags` giảm 14 → 8 (mặc định) vì ngân sách CPU.
   - `LR`: L2, C = 1.
   - `HGB_add` vs `HGB_full`: `HistGradientBoostingClassifier` cùng siêu tham số (lr 0.05, ≤ 500 iter, 8 leaves, min_leaf 10,
     l2 1.0, early stopping trên 20% của train fold); `HGB_add` dùng `interaction_cst="no_interactions"` (mỗi cây một feature ⇒ GBDT cộng tính).
4. **Contrast & thống kê**: ΔAUROC = pair − main (chính: EBM; phụ: HGB_full − HGB_add, HGB_full − LR, EBM_main − LR, EBM_pair − HGB_full);
   Δlog-loss gain = logloss(main) − logloss(pair) (> 0 ⇒ pair tốt hơn). **Corrected resampled t-test** (Nadeau & Bengio 2003, L-023):
   var = (1/J + n_test/n_train)·s², df = J − 1 (J = 25, hoặc 5 cho DS-07/DS-10); CI 95%.
5. **Mô tả (full-data fit; KHÔNG dùng cho suy luận/selection)**: term importance của `EBM_pair` (top-5 pairs, tỉ lệ importance của pairs);
   Friedman H² (Friedman & Popescu 2008, L-015) cho top-5 cặp EBM, tính trên `HGB_full` fit toàn bộ dữ liệu (thang logit, PD trên
   subsample ≤ 300 dòng); tần suất mỗi cặp được EBM chọn qua các fold.
6. **Xếp hạng có bất định**: rank theo mean ΔAUROC_EBM; khoảng rank 90% mô phỏng từ phân phối t (NB-corrected) độc lập giữa dataset (20 000 draws).

## Quy tắc verdict (khai báo trước khi xem kết quả; SESOI = 0.01 AUROC)
| Verdict | Điều kiện |
|---|---|
| ceiling | mean AUROC của EBM_main ≥ 0.97 → Δ không mang thông tin |
| interaction evidence | CI95 dưới > 0 (ΔAUROC hoặc Δlog-loss) cho **cả** EBM_pair−EBM_main **và** HGB_full−HGB_add |
| weak/partial evidence | chỉ một trong hai cặp có CI95 dưới > 0 |
| additive-consistent | không có bằng chứng dương và CI95 trên của ΔAUROC < 0.01 cho **cả** EBM và HGB |
| inconclusive | còn lại |

Giới hạn đã biết: (a) "additive-consistent" ≠ chứng minh không có interaction (chỉ là không phát hiện được hiệu ứng ≥ SESOI với n hiện có);
(b) ΔAUROC kém nhạy với tín hiệu interaction nhỏ — vì vậy báo cáo thêm Δlog-loss; (c) HGB_full − HGB_add còn chứa khác biệt về độ
linh hoạt (cây nhiều feature) ngoài interaction thuần; (d) H² không có kiểm định (Friedman & Popescu đề xuất null-distribution riêng — chưa làm);
(e) không có permutation test (mục trong plan P4.2) — thay bằng corrected t-test trên CV.

## Kết quả
(điền sau khi chạy — xem mục dưới)
