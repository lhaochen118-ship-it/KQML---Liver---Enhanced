# Compute utilization (tự sinh bởi `scripts/orchestration/orch.py report`; không sửa tay)

Cập nhật: 2026-12-09T12:23:11Z · nguồn: `experiments/job_registry.jsonl`

> **Lỗi thời:** bảng dưới chỉ phản ánh P2. Tổng tới 2026-12-10 (đếm lại từ `job_registry.jsonl`, phụ lục chuyển giao mục F.6): Kaggle 748 run (746 OK), 2468 unit, ≈ 124 unit-giờ, 16 tài khoản; local 21 run. Chạy lại `orch.py report` để sinh bảng mới.

| Backend | Account (alias) | Runs | OK | Failed | Units | Unit CPU-h* | Mean queue wait (s) | Failure classes |
|---|---|---|---|---|---|---|---|---|
| kaggle | nhatlong | 39 | 36 | 3 | 38 | 1.63 | 39 | {'code': 3} |
| local | - | 20 | 18 | 2 | 18 | 0.94 | 40 | {'lost': 2} |

Wall-clock span (submit đầu → collect cuối): 0.81 h; units hoàn thành: 56; throughput: 68.8 units/h

*Unit CPU-h = tổng thời gian chạy của các unit × (CPU mỗi job = 1 với local; Kaggle: 4 lõi/phiên) — là wall-time của unit, chưa nhân số lõi.

## Trạng thái theo experiment

| Experiment | done | active | pending | attention | cancelled |
|---|---|---|---|---|---|
| E011_C00_resume | 1 | 0 | 0 | 0 | 0 |
| E012_2branch | 10 | 0 | 0 | 0 | 0 |
| E012_1branch | 40 | 0 | 0 | 0 | 0 |
