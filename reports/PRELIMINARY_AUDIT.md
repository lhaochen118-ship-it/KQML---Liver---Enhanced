# Preliminary Research Audit — KQML-Liver (Phase 1, phần sơ bộ)

> Trạng thái: **sơ bộ (pre-approval)**. Đây là phần audit tối thiểu cần để thiết kế chiến lược,
> không phải Phase 1 đầy đủ. Mọi con số dưới đây truy xuất được về script + log trong `experiments/E000_*`, `experiments/E001_*`.
> Ngày: 2026-12-09.

## 1. Nguồn đã đọc

| Nguồn | Vị trí trong repo | Ghi chú |
|---|---|---|
| Paper (12 trang, ACIVS 2026, under review) | `original/KQML-Liver/KQML-Liver ….pdf` | Đọc toàn văn qua `pdftotext` |
| README gốc | `original/KQML-Liver/README.md` | commit gốc `c49b57f` |
| Notebook do người dùng cung cấp | `original/notebooks/kqml-liver.ipynb` | sha256 `f6c88f2d…`; có output đã chạy |
| Notebook cũ trong git history | `original/notebooks/1-82-80_from_git_history.ipynb` | đã bị xoá ở commit `2e0a1d5`; cho cùng confusion matrix |
| Dataset ILPD | `data/raw/IndianLiverPatientDataset(ILPD).csv` | khôi phục từ git history (bị xoá ở `c49b57f`) |

## 2. Tóm tắt công trình gốc (những gì paper tuyên bố)

Pipeline: impute (IterativeImputer) → StandardScaler → PCA(7) ‖ FA(7) ‖ LDA(1) → `x·cos(x)·π/2`
→ KAN → PQC (QAOA embedding + CNOT, "2–3 qubits") → ⟨Z⟩ → sigmoid. Mất cân bằng: ENS weights + power
scaling + smoothing + Focal Loss. Kết quả: Acc 0.8198, Prec 0.8020, Rec 1.000, F1 0.8901 trên ILPD;
diễn giải: feature importance (TB > A/G > SGOT …), symbolic formula, pairwise interaction maps.

## 3. Phát hiện sơ bộ (đã kiểm chứng bằng code/log)

Ký hiệu mức độ: 🔴 nghiêm trọng (ảnh hưởng trực tiếp tính hợp lệ của claim), 🟠 quan trọng, 🟡 nhỏ.

### PF-01 🔴 Mạch lượng tử thực thi có **1 qubit**, không có entanglement, không có ZZ coupling
- Code: `n_qubits = 1`, `QAOAEmbedding(13 layers)`, `BasicEntanglerLayers(2 layers)` (cell 22); KAN `width=[15,16,8,n_qubits]` → latent **vô hướng** (cell 30).
- E001 (`experiments/E001_quantum_layer_structure/results.json`): mạch khai triển có 16 RX + 13 RY, **0 cổng 2-qubit**; 14 cổng mã hoá dữ liệu.
- Paper (Eq. 5, Fig. 4, §3.3) mô tả m qubit, `J_ij Z_i Z_j`, CNOT, "2–3 qubits, 1–2 entangle layers". **Không khớp với code đã cho kết quả.**
- Hệ quả: claim "quantum module models complementary higher-order feature interactions" không được hỗ trợ bởi implementation.

### PF-02 🔴 Tầng lượng tử đã dùng tương đương chính xác một **đa thức lượng giác bậc ≤ 14** của một biến
- Với một qubit và r = 14 cổng `RX(z)`, ⟨Z⟩(z) = Σ_{k=0}^{14} a_k cos kz + b_k sin kz (Schuld, Sweke & Meyer 2021 — *cần xác minh trích dẫn ở Phase 3*). E001 xác nhận số: năng lượng phổ ở tần số > 14 ≈ 1e-16.
- Do đó KQML-Liver (bản đã chạy) = **KAN → link function tuần hoàn 1-D học được → logistic**. Phần "quantum" là một hàm 1 biến có thể tái tạo cổ điển bằng ≤ 29 hệ số Fourier.
- Quan sát phụ (chưa phải finding): với tham số ngẫu nhiên, biên độ hệ số Fourier giảm nhanh theo tần số (0.32, 0.20, 0.16 … 1e-5 ở k=13) → gợi ý *spectral concentration* — hạt giống cho hypothesis H-S03.

### PF-03 🔴 18 dòng bị loại thủ công, tập trung vào **ca âm tính khó**, không được báo cáo trong paper
- Cell 11: `drop_idx = [134, 102, …, 411]`, comment "18 rows bạn vừa gửi"; tiêu chí chọn **không được ghi lại**. Paper nói dùng 583 records, không nhắc việc loại dòng.
- E000: 15/18 dòng bị loại là âm tính (83.3%) so với 28.6% toàn bộ dữ liệu.
- Với logistic regression (class-balanced, 5×20 repeated CV trên 583 dòng), **10/15** ca âm bị loại bị phân loại sai out-of-fold, so với **13.2%** ở các ca âm còn lại; xác suất trung bình gán cho nhãn đúng 0.506 vs 0.614.
- Loại 18 dòng làm AUC CV của LR tăng 0.750 → 0.763. Sau lọc + drop_duplicates: 554 dòng (403/151).
- Diễn giải trung lập: dữ liệu không cho biết *lý do* loại (có thể là lỗi dữ liệu đã biết); nhưng về mặt thống kê, tập bị loại giàu ca khó cho lớp thiểu số. **Phải được giải trình hoặc hoàn tác** trước mọi claim mới (Risk R-01).

### PF-04 🔴 Hiệu năng gốc thấp hơn logistic regression trên **cùng test split**
- Confusion matrix suy ra từ output: TP=81, FN=0, TN=10, FP=20 → specificity **0.333**, balanced accuracy **0.667**, ROC-AUC **0.700**, MCC 0.517 (các chỉ số này có trong notebook nhưng không có trong paper).
- Cùng split (seed 42, đã kiểm tra trùng khớp giữa sklearn 1.7.1 và 1.9.1), logistic regression (L2, `class_weight='balanced'`, không tuning, cùng imputer): **AUC 0.815**, balanced acc 0.754 (accuracy@0.5 chỉ 0.703 vì mô hình cân bằng lớp — accuracy không phải thước đo phù hợp ở đây).
- Majority-class classifier đạt accuracy 0.730 trên cùng test set. Recall 100% là hệ quả của việc dự đoán gần như toàn bộ là dương ở ngưỡng 0.5, không phải năng lực phân biệt.
- 95% CI: accuracy [0.738, 0.880], specificity [0.19, 0.51], AUC ≈ [0.60, 0.80] (Hanley–McNeil). Với n_test=111 (30 âm), khác biệt giữa các phương pháp trong Table 1 của paper nằm trong nhiễu.

### PF-05 🟠 Không có feature gốc trong input; diễn giải theo feature gốc chưa được giải thích
- Input của KAN = 15 thành phần PCA(7)+FA(7)+LDA(1) (cell 15). README nói "integrated with the original features" — code thì không. Feature importance trong Table 2 (TB, A/G …) đòi hỏi back-projection qua PCA/FA/LDA và qua `x·cos x` (không đơn ánh) — quy trình này không có trong notebook. Cần kiểm tra lại ở Phase 1/2.

### PF-06 🟠 Lựa chọn siêu tham số/epoch có dấu hiệu được điều chỉnh theo test
- Early stopping bị comment; `epochs` = 200 (bản cũ) / 223 (bản mới); `psi` = 0.5 / 0.502; val loss đạt min quanh epoch ~18 rồi tăng liên tục (overfitting rõ). Validation set (222 mẫu, 40% dữ liệu) **không được dùng** cho model selection; train chỉ có 221 mẫu.
- Không có cơ chế ghi lại nơi các giá trị (`gamma=4.5`, `alpha=0.3`, `psi`, epochs) được chọn → không loại trừ được test-set tuning.

### PF-07 🟠 Đánh giá một split, một seed; baseline "reproduced" không truy xuất được
- Table 1 so với các phương pháp "reproduced under the same protocol" nhưng repo/notebook không chứa code các baseline → không kiểm tra được; mọi so sánh trong Table 1 dựa trên accuracy/recall ở ngưỡng 0.5, vốn phụ thuộc mạnh vào ngưỡng và tỉ lệ lớp.

### PF-08 🟡 Các điểm kỹ thuật khác
- Trọng số lớp cực đoan `{0: 1.858, 1: 0.142}` (tỉ lệ 13:1) kết hợp Focal α=0.3 — nhưng mô hình vẫn thiên về lớp dương → hành vi tối ưu hoá cần phân tích.
- `x·cos(x)` không đơn điệu, nhiều-một → mất thông tin; lý do "phù hợp angle encoding" không áp dụng vì KAN đứng trước mạch lượng tử.
- Paper nói Hadamard initialization (Eq. 4); `QAOAEmbedding` không có Hadamard.
- Dataset gốc và LICENSE (Apache-2.0) đã bị xoá khỏi HEAD của repo gốc; đã khôi phục từ history kèm checksum.

### PF-09 🟠 Class weighting ENS gần như không hoạt động (lỗi `reduction`) — *bổ sung trong P2.1*
- Cell 38 gọi `BinaryFocalLoss(alpha=0.3, gamma=1.0)` với dòng `# reduction="mean"` bị comment → dùng mặc định `reduction="mean"` → `criterion(out, y)` trả về **scalar**. Cell 41 lại ghi chú "raw loss dạng vector, vì reduction='none'" rồi tính `(raw_loss * batch_weights.unsqueeze(1)).mean()`.
- Hệ quả (đọc code, kiểm chứng): trong mỗi batch, hai lớp có trọng số như nhau; trọng số ENS `{0: 1.858, 1: 0.142}` chỉ nhân **toàn batch** với trọng số trung bình của batch. Với Adam (gần bất biến với hệ số tỉ lệ gradient), hiệu ứng còn lại chỉ là thay đổi tỉ lệ giữa các bước. Cân bằng lớp thực tế chỉ đến từ Focal α=0.3.
- Giải thích khả dĩ cho PF-08 (mô hình vẫn thiên về lớp dương dù trọng số 13:1).
- Mức ảnh hưởng thực nghiệm: **chưa đo** → E012 config C03 (`weighting=none`) và C04 (`per_sample`, đúng ý định ghi chú) so với C00.

## 4. Điểm mạnh có thể khai thác
1. Ý tưởng *KAN nén → mạch lượng tử nông* hợp lý về tài nguyên NISQ; khung diễn giải 3 góc (importance, symbolic, interaction) là khung đúng để nâng cấp.
2. PF-02 biến điểm yếu thành câu hỏi khoa học sắc: *hybrid KAN–PQC thực chất là KAN với edge/link function thuộc lớp Fourier có cấu trúc* → mở hướng lý thuyết (function class, spectral bias, dequantization) và hướng phương pháp (thiết kế topology mạch theo cấu trúc tương tác).
3. Dữ liệu y sinh dạng bảng, ít mẫu, có ground truth lâm sàng → bối cảnh tốt cho sample-efficiency, calibration, interaction discovery.

## 5. Lý do reviewer Q1 sẽ từ chối bản hiện tại (mô phỏng sơ bộ)
1. Quantum không cần thiết và không như mô tả (PF-01/02). 2. Hiệu năng ≤ LR, AUC 0.70 (PF-04). 3. Loại dữ liệu không báo cáo (PF-03). 4. Một split, không CI, không test thống kê (PF-04/07). 5. Diễn giải theo feature gốc không có cơ sở kỹ thuật (PF-05). 6. Một dataset, không external validation. 7. Không ablation (KAN-only, PQC-only, MLP, GAM/EBM).

## 6. Hàm ý cho chiến lược
- **Không thể** xây contribution Q1 bằng cách "cải tiến accuracy KQML-Liver" — nền bằng chứng hiện tại không đủ vững. Cần nền tảng đánh giá sạch trước (gate G1).
- Câu hỏi giá trị nhất hiện ra từ audit: *khi nào và vì sao một module PQC trong kiến trúc KAN đóng góp thứ mà cổ điển không tái tạo được — đặc biệt cho tương tác giữa thuộc tính?* Đây là trục của chiến lược được đề xuất (xem `docs/RESEARCH_STRATEGY_SELECTION.md`).
- PF-03 cần quyết định của người dùng/nhóm tác giả (xem Decision D-005, câu hỏi mở Q-01 trong `RESEARCH_STATE.md`).
