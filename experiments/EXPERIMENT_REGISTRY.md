# Experiment Registry

| ID | Tên | Phase | Hypothesis/Q | Trạng thái | Env | Seeds | CPU-giờ | Kết quả chính | Thư mục |
|---|---|---|---|---|---|---|---|---|---|
| E000 | Preliminary audit: dataset, 18 dòng bị loại, CI của metric gốc, baseline tham chiếu | P1 (sơ bộ) | H-S02, PF-03/04 | ✅ done | py3.11 sklearn 1.7.1 (chính) + py3.13 sklearn 1.9.1 (đối chiếu) | 0 (CV 5×20), 42 (split gốc), 0–9 (CV 5×10) | < 0.1 | 15/18 dòng loại là âm; 10/15 bị LR phân loại sai OOF vs 13% ở ca âm khác; LR AUC 0.815 vs gốc 0.700 cùng split; LR CV AUC 0.750 (giữ 18 dòng) / 0.763 (loại) | `E000_preliminary_audit/` |
| E001 | Cấu trúc tầng lượng tử thực thi | P1 (sơ bộ) | Prop-1 | ✅ done | py3.11, pennylane 0.42.3 | 0, 100–104 | < 0.01 | 1 qubit, 0 cổng 2-qubit, 14 cổng mã hoá; output là trig poly bậc 14 (sai số > bậc 14 ≤ 1.3e-16) | `E001_quantum_layer_structure/` |

Kế hoạch (planned, chưa chạy): E010 exact reproduction (P2.1); E011 sensitivity grid (P2.2); E012 component ablation incl. dequantization (P2.3); E013 strong baselines (P2.4).
Ghi chú: E000/E001 chạy trước khi commit đầu tiên của repo này; commit chứa code = commit thêm thư mục này.
