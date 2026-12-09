# Research Handoff Protocol (mục 21)

## 1. Khi nào
Khi người dùng nói: "Tạo tài liệu chuyển giao", "Tôi muốn đổi khung chat", "Đóng gói toàn bộ tiến độ nghiên cứu", "Gửi lại file ZIP phiên bản mới nhất", "Chuẩn bị tài liệu cho Agent tiếp theo", "Tổng hợp toàn bộ research findings", "Tạo bản handoff mới nhất" → tạo **Cumulative Research Handoff** từ Phase đầu đến hiện tại. Không chuyển Phase mới khi nhiệm vụ chỉ là handoff.

## 2. Nguyên tắc
Tích luỹ (không chỉ phase gần nhất); không mất findings cũ; không xoá hypothesis bị bác bỏ/phương pháp thất bại; phân biệt lịch sử vs trạng thái mới nhất; mỗi handoff dùng độc lập.

## 3. Cấu trúc gói (mục 21.4) — tạo bằng script ở P0.4.2/P2 (`handoff/build_handoff.py`, chưa viết)
```
KQML-Liver-Enhanced-Handoff/
├── README_CHUYEN_GIAO.md   ├── PROMPT_TIEP_TUC.md     ├── ORIGINAL_MASTER_PROMPT.md
├── HANDOFF_MANIFEST.json   ├── CHANGELOG.md           ├── RESEARCH_STATE.md
├── EXECUTIVE_SUMMARY.md    ├── 00_project_context/ … 23_paper/
```
Ánh xạ nguồn trong repo: 00←handoff/+README; 01←original/+reports/PRELIMINARY_AUDIT; 02←docs/(+strategies); 03←literature/; 04←research_gaps/; 05←research_questions/; 06←ideas/; 07←hypotheses/; 08←theory/; 09←datasets/+data manifest; 10←benchmarks/; 11←methods/; 12←experiments/; 13←results/; 14←findings/; 15←negative_results/; 16–17←claims/; 18←docs/DECISION_LOG.md; 19←reports/; 20←src/+configs/+env/; 21←RESEARCH_STATE.md; 22←next actions; 23←paper/. Thư mục không có nội dung → không tạo (không tài liệu rỗng/giả).

## 4. Quy tắc đóng gói (16 bước mục 21.6)
Kiểm tra repo → đọc handoff trước → thu thập output mới → đồng bộ KB → cập nhật findings/hypotheses/results/decisions → kiểm tra nhất quán → cập nhật Master Plan nếu đổi → cập nhật RESEARCH_STATE, README_CHUYEN_GIAO, viết lại PROMPT_TIEP_TUC theo trạng thái thật → Next Action Plan → kiểm tra truy xuất kết quả → kiểm tra thiếu sót → ZIP → kiểm tra giải nén/toàn vẹn → gửi ZIP + prompt.
Tên: `KQML_Liver_Enhanced_Handoff_Phase{XX}[_Iteration{YY}]_V{X.Y}.zip`.
Dữ liệu/weights lớn hoặc không được phân phối → manifest + checksum + hướng dẫn khôi phục. Không đưa credentials/tokens/dữ liệu nhạy cảm.

## 5. Kiểm tra chất lượng (mục 21.7)
Đặt mình vào vị trí agent mới không có lịch sử chat: hiểu mục tiêu, tiến trình, đã kiểm chứng/chưa, cơ sở quyết định? biết phương pháp nào thất bại và vì sao, truy xuất kết quả, trạng thái code? biết việc tiếp theo, tiếp tục mà không hỏi lại? Nếu không → bổ sung.

## 6. Tiếp nhận (agent mới, mục 21.9)
Giải nén + kiểm tra → README_CHUYEN_GIAO → RESEARCH_STATE → EXECUTIVE_SUMMARY → ORIGINAL_MASTER_PROMPT → Master Plan + chiến lược → findings/hypotheses/methods/results → decision history → repo + git commit → Next Action Plan → xác định điểm dừng → kiểm tra mâu thuẫn/thiếu sót → tiếp tục. Không làm lại việc đã xong trừ khi có lý do (ghi lý do).

## 7. Trong repo (không cần ZIP)
Agent mới trong cùng repo: đọc `AGENTS.md` → `RESEARCH_STATE.md` → `docs/RESEARCH_MASTER_PLAN.md` → `docs/DECISION_LOG.md` → registries liên quan tới Next Actions.

## 8. Thực thi song song & tài khoản (V3.2 §18, §21)
- Gói handoff/agent mới phải có: `configs/experiment_manifest.yaml`, `experiments/job_registry.jsonl` (trạng thái job), `experiments/kaggle_resources.json`, `reports/compute_utilization.md`, `docs/KAGGLE_EXECUTION_PLAN.md`, `docs/PARALLEL_EXPERIMENT_PLAN.md`.
- **Không** đóng gói token. Ghi: danh sách alias tài khoản được phép (`authorized`), cách nạp token (`/root/.config/kqml/kaggle_tokens.env`, dạng `KAGGLE_API_TOKEN__<ALIAS>=…`, chmod 600; nguồn: người dùng cung cấp lại), tệp mẫu `configs/kaggle_accounts.example.yaml`.
- Tiếp nhận: cài `env/requirements-orchestration.txt` → nạp token → `orch.py accounts` → `orch.py status` (job đang chạy trên Kaggle vẫn thu được bằng `orch.py run`, vì slug/tài khoản nằm trong registry) → tiếp tục theo `PARALLEL_EXPERIMENT_PLAN.md` §3.
- Agent con: mỗi agent có phạm vi file riêng, không chạy git; phiên chính tích hợp và commit (D-018).
