# scripts/orchestration — orchestrator thí nghiệm song song (local + Kaggle CPU)

Thiết kế & chính sách: `docs/KAGGLE_EXECUTION_PLAN.md`, `docs/PARALLEL_EXPERIMENT_PLAN.md`, Decision Log D-015..D-017.

| File | Vai trò |
|---|---|
| `orch.py` | CLI: `plan`, `status`, `run`, `smoke`, `retry`, `cancel`, `report`, `accounts`. Planner (manifest → job), generator (kernel), scheduler, monitor, collector, merge, failure classification, resume (replay registry) |
| `kernel_template.py` | script kernel tự chứa: giải nén bundle (kiểm sha256), gỡ/cài pip, gọi `job_entry.py`, ghi `bootstrap.json`; luôn exit 0 (trạng thái thật nằm trong `job_meta.json`) |
| `job_entry.py` | chạy các unit của job (thay `{cpu}`, `VAR=value` → env, `python` → `sys.executable`), log từng unit, gom file theo `collect`, ghi `job_meta.json` |

Trạng thái và dữ liệu:
- `configs/experiment_manifest.yaml` — khai báo experiment (`phase`, `hypotheses`, `priority`, `command`, `matrix`, `collect`, `pip`, `pip_uninstall`, `est_min_per_unit`, `timeout_min`, `max_attempts`, `enabled`).
- `experiments/job_registry.jsonl` — sự kiện append-only (commit vào repo). Trạng thái job = replay toàn bộ sự kiện.
- `experiments/kaggle_resources.json` — kết quả `orch.py accounts` (alias + trạng thái, **không token**).
- `reports/compute_utilization.md` — `orch.py report`.
- `.orch/` (gitignored) — thư mục làm việc: kernel đã sinh, output tải về, lock.

Vòng đời job: `pending → submitted → running → finished → collected` (hoặc `failed{class}` → retry nếu class ∈ {api, quota, lost, dependency, infra} và còn lượt). `retry <job>` ghi sự kiện `reset` để chạy lại thủ công sau khi sửa lỗi `code`.

Token Kaggle: chỉ đọc từ `/root/.config/kqml/kaggle_tokens.env` (`KAGGLE_API_TOKEN__<ALIAS>=...`, chmod 600) hoặc env; tài khoản khai báo trong `configs/kaggle_accounts.local.yaml` (gitignored). Không bao giờ ghi token vào repo/log.

Kiểm thử: `orch.py smoke` (local, E900) và `orch.py smoke --backend kaggle` (SMOKE_KAGGLE); kiểm tra tương đương backend: E901.
