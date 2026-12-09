# AGENTS.md — hướng dẫn cho mọi AI agent làm việc trong repo này

## Thứ tự đọc khi bắt đầu
1. `RESEARCH_STATE.md` (trạng thái mới nhất — nguồn chính thức; nếu mâu thuẫn với tài liệu khác, ưu tiên file này và ghi mâu thuẫn).
2. `docs/RESEARCH_MASTER_PLAN.md` (Phase/Step/Substep, gate).
3. `docs/DECISION_LOG.md` (vì sao trạng thái như hiện tại).
4. Registries liên quan Next Actions: `findings/`, `hypotheses/`, `experiments/EXPERIMENT_REGISTRY.md`, `claims/`.
5. Master Prompt hiện hành: `handoff/MASTER_PROMPT_V3.2.pdf` (bản text: `.txt`); bản gốc V3.1: `handoff/ORIGINAL_MASTER_PROMPT.pdf`.
6. Thực thi thí nghiệm: `docs/PARALLEL_EXPERIMENT_PROTOCOL.md`, `docs/KAGGLE_EXECUTION_PLAN.md`, `configs/execution.yaml`.

## Quy tắc bắt buộc
- **Không** sửa `original/` và `data/raw/` (chỉ đọc). Dữ liệu dẫn xuất → `data/processed/` qua script.
- **Không** tạo kết quả, citation, theorem, dataset giả. Citation chưa xác minh: `[UNVERIFIED]`.
- **Không** dùng test/confirmatory data để chọn bất cứ thứ gì. Preprocessing fit trong train fold.
- Mỗi thí nghiệm: `experiments/E{NNN}_{slug}/` với script, config, seed, log, results; đăng ký trong `EXPERIMENT_REGISTRY.md`.
- Sau mỗi Step quan trọng: cập nhật `RESEARCH_STATE.md`, registries, `DECISION_LOG.md`; commit `[Pn.k] mô tả`; push.
- Phân biệt: đã kiểm chứng / sơ bộ / giả thuyết / conjecture / chưa chạy. Không báo cáo việc chưa làm như đã xong.
- Master Plan v0.1 đã được duyệt (D-009); chỉ triển khai Phase theo plan và gate. Thay đổi lớn về mục tiêu/ngân sách → đề xuất cho người dùng.
- Khi người dùng yêu cầu chuyển giao → `docs/RESEARCH_HANDOFF_PROTOCOL.md`.
- Thí nghiệm mới chạy qua orchestrator: khai báo jobset `experiments/registry/jobsets/*.yaml` → `python -m tools.experiment_orchestrator run <jobset>`; script phải resume-safe; kết quả chỉ được dùng khi job `validated`. Resume sau khi phiên bị ngắt = chạy lại cùng lệnh.
- **Credential**: không bao giờ ghi token/API key vào repo, log, notebook, dataset, handoff, memory. Kaggle: đúng **một** tài khoản của người yêu cầu, qua biến môi trường/secret; không gộp nhiều tài khoản để né quota (D-017).

## Môi trường
```bash
uv venv -p 3.11 .venv
VIRTUAL_ENV=.venv uv pip install --extra-index-url https://download.pytorch.org/whl/cpu --index-strategy unsafe-best-match -r env/requirements-pinned-py311.txt
```
Chạy audit sơ bộ: `.venv/bin/python experiments/E000_preliminary_audit/preliminary_audit.py`.
Công cụ Kaggle (venv riêng, không lẫn môi trường nghiên cứu): `uv venv -p 3.11 .venv-tools && VIRTUAL_ENV=.venv-tools uv pip install kaggle==2.2.5 six pyyaml`.
Test orchestrator (offline): `.venv/bin/python -m tools.experiment_orchestrator.tests.test_orchestrator`.

## Ngôn ngữ tài liệu
Tiếng Việt, giữ nguyên thuật ngữ kỹ thuật tiếng Anh (như Master Prompt).
