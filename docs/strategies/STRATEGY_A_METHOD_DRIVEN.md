# Strategy A — Method-driven Research

## 1. Triết lý
Contribution chính là **một phương pháp/kiến trúc mới** vượt trội đo được. Khoa học phục vụ thiết kế: literature và audit để tìm khoảng trống kiến trúc, rồi xây — tối ưu — so sánh SOTA.

## 2. Mục tiêu nghiên cứu
- O-A1: Thiết kế kiến trúc **Interaction-aware Quantum-KAN (IQ-KAN)**: KAN đảm nhiệm main effects (tầng additive), module PQC nhiều qubit đảm nhiệm *residual interactions*, topology entanglement suy ra từ đồ thị tương tác ước lượng.
- O-A2: Vượt hoặc ngang SOTA tabular (XGBoost/CatBoost/EBM/TabPFN) trên benchmark y sinh nhiều dataset, đồng thời có diễn giải nội tại.
- O-A3: Tổng quát hoá sang tabular learning (classification + regression).

## 3. Quy trình (Phase → Step)
| # | Phase | Step chính | Output |
|---|---|---|---|
| A0 | Init | env, repo, KB | repo tái lập |
| A1 | Audit | đọc code/paper, xác định module yếu | Architecture Analysis |
| A2 | Literature | KAN variants, QKAN, QML tabular, interaction nets | Prior-art Matrix |
| A3 | Gap | khoảng trống kiến trúc | Research Gap Map |
| A4 | Ideas | 30–50 biến thể kiến trúc | Idea Bank |
| A5 | Hypotheses | giả thuyết hiệu năng/kiến trúc | Hypothesis Registry |
| A6 | Math design | công thức IQ-KAN, loss, độ phức tạp | Method Spec |
| A7 | Development | implement, unit test | src/ |
| A8 | Experiments | screening → tuning → benchmark | Results |
| A9 | Optimization | HPO, ablation | Final config |
| A10 | Validation | external datasets | Validation report |
| A11 | Paper | viết, reviewer sim | Manuscript |

```mermaid
flowchart LR
A0-->A1-->A2-->A3-->A4-->A5-->A6-->A7-->A8-->A9-->A10-->A11
A8-.fail.->A6
A9-.fail.->A4
```
Dependency: tuyến tính; vòng lặp chính là A6↔A8 (thiết kế ↔ thực nghiệm).

## 4. Cơ chế sinh câu hỏi / ý tưởng / giả thuyết / phương pháp
- RQ sinh từ *giới hạn kiến trúc* (vd. "KAN không mô hình hoá interaction bậc cao hiệu quả với ít tham số").
- Ideas: design-space exploration (adaptive, MoE, tensorized, graph-based Quantum-KAN).
- Hypotheses chủ yếu dạng "kiến trúc X tốt hơn Y trên metric M".
- Novelty check: prior-art matrix theo trục kiến trúc; contribution đánh giá chủ yếu bằng ΔAUROC/ΔBalancedAcc + diễn giải.

## 5. Decision gates & điều kiện chuyển hướng/dừng
- GA1 (sau A8 screening): IQ-KAN ≥ best classical − 0.01 AUROC trên ≥ 60% dataset → tiếp tục; ngược lại quay A4.
- GA2 (sau A9): ablation cho thấy PQC đóng góp có ý nghĩa thống kê → tiếp; nếu không → loại PQC (pivot thành KAN-only method).
- Dừng: 3 vòng A4→A8 không đạt GA1.

## 6. Tài nguyên
CPU 4 lõi đủ cho screening nhỏ; HPO + benchmark 15–30 dataset × nhiều seed với simulator 6–10 qubit là **đắt** (ước lượng 200–600 CPU-giờ). Có thể cần GPU cho TabPFN/baselines lớn.

## 7. Deliverables
Method Spec, src/iqkan, benchmark tables, ablation, paper "IQ-KAN: …".

## 8. Contribution tiềm năng
Kiến trúc mới + benchmark; diễn giải interaction. Q1 chỉ khả thi nếu có ưu thế rõ hoặc ưu thế khác (sample-efficiency, interpretability) có bằng chứng.

## 9. Ưu điểm
- Sản phẩm cụ thể, dễ kể chuyện; dễ chia nhiệm vụ cho nhiều agent (module hoá).
- Ứng dụng thực tế rõ nếu thành công.

## 10. Hạn chế, rủi ro, failure modes
- **Anchoring cao**: mặc định Quantum-KAN là trục, trong khi audit (PF-01/02/04) cho thấy bằng chứng hiện có không ủng hộ đóng góp của PQC.
- Tabular SOTA rất khó vượt (tree ensembles, TabPFN) → rủi ro "kết quả âm" lớn, mà chiến lược ít cơ chế khai thác kết quả âm.
- Reviewer: "cải thiện do thêm tham số", "quantum không cần thiết" — chiến lược không cài sẵn dequantization control.
- Chi phí HPO lớn trước khi biết hướng có giá trị.
- Failure mode điển hình: nhiều biến thể kiến trúc, ít hiểu biết; paper "engineering".

## 11. Tận dụng KQML-Liver & mở rộng
Tận dụng trực tiếp pipeline KAN+PQC và khung diễn giải; mở rộng sang interaction-aware design và nhiều dataset. Ít mở rộng không gian câu hỏi khoa học.
