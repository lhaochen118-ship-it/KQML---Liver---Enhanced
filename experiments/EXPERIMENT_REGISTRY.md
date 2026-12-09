# Experiment Registry

| ID | Tên | Phase | Hypothesis/Q | Trạng thái | Env | Seeds | CPU-giờ | Kết quả chính | Thư mục |
|---|---|---|---|---|---|---|---|---|---|
| E000 | Preliminary audit: dataset, 18 dòng bị loại, CI của metric gốc, baseline tham chiếu | P1 (sơ bộ) | H-S02, PF-03/04 | ✅ done | py3.11 sklearn 1.7.1 (chính) + py3.13 sklearn 1.9.1 (đối chiếu) | 0 (CV 5×20), 42 (split gốc), 0–9 (CV 5×10) | < 0.1 | 15/18 dòng loại là âm; 10/15 bị LR phân loại sai OOF vs 13% ở ca âm khác; LR AUC 0.815 vs gốc 0.700 cùng split; LR CV AUC 0.750 (giữ 18 dòng) / 0.763 (loại) | `E000_preliminary_audit/` |
| E001 | Cấu trúc tầng lượng tử thực thi | P1 (sơ bộ) | Prop-1 | ✅ done | py3.11, pennylane 0.42.3 | 0, 100–104 | < 0.01 | 1 qubit, 0 cổng 2-qubit, 14 cổng mã hoá; output là trig poly bậc 14 (sai số > bậc 14 ≤ 1.3e-16) | `E001_quantum_layer_structure/` |
| E010 | Exact reproduction KQML-Liver (split gốc, 2 phiên bản notebook) + kiểm chứng chế độ tăng tốc | P2.1 | PF-06, F-005 | ✅ done | py3.11 pinned; pykan 0.2.8, pennylane 0.42.3 | 42 | ≈ 0.4 | Tái lập chính xác TP81/FN0/TN10/FP20, AUROC 0.6996; fast mode trùng kết quả; PQCSim khớp PennyLane ≤1e-5 | `E010_exact_reproduction/` |
| E011/E012 | CV 5×5 sensitivity + component ablation C00–C10 | P2.2–P2.3 | H-S01, H-S02, PF-09, Q-05 | ✅ done (25/25 fold mọi config; C00–C02 cả 2 nhánh) | py3.11 pinned, kan_fast + PQCSim | 1000·rep+fold | ≈ 5 | C00 last 0.623 / best_val 0.708; Fourier14 ≡ PQC (±0.05); KAN-only ≥ C00; C08/C09 đa qubit ≈ C00 | `E011_E012_cv_sensitivity_ablation/` |
| E013 | Strong baselines nested CV (9 mô hình) | P2.4 | F-003/F-004, H-S02 | ✅ done (2×9×25) qua orchestrator (1 retry sau container restart) | py3.11 pinned + xgboost/lightgbm/catboost/interpret | 2026 (folds) | ≈ 4 | drop18: SVM 0.775, EBM 0.768, LR 0.764 | `E013_strong_baselines/` |
| E014 | Link-degree ladder (Fourier r ∈ {1,2,4,8}, PQC L ∈ {1,3,7}) | P2.3 | cơ chế overfit epoch cuối | ✅ done (7×25) qua orchestrator | như E011 | 1000·rep+fold | ≈ 1.5 | mọi link tuần hoàn kém identity ở epoch cuối, không dose-response theo r | `E014_link_degree_ladder/` |
| E020 | Dataset acquisition + audit tự động (8 UCI) | P4.1 | — | ✅ done | py3.11 | 0 | < 0.1 | xem DATASET_REGISTRY | `E020_dataset_audit/` |
| E021 | Interaction screening EBM 0 vs 10 pairs | P4.2 | H-S06 | ⏸ script + jobset sẵn, **chưa chạy** (dừng theo yêu cầu người dùng) | — | 1000·rep+fold | — | — | `E021_interaction_screening/` |

Giao thức CV chung (tạm thời, P2): RepeatedStratifiedKFold 5×5, `random_state=2026`; preprocessing fit trong train fold; với mô hình gốc, inner train/val 50/50 như bản gốc; báo cáo 2 trạng thái (`last`, `best_val`) × 2 ngưỡng (0.5, Youden trên val); metric chính AUROC. Hai nhánh dữ liệu: `drop18` (chính, D-010) và `keep18` (sensitivity).
Ghi chú: E000/E001 chạy trước khi commit đầu tiên của repo này; commit chứa code = commit thêm thư mục này.
