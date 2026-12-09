# Thay đổi Master Prompt V3.1 → V3.2 (đối chiếu tự động theo câu, 2026-12-09)

Nguồn: `handoff/ORIGINAL_MASTER_PROMPT.pdf` (V3.2, sha256 `0c608d7e…ee4a`) vs `handoff/history/MASTER_PROMPT_V3.1.pdf` (sha256 `d45f74c4…92d4`).
Phương pháp: `pdftotext` → bỏ header/footer → `difflib` theo câu. Các khác biệt chỉ do ngắt dòng/gạch nối bị bỏ qua.

| # | Mục | V3.1 | V3.2 | Tác động lên dự án |
|---|---|---|---|---|
| 1 | Bìa | "Final integrated version" | "Parallel CPU research"; Agent tự thực hiện từ đầu đến cuối, điều phối Kaggle CPU song song | Bối cảnh tài nguyên mới |
| 2 | **§2.1 (mới)** Autonomous End-to-End Research Agent | — | Agent tự nghiên cứu, viết code, chạy, điều phối tài nguyên, sửa lỗi; không yêu cầu người dùng chạy notebook/tải output; chỉ hỏi khi thiếu quyền/token/dữ liệu/tài nguyên hoặc vượt phạm vi; nếu môi trường không chạy kéo dài → lưu job ID/trạng thái/checkpoint vào repo | D-014: bỏ cơ chế chờ duyệt từng Phase; orchestrator phải resume được |
| 3 | §13 dữ liệu | "Không dùng dữ liệu trái cấp phép/đạo đức; bảo vệ quyền riêng tư" | "Chỉ dùng dữ liệu được phép nghiên cứu và chia sẻ theo điều kiện sử dụng" | Giữ nguyên quy tắc license trong Dataset Registry |
| 4 | **§18.1 (mới)** Kaggle CPU | — | ~17 tài khoản × 5 CPU Commit Sessions = 85 phiên lý thuyết (chưa kiểm chứng); Kaggle API/CLI chính thức; chỉ đưa vào pool tài khoản được phép theo điều khoản Kaggle, không dùng nhiều tài khoản để né quota; phân biệt submitted/queued/running | Resource registry + kiểm chứng quota thực tế trước khi lập lịch |
| 5 | **§18.2 (mới)** Orchestrator | — | resource registry, experiment planner, job generator, scheduler (DAG, priority, slots, batching), execution monitor (polling, backoff, retry hữu hạn), result collector, failure recovery, resume | `scripts/orchestration/` |
| 6 | **§18.3 (mới)** Song song quy mô lớn | — | song song theo hypothesis/arch/dataset/seed/fold/ablation…; multi-fidelity (smoke→pilot→screening→full); không dùng test set chọn ứng viên; đo throughput | `docs/PARALLEL_EXPERIMENT_PLAN.md` |
| 7 | **§18.4 (mới)** Deliverables | — | `docs/KAGGLE_EXECUTION_PLAN.md`, `docs/PARALLEL_EXPERIMENT_PLAN.md`, `configs/experiment_manifest.yaml`, `scripts/orchestration/`, `experiments/job_registry.jsonl`, `results/`, `reports/compute_utilization.md` | tạo trong phiên này |
| 8 | §19 | — | Mọi chiến lược phải tính đến Agent tự điều phối Kaggle; so sánh wall-clock, critical path, khả năng song song, chi phí xử lý lỗi, số thí nghiệm có giá trị; nhiệm vụ đầu phải thiết kế + kiểm tra khả năng triển khai orchestrator (smoke test khi có token) | Addendum so sánh chiến lược (`docs/RESEARCH_STRATEGY_COMPARISON.md` §V3.2) |
| 9 | §19.6 | thay đổi lớn mục tiêu/ngân sách → đề xuất người dùng | Agent tự quyết điều chỉnh trong phạm vi mục tiêu + nguồn lực; chỉ xin quyết định khi cần thêm quyền/tài nguyên/đổi mục tiêu cốt lõi | Cập nhật quy tắc trong `RESEARCH_STRATEGY_EVOLUTION.md` |
| 10 | §19.7, §20, §22 | dừng tại điểm phê duyệt | trình bày kế hoạch rồi **chủ động triển khai** theo thứ tự phụ thuộc; dừng chỉ khi người dùng yêu cầu | D-014 |
| 11 | §21.3 N (mới) | — | Handoff gồm Kaggle Execution State: danh mục job, scheduler config, quota đã kiểm chứng, output manifest, cách nạp credentials (không chép token) | `docs/RESEARCH_HANDOFF_PROTOCOL.md` |
| 12 | §21.6 | không đưa credentials vào handoff | lưu mã định danh tài khoản + hướng dẫn nạp token từ môi trường, không chứa giá trị token | như trên |

Không thay đổi: mục 3–12, 14–17 (ngoài chỉnh chữ), 18 Phase tham khảo, yêu cầu ≥ 3 chiến lược, cấu trúc handoff.
