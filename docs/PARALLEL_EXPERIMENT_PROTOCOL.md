# Parallel Experiment Protocol (Master Prompt V3.2 §18.3–18.7)

Áp dụng cho mọi thí nghiệm từ 2026-12-09. Công cụ: `tools/experiment_orchestrator/` (cách dùng: docstring `__main__.py`). Executor: `local` (container agent) và `kaggle` (`docs/KAGGLE_EXECUTION_PLAN.md`, đang tắt).

## 1. Đơn vị công việc: job
- Khai báo trong `experiments/registry/jobsets/<jobset>.yaml` (hỗ trợ `matrix` để sinh nhiều job). Trường bắt buộc (§18.3): experiment ID, hypothesis ID, method, dataset/version, split, seed policy, entry + args, outputs + schema, depends_on, resources (cpus, ram, ước lượng CPU-giờ), priority, timeout, max_retries; commit hash gắn lúc plan.
- `config_hash` = sha256 của (experiment, method, dataset, split, seed, entry, args, env, outputs); `job_id = <name>-<hash[:8]>`. Đổi bất cứ trường nào trong số đó → job mới; đổi priority/notes → cùng job.
- Script thí nghiệm phải **resume-safe** (bỏ qua đơn vị đã có trong output) để retry không tạo bản ghi trùng; validator kiểm tra trùng khoá (`unique_keys`).

## 2. Trạng thái & bền vững
`planned → dispatching → submitted → queued → running → finished → validated`; nhánh lỗi `failed → retry_wait → planned` hoặc `failed_final`; `timed_out`, `cancelled`. State ghi *trước và sau* mỗi dispatch vào `experiments/registry/state/<jobset>.state.json` (atomic) + `…events.jsonl` (append-only); được commit → handoff mang theo queue, job IDs, kernel slugs/versions, lỗi, lịch sử retry.
Resume = chạy lại lệnh `run`: job đang hoạt động được **đối chiếu** (pid + boot id cho local; `kernels status` cho Kaggle) trước; kernel đang QUEUED/RUNNING được nhận lại, không push lần hai (có test).

## 3. Lập lịch
- DAG: job chỉ chạy khi mọi `depends_on` đã `validated`. Ưu tiên theo `priority`, backfill slot trống ngay khi có (không chờ hết batch).
- Concurrency: local = `slots` (mặc định số lõi − 1, mỗi job 1 thread BLAS/torch, tính theo `resources.cpus`); Kaggle = `min(5, verified_quota)` của **một** tài khoản, 1 khi chưa xác minh.
- Chia batch theo hypothesis → model/config → dataset → (repeat, fold)/seed-block → ablation/synthetic regime; cỡ job 20–120 phút CPU (Kaggle) hoặc tuỳ ý (local).

## 4. Phễu thực nghiệm (§18.5)
| Tầng | Mục đích | Quy mô | Quy tắc dừng/lọc (định trước) |
|---|---|---|---|
| 0 sanity | smoke test, khớp số với bản tham chiếu | 1–5 fold | sai khác ngoài dung sai → dừng, sửa |
| 1 mechanism probe | kiểm tra cơ chế trên synthetic có ground truth + ILPD | 1–3 seed, synthetic nhỏ | dự đoán của giả thuyết không xuất hiện → ghi negative result |
| 2 screening | so sánh nhiều biến thể | 5-fold × 1–2 repeat | successive halving: giữ top-1/3 theo AUROC **inner-validation** (không dùng test fold) |
| 3 refinement | ít biến thể, nhiều repeat | 5×5 CV | tiêu chí của gate tương ứng |
| 4 full benchmark | development datasets | protocol P4 | chỉ sau G3 cho phương pháp mới |
| 5 independent confirmation | confirmatory datasets đã khoá | một lần | không chạm trước G3 |
Negative results luôn được validate + ghi `negative_results/`; không bỏ job thất bại khỏi báo cáo.

## 5. Lỗi & retry (§18.6)
| Loại | Ví dụ | Xử lý |
|---|---|---|
| Transient | timeout mạng, 5xx, process biến mất do restart container | retry tối đa `max_retries` (mặc định 2), backoff 120 s × 2^(k−1) |
| Quota / rate limit | "maximum number of concurrent sessions", 429 | trả job về queue (không tính attempt), dừng gửi tới executor đó 15 phút, hạ `verified_quota` |
| Auth | 401/403, thiếu credential | dừng dispatch toàn executor, ghi blocker; không thử lại tự động |
| Fatal | exit code ≠ 0 của script, sai schema, checksum/job-id/commit không khớp | `failed`/`failed_final` kèm log; sửa code/data rồi plan lại |
Log mỗi attempt: `results/raw_logs/<job_id>/attemptN.log` (local) hoặc `results/kaggle_outputs/<job_id>/kernel.log` (Kaggle).

## 6. Thu thập & kiểm chứng
Job chỉ được coi là hoàn thành khi `validated`: output tồn tại, parse được, đủ khoá bắt buộc, không trùng khoá, đúng số dòng kỳ vọng sau filter; với Kaggle thêm `JOB_RESULT.json` đúng job-id/config-hash/commit và sha256 từng file. Manifest kết quả: `results/manifest/<job_id>.json`. Job đã gửi/đang queued **không** phải kết quả.

## 7. Vòng phân tích thích ứng (§18.7)
Sau mỗi nhóm kết quả có ý nghĩa: chạy aggregator tương ứng (vd. `reports/p2/aggregate_p2.py`) → CI, effect size, failure cases, CPU-giờ → cập nhật Experiment/Findings/Hypothesis Registry + Claim–Evidence Matrix → tìm giải thích thay thế → thêm job phân biệt cơ chế / đổi priority. Báo cáo định kỳ: `python -m tools.experiment_orchestrator status <jobset>` (planned / submitted / queued / running / validated / failed, CPU-giờ đã validate, lỗi).
Agent không duy trì tiến trình nền qua phiên; khi phiên kết thúc: commit state + log, ghi job còn chạy/chờ và lệnh resume vào `RESEARCH_STATE.md`.
