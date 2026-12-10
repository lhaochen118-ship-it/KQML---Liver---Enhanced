# Prompt tiếp tục (dán vào phiên mới)

> Bạn tiếp tục dự án nghiên cứu KQML-Liver trên branch `claude/happy-thompson-819fjn`, theo Master Prompt **V3.2** (`handoff/ORIGINAL_MASTER_PROMPT.pdf` / `.txt`) và `AGENTS.md`.
>
> 1. Đọc theo thứ tự: `handoff/README_CHUYEN_GIAO.md` (tổng hợp đầy đủ: findings dương/âm, thí nghiệm, hypotheses, suy luận, hướng phát triển), `handoff/EXECUTIVE_SUMMARY.md`, `handoff/PHU_LUC_DAY_DU.md` (phụ lục đầy đủ; mục M: mâu thuẫn tài liệu; mục O: nhánh `main` phân kỳ với ID trùng khác nghĩa — không merge thẳng; lưu ý PREREG v1.0 §0/§2 đã bị addendum A1/A2 thay), `RESEARCH_STATE.md`, `docs/RESEARCH_MASTER_PLAN.md`, `docs/DECISION_LOG.md` (mới nhất D-035), `methods/P8_METHOD_PORTFOLIO.md`, `reports/G2_GATE_REVIEW.md`.
> 2. Trạng thái: G2 = β (D-034). P8 vòng 1 (E050) xong — **không ứng viên nào qua sàng lọc** (F-015, D-035). Không còn job Kaggle nào chạy.
> 3. Việc đầu tiên: quyết định **P8 vòng 2 (tối đa một lần, khai báo trước) hay chuyển γ**, ghi D-036. Khuyến nghị của phiên trước: γ, kèm vòng 2 nhỏ chỉ khi có giả thuyết cụ thể (xem `handoff/README_CHUYEN_GIAO.md` §8, §11).
> 4. Giữ nguyên: drop18 là dữ liệu chính (D-024), chỉ dataset uy tín (D-028/D-029), vùng confirmatory (DS-04, DS-14, DS-16, synthetic 1000–1019) **khoá tới G3**, preregistration `docs/PREREGISTRATION.md` v1.0 + A1–A4.
> 5. Kaggle: tôi sẽ cung cấp lại token. Chỉ ghi token vào `/root/.config/kqml/kaggle_tokens.env` (chmod 600, dạng `KAGGLE_API_TOKEN__<ALIAS>=…`) và alias vào `configs/kaggle_accounts.local.yaml` (gitignored; mẫu `configs/kaggle_accounts.example.yaml`). Không bao giờ đưa token vào repo/log/commit. Kiểm tra bằng `.venv/bin/python scripts/orchestration/orch.py status`.
> 6. Môi trường: xem `AGENTS.md` (uv venv py3.11 + `env/requirements-pinned-py311.txt` + `env/requirements-orchestration.txt`).
> 7. Tối đa 3 agent song song; commit `[Pn.k] mô tả` và push lên `claude/happy-thompson-819fjn` sau mỗi Step quan trọng.

## Ghi chú cho agent
- Số liệu E050 đầy đủ: `experiments/E050_p8_screening/summary.md` (tự sinh bởi `aggregate.py`, không sửa tay).
- Background job bị giới hạn ~2 giờ: chạy `orch.py run ... --max-hours 1.9`, rồi chạy lại `orch.py run` để thu kết quả (job trên Kaggle vẫn chạy tiếp).
- Job EBM là đuôi dài của lưới: chia nhỏ unit EBM.
