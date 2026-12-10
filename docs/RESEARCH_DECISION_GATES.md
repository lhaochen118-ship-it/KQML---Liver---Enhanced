# Research Decision Gates

Quyết định khả dĩ tại mọi gate/step: **Continue, Refine, Expand, Combine, Simplify, Pivot, Pause, Reject** (mục 16). Mỗi quyết định ghi `DECISION_LOG.md` với bối cảnh, phương án, bằng chứng, lý do, điều kiện xem xét lại. Không tiếp tục chỉ vì đã đầu tư nhiều; không chuyển hướng vì một thất bại đơn lẻ.
Ngưỡng định lượng dưới đây là đề xuất ban đầu; **giá trị đã khoá tại G1 nằm ở `docs/PREREGISTRATION.md` §4.3 và §6** (vd. δ_R = 0.02 AUROC cho dữ liệu thực; δ_S = 0.01 cho synthetic) — khi mâu thuẫn, PREREGISTRATION thắng.

## G1 — Foundation Gate (sau P2–P4)
| ID | Tiêu chí | Đạt khi |
|---|---|---|
| F1 | Reproduction | Kết quả gốc tái lập (confusion matrix khớp) **hoặc** sai lệch được giải thích bằng nguyên nhân cụ thể |
| F2 | Corrected baselines | Bảng baseline mạnh với CI 95% trên ILPD + ≥ 2 dataset y sinh |
| F3 | Protocol | `PREREGISTRATION.md` đóng băng (hash trong Decision Log); primary metric khoá |
| F4 | Synthetic suite | Oracle model khôi phục ground-truth interaction (recall ≥ 0.9 ở noise thấp); kiểm thử đơn vị pass |
| N1 | Novelty | RQ\* và ít nhất 1 trong Prop-1/Conj-2/ý tưởng lõi có verdict "novel" hoặc "partially known với khoảng trống rõ" |
| U1 | User | Q-01 (18 dòng) đã có quyết định |
Quyết định: tất cả đạt → Continue (Stage II). N1 trượt → trigger T1 (mở lại so sánh chiến lược). F2 cho thấy không dataset y sinh nào có interaction signal → trigger T2. F1/F3/F4 trượt → Refine (lặp P2/P4, timebox 2 session).

## G2 — Mechanism / Scenario Gate (sau P7)
Định nghĩa: *surrogate cổ điển cùng ngân sách* = mô hình cổ điển với số tham số ≤ PQC module và cùng tập tần số khả dĩ (hoặc RFF/MLP cùng tham số), tuning cùng budget.
| Kịch bản | Tiêu chí (tất cả phải thoả) |
|---|---|
| **α** | (i) Trên ≥ 1 họ synthetic task có cấu trúc định trước, PQC topology-khớp vượt surrogate tốt nhất với effect định trước (đề xuất: interaction-recovery F1 +0.10, hoặc cần ≤ 1/1.5 số mẫu để đạt cùng AUROC), Holm-adjusted p < 0.05 qua ≥ 10 seeds; (ii) lợi thế biến mất khi topology không khớp (kiểm soát); (iii) trên ≥ 1 dataset thực: non-inferior AUROC (margin 0.01) và lợi thế ở ≥ 1 tiêu chí phụ đã khai báo |
| **β** | Mọi lợi ích quan sát được của PQC được surrogate tái tạo: TOST equivalence (margin 0.01 AUROC / 0.05 recovery F1) trên các task đã thử; **và** có ít nhất một insight lý thuyết/thực nghiệm đáng công bố (vd. Prop-1/Conj-2 xác nhận, quantum-inspired variant cải thiện interaction recovery) |
| **γ** | Không thoả α; không variant KAN/hybrid/quantum-inspired nào vượt baseline diễn giải mạnh nhất (EBM/GA2M) ở primary metric hoặc ở tiêu chí phụ đã khai báo |
Ngoài ra: nếu hết ngân sách Stage II mà chưa đủ bằng chứng → chọn kịch bản theo bằng chứng hiện có, báo cáo người dùng; có thể đề xuất gia hạn có thời hạn.

## G3 — Method Lock Gate (sau P10)
Spec toán + code sạch + unit tests; config hash; ablation plan; confirmatory protocol (datasets, baselines, seeds, budget, phân tích thống kê, tiêu chí claim) đóng băng; kế hoạch báo cáo nếu kết quả âm. Không còn thay đổi kiến trúc sau G3 (thay đổi → vùng confirmatory mới).

## G4 — Submission Readiness Gate (sau P13)
Checklist `RESEARCH_QUALITY_CRITERIA.md` §7. Thiếu mục critical → quay Phase tương ứng.

## Gate nội bộ Phase
| Vị trí | Điều kiện |
|---|---|
| Kết thúc mỗi iteration P7 | Decision per track; track không có finding mới sau 2 iteration → Pause/Reject |
| Screening P8 | **(Đã thay bởi PREREG §6 + `methods/P8_METHOD_PORTFOLIO.md` §5: dataset development, δ_R = 0.02, ≥ 3/4 dataset; quy tắc đó đã dùng ở E050.)** Đề xuất ban đầu: ứng viên thua baseline mạnh nhất > 0.02 AUROC trên ≥ 2/3 exploratory datasets và không có lợi thế phụ → loại (có thể cứu nếu có lý do khoa học rõ, tối đa 1 lần) |
| Theory | Proposition bị counterexample → refuted, ghi negative result; không "vá" để giữ claim |
