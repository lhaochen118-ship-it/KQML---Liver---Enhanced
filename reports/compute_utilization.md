# Compute utilization (tự sinh bởi `scripts/orchestration/orch.py report`; không sửa tay)

Cập nhật: 2026-12-09T11:52:12Z · nguồn: `experiments/job_registry.jsonl`

| Backend | Account (alias) | Runs | OK | Failed | Units | Unit CPU-h* | Mean queue wait (s) | Failure classes |
|---|---|---|---|---|---|---|---|---|
| kaggle | nhatlong | 15 | 8 | 2 | 10 | 0.20 | 38 | {'code': 2} |
| local | - | 7 | 5 | 0 | 5 | 0.13 | 40 | - |

Wall-clock span (submit đầu → collect cuối): 0.29 h; units hoàn thành: 15; throughput: 51.5 units/h

*Unit CPU-h = tổng thời gian chạy của các unit × (CPU mỗi job = 1 với local; Kaggle: 4 lõi/phiên) — là wall-time của unit, chưa nhân số lõi.

## Trạng thái theo experiment

| Experiment | done | active | pending | attention | cancelled |
|---|---|---|---|---|---|
| E011_C00_resume | 1 | 0 | 0 | 0 | 0 |
| E012_2branch | 9 | 1 | 0 | 0 | 0 |
| E012_1branch | 0 | 6 | 34 | 0 | 0 |
