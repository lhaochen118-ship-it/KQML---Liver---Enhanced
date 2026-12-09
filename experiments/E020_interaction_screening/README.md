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

## Thay đổi protocol trong khi chạy (ghi nhận trung thực)
- Lần chạy đầu (12:11) dùng 5×5; sau 50 fold (DS-11, DS-05 xong) đo được tốc độ thực tế trên máy dùng chung (DS-12 ≈ 24 s/fold)
  → dự phóng > 100 phút. Đã dừng và **giảm còn 5×3 (15 fold/dataset)** — quyết định chỉ dựa trên thời gian, trước khi xem bất kỳ
  kết quả nào. 3 repeats đầu trùng phân hoạch với 3 repeats đầu của 5×5 (kiểm tra). Với hiệu chỉnh Nadeau–Bengio, var ∝ (1/J + 0.25)
  nên CI chỉ rộng hơn ≈ 4.5% so với J = 25. `run.log` giữ cả dòng của lần chạy đầu.
- DS-11 và DS-05 có đủ 25 fold: bảng chính dùng 15 fold (rep 0–2) cho đồng nhất; bản 25 fold ở `results.json → sensitivity_all_folds`
  (DS-11 ΔEBM +0.0045 [−0.021, +0.030]; DS-05 ΔEBM +0.0009 [−0.012, +0.014], ΔHGB +0.068 [+0.013, +0.124]) — kết luận không đổi.
- Tổng thời gian: fold phase 31 phút (12:15→12:47) + full-data descriptive 6 phút; 2 worker. Một tiến trình khác trên máy bị
  OOM-kill lúc ~12:40 (không phải worker E020; E020 chạy tiếp và hoàn tất 169/169 job).
- Kiểm tra cài đặt: `ebm_main_stage_identical` = True ở **mọi** fold của mọi dataset (main-effect stage của EBM_pair trùng EBM_main).

## Kết quả (15 fold/dataset; DS-07, DS-10: 5 fold) — `results.json`, `results_posthoc.json`
Sắp xếp theo mean ΔAUROC (EBM pair − main). Δlog-loss gain > 0 ⇒ pair tốt hơn. "pair share" = tỉ lệ importance của pair terms
trong EBM_pair fit toàn bộ dữ liệu (mô tả; dễ bị thổi phồng khi n nhỏ — vd. DS-03, DS-14). "max H²" = H² lớn nhất trong top-5 cặp EBM
tính trên HGB_full (mô tả). Cột post-hoc **không khai báo trước** (xem `posthoc.py`).

| # | Dataset | J | AUROC EBM_main / EBM_pair / LR / HGB_add / HGB_full | ΔAUROC EBM pair−main [CI95] | Δlog-loss gain EBM | ΔAUROC HGB full−add [CI95] | post-hoc ΔAUROC EBM_pair−LR | rank (90%) | pair share (full fit) | max H² top-5 | verdict (quy tắc khai báo trước) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | DS-15 | 15 | 0.769 / 0.801 / 0.804 / 0.694 / 0.748 | +0.0325 [+0.0146, +0.0503] | +0.0287 [+0.0011, +0.0564] | +0.0541 [+0.0303, +0.0779] | -0.0025 [-0.0375, +0.0325] | 1 (1–2) | 0.12 | 0.020 | interaction evidence (cả EBM và HGB) |
| 2 | DS-14 | 15 | 0.715 / 0.724 / 0.697 / 0.636 / 0.631 | +0.0092 [-0.0113, +0.0297] | -0.0038 [-0.0331, +0.0254] | -0.0055 [-0.0794, +0.0684] | +0.0272 [-0.0221, +0.0765] | 3 (2–12) | 0.45 | 0.140 | inconclusive (CI rộng) |
| 3 | DS-11 | 15 | 0.682 / 0.687 / 0.690 / 0.654 / 0.683 | +0.0051 [-0.0251, +0.0352] | -0.0048 [-0.0273, +0.0177] | +0.0286 [-0.0344, +0.0917] | -0.0028 [-0.0400, +0.0344] | 4 (2–14) | 0.20 | 0.232 | inconclusive (CI rộng) |
| 4 | DS-12 | 15 | 0.917 / 0.922 / 0.933 / 0.867 / 0.906 | +0.0050 [-0.0076, +0.0176] | +0.0034 [-0.0359, +0.0427] | +0.0385 [-0.0058, +0.0827] | -0.0110 [-0.0372, +0.0152] | 4 (2–12) | 0.22 | 0.087 | inconclusive (CI rộng) |
| 5 | DS-10 | 5 | 0.995 / 0.996 / 0.995 / 0.987 / 0.991 | +0.0007 [-0.0018, +0.0033] | -0.0014 [-0.0190, +0.0163] | +0.0041 [-0.0023, +0.0106] | +0.0008 [-0.0043, +0.0059] | 7 (4–10) | 0.05 | 0.021 | ceiling (EBM_main AUROC ≥ 0.97; Δ không thông tin) |
| 6 | DS-04 | 15 | 0.912 / 0.912 / 0.909 / 0.898 / 0.904 | +0.0001 [-0.0183, +0.0185] | -0.0164 [-0.0757, +0.0430] | +0.0059 [-0.0339, +0.0458] | +0.0033 [-0.0288, +0.0355] | 7 (2–14) | 0.29 | 0.052 | inconclusive (CI rộng) |
| 7 | DS-07 | 5 | 1.000 / 1.000 / 1.000 / 0.999 / 0.999 | -0.0003 [-0.0014, +0.0008] | -0.0090 [-0.0935, +0.0754] | -0.0004 [-0.0023, +0.0015] | -0.0004 [-0.0021, +0.0013] | 8 (5–10) | 0.16 | 0.004 | ceiling (EBM_main AUROC ≥ 0.97; Δ không thông tin) |
| 8 | DS-09 | 15 | 0.842 / 0.841 / 0.836 / 0.814 / 0.825 | -0.0009 [-0.0085, +0.0066] | -0.0034 [-0.0195, +0.0128] | +0.0114 [-0.0086, +0.0313] | +0.0050 [-0.0128, +0.0228] | 8 (4–13) | 0.18 | 0.060 | inconclusive (CI rộng) |
| 9 | DS-02 | 15 | 0.990 / 0.989 / 0.972 / 0.989 / 0.990 | -0.0011 [-0.0056, +0.0034] | -0.0065 [-0.0252, +0.0121] | +0.0017 [-0.0099, +0.0132] | +0.0168 [-0.0028, +0.0363] | 9 (5–12) | 0.10 | 0.026 | ceiling (EBM_main AUROC ≥ 0.97; Δ không thông tin) |
| 10 | DS-05 | 15 | 0.637 / 0.635 / 0.662 / 0.548 / 0.626 | -0.0018 [-0.0141, +0.0106] | -0.0000 [-0.0130, +0.0130] | +0.0783 [+0.0220, +0.1346] | -0.0266 [-0.0876, +0.0343] | 9 (3–14) | 0.15 | 0.097 | weak/partial evidence (HGB only) |
| 11 | DS-01 | 15 | 0.772 / 0.770 / 0.774 / 0.737 / 0.746 | -0.0022 [-0.0110, +0.0066] | +0.0019 [-0.0089, +0.0128] | +0.0083 [-0.0214, +0.0380] | -0.0046 [-0.0331, +0.0240] | 10 (4–13) | 0.27 | 0.072 | inconclusive (CI rộng) |
| 12 | DS-01-keep18 | 15 | 0.745 / 0.739 / 0.756 / 0.708 / 0.716 | -0.0056 [-0.0162, +0.0050] | -0.0030 [-0.0166, +0.0106] | +0.0080 [-0.0166, +0.0326] | -0.0167 [-0.0444, +0.0109] | 12 (5–14) | 0.27 | 0.048 | inconclusive (CI rộng) |
| 13 | DS-03 | 15 | 0.871 / 0.864 / 0.858 / 0.826 / 0.830 | -0.0064 [-0.0364, +0.0236] | -0.0503 [-0.1663, +0.0656] | +0.0037 [-0.0387, +0.0461] | +0.0063 [-0.0433, +0.0560] | 12 (2–15) | 0.44 | 0.117 | inconclusive (CI rộng) |
| 14 | DS-08 | 15 | 0.911 / 0.902 / 0.905 / 0.892 / 0.884 | -0.0090 [-0.0177, -0.0002] | -0.0137 [-0.0346, +0.0072] | -0.0078 [-0.0401, +0.0246] | -0.0031 [-0.0142, +0.0080] | 13 (9–15) | 0.19 | 0.135 | inconclusive (CI rộng) |
| 15 | DS-13 | 15 | 0.665 / 0.642 / 0.689 / 0.585 / 0.601 | -0.0229 [-0.0782, +0.0325] | -0.0127 [-0.0431, +0.0176] | +0.0155 [-0.0870, +0.1179] | -0.0468 [-0.1212, +0.0275] | 15 (2–15) | 0.37 | 0.044 | inconclusive (CI rộng) |

### Diễn giải (mức độ: sơ bộ — screening, không phải kiểm định xác nhận)
1. **Chỉ DS-15 (Diabetic Retinopathy) đạt verdict "interaction evidence"** theo quy tắc khai báo trước (ΔEBM +0.033 [+0.015, +0.050],
   ΔHGB +0.054 [+0.030, +0.078]; rank 1, khoảng 90% 1–2). **Nhưng** post-hoc: LR — mô hình cộng tính tuyến tính — đạt AUROC 0.804 ≥
   EBM_pair 0.801 (Δ −0.003 [−0.038, +0.033]); top pairs là các cặp `ma_a05 & ma_a0k` giữa các feature đếm MA cộng tuyến gần hoàn hảo
   (ρ 0.96–0.998) và H² ≤ 0.02. Giải thích khả dĩ hơn: **tương phản tuyến tính giữa các feature cộng tuyến** (cộng tính, LR biểu diễn
   được) mà EBM main-effects (boosting vòng tròn, learning rate nhỏ) không học được, và pair terms "vá" lại — tức là **artifact của
   contrast EBM_pair − EBM_main**, chưa phải bằng chứng interaction thật. Cần kiểm chứng (vd. EBM trên feature đã khử tương quan, hoặc
   GA2M so với additive spline/LR). → trạng thái: *ứng viên, chưa xác nhận*.
2. **Không dataset nào có mô hình chứa interaction (EBM_pair, HGB_full) vượt LR có ý nghĩa** (post-hoc EBM_pair − LR: mọi CI95 chứa 0;
   HGB_full − LR âm ở nhiều dataset). Contrast HGB_full − HGB_add bị phóng đại vì HGB_add underfit (HGB_add < LR ở 14/15 dataset;
   vd. DS-05 0.548 vs 0.662) → verdict "weak/partial (HGB only)" của DS-05 nên đọc là underfit của GBDT cộng tính, không phải interaction.
3. **Liver (H-S06)**: ILPD drop18 ΔEBM −0.002 [−0.011, +0.007], keep18 −0.006 [−0.016, +0.005] — CI95 trên < SESOI 0.01 ở góc nhìn EBM
   (loại trừ lợi ích ≥ 0.01 AUROC từ pair terms), Δlog-loss ≈ 0; Cirrhosis +0.000 [−0.018, +0.019]; Hepatitis −0.006 [−0.036, +0.024];
   BUPA −0.002 [−0.014, +0.011]; HCV ở ceiling (EBM_main 0.990). Không dataset liver nào cho thấy lợi ích từ interaction; hai dataset nhỏ
   (DS-03, DS-04) thiếu power. Theo quy tắc nghiêm ngặt (cần cả EBM và HGB CI trên < 0.01), không dataset liver nào đạt
   "additive-consistent" vì CI của HGB rộng. ⇒ H-S06 **được hỗ trợ (sơ bộ)**: không có bằng chứng interaction trên dữ liệu liver công khai;
   ILPD tương thích với additive trong biên 0.01 AUROC (góc nhìn EBM).
4. **Ceiling**: DS-02 HCV, DS-07 CKD, DS-10 WDBC (EBM_main ≥ 0.97) — không phân biệt được phương pháp; không phù hợp cho câu hỏi interaction.
5. **Xếp hạng có bất định**: ngoài DS-15, khoảng rank 90% của các dataset chồng lấn rộng (vd. DS-14 2–12, DS-04 2–14) → không thể
   phân tầng "interaction richness" đáng tin giữa các dataset còn lại với n hiện có. Pair share full-fit cao ở DS-03/DS-14 (0.44–0.45)
   đi kèm ΔCV ≈ 0 → overfit của pair terms trên n nhỏ, không phải tín hiệu.
6. Hệ quả cho kế hoạch: T-INT (I4 real-data check) **không có dataset thật giàu interaction đã xác nhận** trong bộ hiện tại → dựa vào
   synthetic suite (P4.5) cho câu hỏi interaction; liver là case study (đúng implication của H-S06 / trigger T2). Nếu cần dataset thật
   giàu interaction: tìm dataset n lớn hơn (≥ 2 000) hoặc DS-06 NHANES — chưa làm.

### Giới hạn
outer_bags 8 (không phải 14); siêu tham số cố định (không tuning) — EBM/HGB có thể chưa tối ưu; 15 fold; không permutation test;
H² không có null distribution; imputation không indicator có thể giảm AUROC trên DS-02/DS-07 (cố ý); DS-07/DS-10 chỉ 5 fold.

### Đăng ký (đề xuất dòng cho `experiments/EXPERIMENT_REGISTRY.md` — agent này không được ghi file đó)
| E020 | Interaction screening 15 biến thể dataset (EBM pair vs main, HGB full vs additive, LR) | P4.2 | H-S06 | ✅ done | py3.11 pinned (interpret 0.7.8, sklearn 1.7.1) | folds 2026 (5×3; DS-07/10 5×1), model 1000·rep+fold | ≈ 1.2 (2 worker × 37 phút) | Chỉ DS-15 có ΔEBM > 0 (+0.033) nhưng LR ≥ EBM_pair → nghi artifact cộng tuyến; liver: không có lợi ích pair (ILPD ΔEBM −0.002 [−0.011, +0.007]); 3 dataset ceiling | `E020_interaction_screening/` |
