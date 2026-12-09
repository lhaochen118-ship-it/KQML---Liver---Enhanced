# Baseline Verification Report (P2.5) — KQML-Liver

Ngày: 2026-12-09 · Branch dữ liệu: `drop18` (D-010) và `keep18` (sensitivity; đề xuất làm nhánh chính cho claim mới — D-019, chờ người dùng).
Protocol: RepeatedStratifiedKFold 5×5 (seed 2026), preprocessing fit trong train fold, inner train/val 50/50 như bản gốc, seed/fold = 1000·rep+fold. CI: corrected resampled t (Nadeau–Bengio). Bảng số đầy đủ (tự sinh): `reports/p2/tables.md`, `reports/p2/bvr_tables.md`, `reports/p2/e014_tables.md`, CSV trong `reports/p2/`.
Trạng thái: **đã kiểm chứng** trong phạm vi ILPD, 25 outer folds. Margin tương đương ±0.02/±0.05 là **post hoc** (mô tả).

## 1. Table 1 đã hiệu chỉnh (drop18, AUROC mean [95% CI])
| Mô hình / protocol | AUROC | Bal.Acc | Spec |
|---|---|---|---|
| Paper gốc (1 split, ngưỡng 0.5) | không báo cáo (Acc 0.820, Recall 1.000) | — | — |
| Tái lập chính xác, cùng split (E010) | 0.700 | 0.667 | 0.333 |
| KQML, protocol gốc (epoch cố định), 5×5 CV | 0.623 [0.554, 0.692] | 0.573 | 0.335 |
| KQML, checkpoint theo val + Youden(val) | 0.708 [0.652, 0.765] | 0.657 | 0.775 |
| KAN-only (bỏ PQC), checkpoint theo val | 0.707 [0.652, 0.762] | 0.663 | 0.782 |
| Logistic regression (nested) | 0.764 [0.726, 0.803] | 0.722 | 0.886 |
| SVM-RBF (nested) | 0.775 [0.728, 0.822] | 0.731 | 0.893 |
| EBM (nested) | 0.768 [0.726, 0.809] | 0.712 | 0.849 |
keep18: KQML gốc 0.582, KQML checkpoint-val 0.677, LR 0.751, SVM 0.754, EBM 0.748 (xem `bvr_tables.md` §C).

## 2. Kết luận chính
1. **H-S02 xác nhận**: dưới protocol gốc, KQML kém LR ΔAUROC = −0.141 (p_Holm = 0.010, drop18); keep18 −0.169 (p_Holm = 0.0006). Với checkpoint theo val, khoảng cách −0.056 (p = 0.031, không còn ý nghĩa sau Holm). Không cấu hình KQML nào (C00–C17) vượt baseline cổ điển mạnh.
2. **Protocol quyết định nhiều hơn kiến trúc**: chọn checkpoint theo val +0.085 AUROC (drop18, p = 0.023), +0.095 (keep18, p = 0.005). Recall 100% của paper là artifact ngưỡng 0.5 + epoch cuối.
3. **Dequantization (H-S01)**: Fourier link cổ điển bậc 14 vs PQC: −0.014 [−0.046, +0.018] (best_val). Không phát hiện khác biệt; margin ±0.01 đặt trước **không khả thi** với ILPD (nửa độ rộng CI ≈ 0.03) → *inconclusive at pre-specified margin*; tương đương ở ±0.05 (post hoc).
4. **PQC không đóng góp**: bỏ hẳn PQC (C02) ≈ C00 ở best_val (−0.002 [−0.038, +0.035]); ở epoch cuối C02 **tốt hơn** +0.062 [+0.005, +0.120].
5. **Mạch đa qubit như paper mô tả (C08 2 qubit, C09 3 qubit, ZZ + CNOT)**: không khác C00 (−0.007, −0.004 ở best_val; CI ⊂ ±0.05). OC-03 ("PQC đa qubit mô hình hoá tương tác bậc cao bổ sung") không được hỗ trợ.
6. **Thành phần khác**: bỏ class weights (C03) ≡ C00 trong ±0.02 (F-006: ENS weighting gần như không hoạt động); raw features (C05), bỏ x·cos x (C06), val 20% (C10): không phát hiện khác biệt; MLP backbone (C07) −0.031 [−0.072, +0.010].
7. **E014 (cơ chế overfitting epoch cuối)**: *mọi* link tuần hoàn — kể cả bậc r = 1 — làm AUROC epoch cuối kém identity (−0.06 đến −0.11, CI loại 0), nhưng **không có dose-response theo r** (r = 1 tệ nhất). ⇒ giả thuyết "dung lượng tần số của link gây overfit" bị bác bỏ ở dạng dose-response; nguyên nhân phù hợp hơn là bản chất không đơn điệu/tuần hoàn của link. Ở best_val mọi bậc r tương đương nhau (|Δ| ≤ 0.023).

## 3. Giới hạn
Một dataset nhỏ (n ≈ 554/570); 25 folds không độc lập (đã dùng corrected t); margin tương đương post hoc; KAN fast mode (đã kiểm chứng trùng E010); E021 (screening interaction đa dataset) **chưa chạy** (dừng theo yêu cầu người dùng).
