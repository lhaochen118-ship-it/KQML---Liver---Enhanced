# Kaggle Execution Plan (V3.2 §18.1–18.2)

> v0.1 — 2026-12-09. Cách dự án dùng Kaggle CPU notebooks như một backend tính toán song song, điều phối tự động bởi `scripts/orchestration/orch.py`. **Không có token trong repo** — xem §3.

## 1. Sự thật đã kiểm chứng (2026-12-09)
| Mục | Giá trị | Nguồn |
|---|---|---|
| Kaggle CLI | `kaggle==2.2.5`, `kagglesdk==0.1.39` (biến môi trường `KAGGLE_API_TOKEN`) | `env/requirements-orchestration.txt` |
| Image Kaggle | Python 3.13.18; torch 2.11 + jax 0.11.1 cài sẵn ⇒ `import pennylane==0.42.3` lỗi (AttributeError từ jax) | SMOKE_KAGGLE a1 (`job_registry.jsonl`) |
| Khắc phục | `pip_uninstall: [jax, jaxlib]`, pin `torch==2.9.1+cpu` (extra index CPU), cài `env/requirements-pinned-py311.txt` phần lõi | SMOKE_KAGGLE a2 thành công |
| CPU/phiên | 4 core | `job_meta.json` |
| Song song/tài khoản | 5 phiên CPU chạy đồng thời đã quan sát trên 1 tài khoản (không vượt) | E012 sweep |
| Overhead | bootstrap (pip) ≈ 78 s; submit→collect với job ≈ 100 s compute ≈ 3.5 phút | registry |
| Tương đương số học | Kaggle py3.13/torch 2.9.1 vs local py3.11: AUROC trùng tới 1e-6, cùng best_epoch (5 fold) | E901 (D-016) |

## 2. Kiến trúc
1. **Manifest** (`configs/experiment_manifest.yaml`): experiment → matrix → job (deterministic `job_id` = hash(exp, unit)). Trường bắt buộc: `phase`, `hypotheses`, `command`, `collect`, `est_min_per_unit`.
2. **Bundle**: các file cần (`src/`, `env/`, `data/raw/ilpd.csv`, `scripts/orchestration/job_entry.py`, `bundle_extra`) nén tar.gz, base64 nhúng vào **một script kernel tự chứa** (`kernel_template.py`); sha256 + commit ghi lại. Không upload Kaggle Dataset ⇒ không lộ dữ liệu ngoài kernel private.
3. **Backend**: `local` (chạy cùng kernel script ở chế độ emulate, `KQML_EMULATE=1`) và `kaggle` (`kaggle kernels push/status/output`, kernel **private**, CPU, internet bật chỉ khi cần pip).
4. **Scheduler**: ưu tiên theo `priority`, gán slot (local `--local-slots`, mỗi tài khoản Kaggle ≤ `max_concurrent`), dependency, bounded retry; khoá file chống chạy trùng.
5. **Monitor/Collector**: poll trạng thái, tải output, đọc `job_meta.json`, phân loại lỗi, merge file `collect` vào repo (union theo dòng JSONL).
6. **Registry**: `experiments/job_registry.jsonl` append-only (submitted/running/finished/collected/failed/reset/cancelled) — commit vào repo để mọi phiên sau resume được.

## 3. Tài khoản & bảo mật
- Token **không bao giờ** nằm trong repo/notebook/log/commit/handoff. Lưu ở `/root/.config/kqml/kaggle_tokens.env` (chmod 600) dạng `KAGGLE_API_TOKEN__<ALIAS>=…`; mỗi subprocess nhận token qua env + `KAGGLE_CONFIG_DIR` riêng.
- Registry tài khoản: `configs/kaggle_accounts.local.yaml` (gitignored; mẫu `configs/kaggle_accounts.example.yaml`): alias, username, `authorized`, `max_concurrent`.
- **Chính sách (V3.2 §18.1 + điều khoản Kaggle)**: chỉ dùng tài khoản mà chủ sở hữu thật sự đồng ý đóng góp compute; không dùng nhiều tài khoản để lách quota. Hiện trạng (D-017): 16 tài khoản xác thực được; **chỉ 1 tài khoản (`nhatlong`) bật** cho đến khi người dùng xác nhận.
- Phiên mới: tạo lại file token từ nguồn người dùng cung cấp (không lấy từ repo) → `orch.py accounts` kiểm tra (read-only) → `experiments/kaggle_resources.json` (chỉ alias/username/trạng thái, không token).

## 4. Vận hành
```bash
VIRTUAL_ENV=.venv uv pip install -r env/requirements-orchestration.txt
.venv/bin/python scripts/orchestration/orch.py plan                 # xem job
.venv/bin/python scripts/orchestration/orch.py smoke --backend kaggle
.venv/bin/python scripts/orchestration/orch.py run --backend auto --local-slots 2 --exp <EXP> --max-hours 3
.venv/bin/python scripts/orchestration/orch.py status | report | retry <job> | cancel <job>
```
Quy tắc: commit trước khi submit Kaggle (bundle phải sạch, trừ `--allow-dirty` cho local); không sửa file nằm trong bundle khi sweep đang submit; sau sweep commit `experiments/job_registry.jsonl` + kết quả.

## 5. Giới hạn & rủi ro
| Rủi ro | Giảm thiểu |
|---|---|
| Image Kaggle thay đổi (Python/torch) | pin version trong manifest; E901-style check khi `env` trong `job_meta.json` đổi |
| Quota/tạm khoá tài khoản | lỗi lớp `quota` → backoff, chuyển slot về local; không xoay tài khoản để lách |
| Kernel treo/mất | `timeout_min` + lớp `lost` → retry |
| Lộ token | không log env; `.gitignore` các file `*.env`, `kaggle_accounts*.yaml` ngoài example |
| Kết quả trùng do retry | shard JSONL + union merge theo khoá (config, branch, repeat, fold) |
