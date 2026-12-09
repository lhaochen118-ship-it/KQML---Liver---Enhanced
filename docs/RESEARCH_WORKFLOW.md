# Research Workflow

## 1. Chuỗi tri thức
Research Question → Research Gap → Idea → Hypothesis → Method → Experiment → Finding → Scientific Claim.
Mỗi đối tượng có ID (`RESEARCH_KNOWLEDGE_MANAGEMENT.md` §2) và liên kết hai chiều.

## 2. Experimental funnel (mục 10 prompt)
| Tầng | Mục đích | Dữ liệu | Ngân sách điển hình | Tiêu chí qua tầng |
|---|---|---|---|---|
| 1 Sanity | implementation, gradient, forward/backward, case đơn giản, tái lập | toy, unit tests | phút | test pass; overfit 1 batch; deterministic với seed |
| 2 Mechanism probing | cô lập từng cơ chế | synthetic có ground truth | < 1 CPU-giờ/thí nghiệm | phân biệt được ≥ 2 giả thuyết |
| 3 Rapid screening | nhiều candidate, ngân sách nhỏ | exploratory datasets, 3 seeds | successive halving | không thua baseline mạnh nhất > margin định trước |
| 4 Refinement | cải tiến ứng viên qua screening | development datasets, 5–10 seeds | vừa | cải thiện có CI |
| 5 Full benchmark | đánh giá đầy đủ | dev + confirmatory (chỉ sau G3) | lớn | protocol khoá |
| 6 Independent confirmation | dữ liệu/protocol độc lập | confirmatory locked | vừa | kết quả giữ vững |
| 7 Reviewer-driven | trả lời phản biện quan trọng | tuỳ | tuỳ | weakness được xử lý |
Nguyên tắc: ưu tiên **information gain**; không chạy hàng loạt chỉ để có nhiều kết quả.

## 3. Vòng lặp khám phá (P7)
```mermaid
flowchart LR
O[Observation]-->H[Hypothesis]-->T[Theory]-->M[Method]-->E[Experiment]-->V[Evidence]-->A[Analysis]-->F[Findings]-->NH[New hypothesis]-->IM[Improved method]-->O
A-->SK[Skeptic: alternative explanations]-->DE[Discriminating experiment]-->E
```
Sau mỗi vòng: phân tích cơ chế thành công/thất bại; kiểm tra alternative explanations; hiện tượng bất ngờ; mâu thuẫn với lý thuyết; hypothesis mới; literature bổ sung; cập nhật novelty & contribution assessment.

## 4. Phân bổ tài nguyên giữa track (Stage II)
Mỗi iteration, với mỗi thí nghiệm ứng viên e: điểm `IG(e) = P(kết quả thay đổi quyết định) × giá trị quyết định / chi phí`, ước lượng thô theo thang 1–5 và ghi lý do. Phân bổ: ~60% exploit (track dẫn đầu), ~25% explore (track khác), ~15% high-risk/divergent. Track không tạo finding mới sau 2 iteration → Pause/Reject (ghi Decision Log).

## 5. Tự phản biện (mục 15)
Với mỗi finding quan trọng, ghi 3 khối trong finding record: **Researcher** (ý nghĩa), **Skeptic** (≥ 2 giải thích thay thế + thí nghiệm phân biệt), **Reviewer** (novelty, validity, strength of evidence). Mỗi 3 iteration: review toàn bộ hướng — hướng hiện tại còn tốt nhất?

## 6. Quy ước thí nghiệm
- Thư mục `experiments/E{NNN}_{slug}/`: `README.md` (câu hỏi, hypothesis IDs, thiết kế, trạng thái), script, `config.yaml`, `results.json`, `run*.log`. Kết quả tổng hợp lớn → `results/`.
- Bắt buộc ghi: git commit, env (python + versions), seed(s), dataset ID + checksum, split ID, thời gian chạy, CPU-giờ.
- Pipeline chạy lại được bằng 1 lệnh; ghi log tự động; tiếp tục từ checkpoint khi chạy dài.
- Không dùng test/confirmatory để chọn bất cứ thứ gì; preprocessing fit trên train fold.
- Thí nghiệm chưa chạy phải ghi trạng thái `planned`, không viết kết quả kỳ vọng như đã kiểm chứng.

## 7. Dependency graph giữa Phase
Xem `RESEARCH_MASTER_PLAN.md` §2 (mermaid). Đường găng: P2 → P4 → G1 → P6 → P7 → G2 → P8 → P10 → G3 → P11 → P12 → P13.
