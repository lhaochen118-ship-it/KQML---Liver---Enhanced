# Research Quality Criteria

## 1. Integrity (bắt buộc, mục 13)
- Không tạo kết quả, citation, theorem, proof, dataset, repository giả. Citation chưa xác minh phải gắn nhãn `[UNVERIFIED]`.
- Không cherry-pick; báo cáo negative results (`negative_results/`); không SOTA/novelty claim thiếu bằng chứng/prior-art check.
- Không dùng test/confirmatory để tối ưu; không leakage; không kết luận nhân quả/quantum advantage thiếu cơ sở.
- Dữ liệu y sinh: chia theo bệnh nhân nếu nhiều bản ghi/bệnh nhân; kiểm tra trùng, overlap, target-derived features; fit preprocessing/imputation/scaling/feature selection trong train fold; không oversampling trước split; kiểm tra missingness mechanisms; nested CV; subgroup; tuân thủ TRIPOD+AI khi có claim lâm sàng.
- Mọi thay đổi dữ liệu (loại dòng, sửa giá trị) phải có tiêu chí viết ra trước, áp dụng trong pipeline, báo cáo trong paper (bài học PF-03).

## 2. Research question
Quan trọng; gap thật (đã kiểm tra P3); trả lời được trong tài nguyên; câu trả lời *bất kể chiều nào* đều có giá trị.

## 3. Hypothesis (mục 9)
Cấp cơ chế; có giả thuyết cạnh tranh; có tiêu chí xác nhận/bác bỏ định lượng trước khi chạy; nêu confounders; dẫn tới hiểu biết hữu ích dù xác nhận hay bác bỏ. Hypothesis "thêm layer tăng accuracy" chỉ được ghi là engineering hypothesis.

## 4. Evaluation (mục 11)
| Nhóm | Metric | Khi dùng |
|---|---|---|
| Predictive | **AUROC (primary, đề xuất)**, AUPRC, balanced acc, sens/spec @ ngưỡng chọn trên val, MCC, log loss | mọi classification |
| Reliability | Brier, ECE, reliability plot, selective risk/coverage | P11 |
| Interpretability | faithfulness (deletion/insertion), stability (seed/bootstrap), interaction recovery (precision/recall vs ground truth), function reconstruction error | synthetic + P11 |
| Generalization | cross-dataset, subgroup worst-group, learning curves | P11 |
| Efficiency | params, train/infer time, memory, qubits, depth, gates, circuit evaluations/shots | mọi so sánh quantum vs classical |
| Clinical (nếu claim) | performance tại ngưỡng lâm sàng, calibration-in-the-large, decision curve | chỉ khi có claim lâm sàng |
Primary metric khoá tại G1; không đổi vì kết quả thuận lợi hơn ở metric khác.

## 5. Fair comparison (mục 12)
Cùng split/fold; preprocessing không leakage; ngân sách tuning tương đương và báo cáo; ≥ 10 seeds khi phù hợp; CI 95%; kiểm định + effect size; chi phí tài nguyên. Quantum vs classical: so sánh **cùng số tham số**, cùng tập tần số khả dĩ (surrogate), cùng budget tuning. Foundation models: kiểm tra khả năng dataset có trong pretraining, công bố giới hạn.

## 6. Statistics
Phân biệt exploratory vs confirmatory; multiple comparisons (Holm) cho họ giả thuyết confirmatory; corrected resampled t-test cho CV; Wilcoxon + Holm qua dataset; TOST cho equivalence; báo cáo effect size; không nhầm significance với practical significance; power analysis thô trước confirmatory.

## 7. Contribution strength (mục 17) & submission readiness (G4)
Checklist 17 câu hỏi của prompt, mỗi câu trả lời kèm link bằng chứng (claim-evidence matrix). G4 thêm: code chạy lại từ đầu (fresh env) cho bảng chính; data availability; mọi citation xác minh; limitations trung thực; overlap với paper ACIVS đã xử lý; reviewer simulation không còn weakness "critical" chưa xử lý.

## 8. Theory
Phân biệt rõ: định lý đã chứng minh / lập luận trực giác / conjecture / bằng chứng số. Mỗi chứng minh: kiểm tra số trên ví dụ, tìm counterexample chủ động, kiểm tra prior art. Không viết định lý chỉ để paper "có vẻ sâu".
