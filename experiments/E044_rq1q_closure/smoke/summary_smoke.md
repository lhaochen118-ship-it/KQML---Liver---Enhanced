# E044 — summary (tự sinh bởi `aggregate.py`; không sửa tay)

- Rows: 90 (một dòng = một (fold, subsample)); datasets: DS-08; arms: fourier_full, fourier_map, fourier_mapshuf, fourier_parity, kan_only, pqc.
- δ_R = 0.02; Δ = A − B (AUROC; dương = A tốt hơn); Nadeau–Bengio, J = số outer fold ghép cặp (đủ = 25); subsample seeds được lấy trung bình trong fold trước. Holm trong họ = hypothesis × dataset (`p_Holm`); biến thể PREREG §4.4 hypothesis × vùng dữ liệu: cột `p_Holm(zone)`.
- Trạng thái: **thăm dò/development** — DS-01 là exploratory; DS-08/17/18/19 là development. Không có dữ liệu confirmatory.

## 1. Quyết định (quy tắc trong README §Decision rules)

- H-P01 [DS-08]: không kết luận (không n nào có nửa độ rộng CI 90% < δ_R) — CHƯA ĐỦ 25 fold
- **Trigger H-P02** (PQC − Full > δ_R ở n ≤ 100, p_Holm < 0.05): không
- H-P03 [DS-08]: chưa xác nhận (không TOST ở mọi n)

## 2. Mean theo arm (trung bình qua fold; subsample đã lấy trung bình trong fold)

| dataset | n | arm | folds | AUROC | Brier | log-loss | BA@thr_inner | chosen cfg (mode) | refit ep (median) | CPU-s/fold |
|---|---|---|---|---|---|---|---|---|---|---|
| DS-08 | 50 | fourier_full | 5 | 0.747 | 0.216 | 0.622 | 0.672 | 0 | 50 | 181 |
| DS-08 | 50 | fourier_map | 5 | 0.755 | 0.216 | 0.622 | 0.677 | 0 | 72 | 320 |
| DS-08 | 50 | fourier_mapshuf | 5 | 0.749 | 0.218 | 0.627 | 0.669 | 0 | 50 | 425 |
| DS-08 | 50 | fourier_parity | 5 | 0.759 | 0.214 | 0.618 | 0.702 | 0 | 38 | 219 |
| DS-08 | 50 | kan_only | 5 | 0.801 | 0.195 | 0.576 | 0.703 | 0 | 68 | 46 |
| DS-08 | 50 | pqc | 5 | 0.764 | 0.209 | 0.608 | 0.697 | 2 | 63 | 397 |

## 3. Contrast ghép cặp (AUROC)

| dataset | n | A − B | họ | J | Δ | CI95 | CI90 | CI90 (NB n_pool) | p | p_Holm | p_TOST | p_TOST,Holm | p(|Δ|>δ),Holm | p_Holm(zone) | kết luận |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DS-08 | 50 | pqc − fourier_full | H-P01 | 5* | +0.017 | [-0.054, +0.088] | [-0.037, +0.071] | [-0.037, +0.071] | 0.545 | 1.000 | 0.453 | 1.000 | 1.000 | 1.000 | không kết luận (CI 90% rộng hơn margin) |
| DS-08 | 50 | pqc − fourier_parity | H-P01 | 5* | +0.005 | [-0.093, +0.102] | [-0.070, +0.080] | [-0.070, +0.080] | 0.900 | 1.000 | 0.343 | 1.000 | 1.000 | 1.000 | không kết luận (CI 90% rộng hơn margin) |
| DS-08 | 50 | fourier_parity − fourier_full | H-P01 | 5* | +0.012 | [-0.039, +0.063] | [-0.027, +0.051] | [-0.027, +0.051] | 0.546 | 1.000 | 0.346 | 1.000 | 1.000 | 1.000 | không kết luận (CI 90% rộng hơn margin) |
| DS-08 | 50 | pqc − fourier_map | H-P03 | 5* | +0.009 | [-0.080, +0.097] | [-0.059, +0.077] | [-0.059, +0.077] | 0.796 | 1.000 | 0.371 | 0.859 | 1.000 | 1.000 | không kết luận (CI 90% rộng hơn margin) |
| DS-08 | 50 | fourier_map − fourier_full | H-P03 | 5* | +0.008 | [-0.046, +0.062] | [-0.034, +0.050] | [-0.034, +0.050] | 0.702 | 1.000 | 0.286 | 0.859 | 1.000 | 1.000 | không kết luận (CI 90% rộng hơn margin) |
| DS-08 | 50 | fourier_map − fourier_mapshuf | H-P03 | 5* | +0.006 | [-0.119, +0.130] | [-0.090, +0.101] | [-0.090, +0.101] | 0.905 | 1.000 | 0.383 | 0.859 | 1.000 | 1.000 | không kết luận (CI 90% rộng hơn margin) |
| DS-08 | 50 | pqc − kan_only | control | 5* | -0.037 | [-0.107, +0.033] | [-0.091, +0.017] | [-0.091, +0.017] | 0.215 | 0.215 | 0.733 | 0.733 | 0.535 | 0.215 | không kết luận (CI 90% rộng hơn margin) |

`*` = chưa đủ 25 fold (kết quả tạm, không dùng cho quyết định).
CI90 (NB n_pool): sensitivity với n_train = kích thước training pool đầy đủ (hiệu chỉnh NB nhỏ hơn).

