# AGENTS.md — hướng dẫn cho mọi AI agent làm việc trong repo này

## Thứ tự đọc khi bắt đầu
1. `RESEARCH_STATE.md` (trạng thái mới nhất — nguồn chính thức; nếu mâu thuẫn với tài liệu khác, ưu tiên file này và ghi mâu thuẫn).
2. `docs/RESEARCH_MASTER_PLAN.md` (Phase/Step/Substep, gate).
3. `docs/DECISION_LOG.md` (vì sao trạng thái như hiện tại).
4. Registries liên quan Next Actions: `findings/`, `hypotheses/`, `experiments/EXPERIMENT_REGISTRY.md`, `claims/`.
5. Master Prompt gốc: `handoff/ORIGINAL_MASTER_PROMPT.pdf` (bản text: `.txt`) — hiện là **V3.2**; V3.1 ở `handoff/history/`, khác biệt ở `handoff/PROMPT_CHANGES_V3.1_to_V3.2.md`.
6. Thực thi song song: `docs/PARALLEL_EXPERIMENT_PLAN.md`, `docs/KAGGLE_EXECUTION_PLAN.md`, `scripts/orchestration/README.md`; trạng thái job: `.venv/bin/python scripts/orchestration/orch.py status`.

## Quy tắc bắt buộc
- **Không** sửa `original/` và `data/raw/` (chỉ đọc). Dữ liệu dẫn xuất → `data/processed/` qua script.
- **Không** tạo kết quả, citation, theorem, dataset giả. Citation chưa xác minh: `[UNVERIFIED]`.
- **Không** dùng test/confirmatory data để chọn bất cứ thứ gì. Preprocessing fit trong train fold.
- Mỗi thí nghiệm: `experiments/E{NNN}_{slug}/` với script, config, seed, log, results; đăng ký trong `EXPERIMENT_REGISTRY.md`.
- Sau mỗi Step quan trọng: cập nhật `RESEARCH_STATE.md`, registries, `DECISION_LOG.md`; commit `[Pn.k] mô tả`; push.
- Phân biệt: đã kiểm chứng / sơ bộ / giả thuyết / conjecture / chưa chạy. Không báo cáo việc chưa làm như đã xong.
- Master Plan v0.1 đã được duyệt (D-009), cập nhật v0.2 theo V3.2 (D-014). Agent tự thực thi Phase/Step tiếp theo theo plan và gate (V3.2 §2.1); chỉ hỏi người dùng khi thiếu quyền/token/dữ liệu/tài nguyên, hoặc khi đổi mục tiêu cốt lõi / đảo một quyết định do người dùng đưa ra.
- Lưới thí nghiệm chạy qua orchestrator (manifest + `experiments/job_registry.jsonl`); commit trước khi submit Kaggle; không sửa file thuộc bundle khi sweep đang submit.
- **Token Kaggle không bao giờ vào repo/log/commit/handoff** (chỉ ở `/root/.config/kqml/kaggle_tokens.env`, chmod 600). Chỉ dùng tài khoản có `authorized: true`; không dùng nhiều tài khoản để lách quota (D-017).
- Agent con: phạm vi file riêng, không chạy git; phiên chính tích hợp + commit (≤ 3 agent song song, D-018).
- Khi người dùng yêu cầu chuyển giao → `docs/RESEARCH_HANDOFF_PROTOCOL.md`.

## Môi trường
```bash
uv venv -p 3.11 .venv
VIRTUAL_ENV=.venv uv pip install --extra-index-url https://download.pytorch.org/whl/cpu --index-strategy unsafe-best-match -r env/requirements-pinned-py311.txt
```
Chạy audit sơ bộ: `.venv/bin/python experiments/E000_preliminary_audit/preliminary_audit.py`.
Orchestrator: `VIRTUAL_ENV=.venv uv pip install -r env/requirements-orchestration.txt`.

## Ngôn ngữ tài liệu
Tiếng Việt, giữ nguyên thuật ngữ kỹ thuật tiếng Anh (như Master Prompt).
