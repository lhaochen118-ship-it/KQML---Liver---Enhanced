# Experiment Registry

| ID | Tên | Phase | Hypothesis/Q | Trạng thái | Env | Seeds | CPU-giờ | Kết quả chính | Thư mục |
|---|---|---|---|---|---|---|---|---|---|
| E000 | Preliminary audit: dataset, 18 dòng bị loại, CI của metric gốc, baseline tham chiếu | P1 (sơ bộ) | H-S02, PF-03/04 | ✅ done | py3.11 sklearn 1.7.1 (chính) + py3.13 sklearn 1.9.1 (đối chiếu) | 0 (CV 5×20), 42 (split gốc), 0–9 (CV 5×10) | < 0.1 | 15/18 dòng loại là âm; 10/15 bị LR phân loại sai OOF vs 13% ở ca âm khác; LR AUC 0.815 vs gốc 0.700 cùng split; LR CV AUC 0.750 (giữ 18 dòng) / 0.763 (loại) | `E000_preliminary_audit/` |
| E001 | Cấu trúc tầng lượng tử thực thi | P1 (sơ bộ) | Prop-1 | ✅ done | py3.11, pennylane 0.42.3 | 0, 100–104 | < 0.01 | 1 qubit, 0 cổng 2-qubit, 14 cổng mã hoá; output là trig poly bậc 14 (sai số > bậc 14 ≤ 1.3e-16) | `E001_quantum_layer_structure/` |
| E010 | Exact reproduction KQML-Liver (split gốc, 2 phiên bản notebook) + kiểm chứng chế độ tăng tốc | P2.1 | PF-06, F-005 | ✅ done | py3.11 pinned; pykan 0.2.8, pennylane 0.42.3 | 42 | ≈ 0.4 | Tái lập chính xác TP81/FN0/TN10/FP20, AUROC 0.6996; fast mode trùng kết quả; PQCSim khớp PennyLane ≤1e-5 | `E010_exact_reproduction/` |
| E011/E012 | CV 5×5 (seed 2026) sensitivity + component ablation (11 config; dequantization Fourier, KAN-only, weighting, features, MLP backbone, 2–3 qubit) | P2.2–P2.3 | H-S01, H-S02, PF-09, Q-05 | ⏳ running | py3.11 pinned, kan_fast + PQCSim | 1000·rep+fold | ≈ 3–4 (ước tính) | — | `E011_E012_cv_sensitivity_ablation/` |
| E013 | Strong baselines nested CV (9 mô hình: majority, LR, SVM, RF, XGB, LGBM, CatBoost, MLP, EBM), cùng outer folds | P2.4 | F-003/F-004 | ⏳ running | py3.11 pinned + xgboost 3.2.0, lightgbm 4.7.0, catboost 1.2.10, interpret 0.7.8 | 2026 (folds) | ≈ 2–4 (ước tính) | — | `E013_strong_baselines/` |

Giao thức CV chung (tạm thời, P2): RepeatedStratifiedKFold 5×5, `random_state=2026`; preprocessing fit trong train fold; với mô hình gốc, inner train/val 50/50 như bản gốc; báo cáo 2 trạng thái (`last`, `best_val`) × 2 ngưỡng (0.5, Youden trên val); metric chính AUROC. Hai nhánh dữ liệu: `drop18` (chính, D-010) và `keep18` (sensitivity).
Ghi chú: E000/E001 chạy trước khi commit đầu tiên của repo này; commit chứa code = commit thêm thư mục này.
