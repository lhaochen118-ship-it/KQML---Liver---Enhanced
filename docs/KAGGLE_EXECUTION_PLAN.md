# Kaggle Execution Plan (Master Prompt V3.2 §18.2, §18.8)

| | |
|---|---|
| Phiên bản | v0.1 — 2026-12-09 — **đề xuất, chờ duyệt cùng Master Plan v0.2 (D-016)** |
| Trạng thái executor Kaggle | **TẮT** (`configs/execution.yaml: executors.kaggle.enabled: false`) |
| Công cụ | `tools/experiment_orchestrator/` (KaggleExecutor), Kaggle CLI chính thức 2.2.5 / kagglesdk 0.1.39 trong `.venv-tools/` |
| Tài liệu chính thức cần đối chiếu khi bật | https://www.kaggle.com/docs/api · https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels.md · https://www.kaggle.com/terms |

## 1. Tài nguyên: đã xác minh vs giả định
| Mục | Giá trị | Trạng thái |
|---|---|---|
| Mạng container → `api.kaggle.com`, `www.kaggle.com`, `storage.googleapis.com` | HTTP trả về từ chính server (404/400 không xác thực), không bị proxy chặn | **đã xác minh** 2026-12-09 |
| Kaggle CLI | 2.2.5, lệnh `kernels push/status/output/logs`, `datasets create/version`; trạng thái kernel: QUEUED, RUNNING, COMPLETE, ERROR, CANCEL_REQUESTED, CANCEL_ACKNOWLEDGED, NEW_SCRIPT (enum `KernelWorkerStatus` trong kagglesdk) | **đã xác minh** (đọc mã nguồn CLI đã cài) |
| Cơ chế xác thực CLI | ưu tiên `KAGGLE_API_TOKEN` (Bearer, có bước introspect token), rồi `KAGGLE_USERNAME`+`KAGGLE_KEY` (Basic), rồi `~/.kaggle/` | **đã xác minh** (mã nguồn) |
| Số CPU Commit Sessions đồng thời / tài khoản | 5 (thông tin người dùng) | **giả định lập kế hoạch**, chưa xác minh |
| CPU/RAM mỗi phiên, thời lượng tối đa, giới hạn API | (thường được nêu: 4 vCPU, 12 h/phiên) | **[UNVERIFIED]** — đo bằng smoke job khi bật |
| Credential hợp lệ cho đúng 1 tài khoản của người yêu cầu | — | **chưa có** (blocker B-K1) |

## 2. Chính sách tài khoản (bắt buộc)
- **Một tài khoản duy nhất**, thuộc chính người yêu cầu, được họ cho phép dùng cho dự án. `executors.kaggle.owner` là một chuỗi; cấu hình dạng danh sách bị orchestrator từ chối (có test).
- **Không gộp nhiều tài khoản** để tăng concurrency, không chuyển job sang tài khoản khác khi bị giới hạn (V3.2 §18.2; điều khoản Kaggle). Ngày 2026-12-09 người dùng gửi token của 16 tài khoản trong chat → **không dùng** (D-017); khuyến nghị thu hồi toàn bộ vì đã lộ dạng văn bản.
- Credential chỉ qua kênh bí mật: biến môi trường do secret store của môi trường agent tiêm vào, hoặc proxy tiêm header. Không ghi vào repo, log, notebook, dataset, ZIP handoff, paper. Orchestrator chỉ kiểm tra *có mặt* nguồn credential, không bao giờ đọc/in giá trị.
- Nếu dùng proxy tiêm credential: với token Bearer (`KGAT_…`), CLI gửi token trong body để introspect nên token giả sẽ bị từ chối → dùng đường legacy `KAGGLE_USERNAME=<owner>` + `KAGGLE_KEY=<giá trị giả>` để CLI gửi header `Authorization`, proxy thay header. Cần kiểm chứng trong preflight (§5); nếu không được → dùng biến môi trường bí mật của môi trường agent.

## 3. Dữ liệu gửi lên Kaggle
- Bundle = dataset **private** `<owner>/kqml-liver-orch-bundle`: `src/`, `experiments/` (không kèm output `*.jsonl`, log), `tools/`, `env/`, `data/raw/` (ILPD — dữ liệu công khai UCI, đã khử định danh; license cần xác minh lại ở P4.1) + `BUNDLE_MANIFEST.json` (commit + sha256 từng file).
- Chỉ bundle từ **cây git sạch** (orchestrator từ chối nếu dirty); kernel từ chối chạy nếu commit bundle ≠ commit của job (`BUNDLE_MISMATCH`).
- Dataset khác (P4): chỉ tải lên nếu license cho phép phân phối lại dưới dạng private; **không** tải dữ liệu bệnh nhân nhạy cảm/chưa được phép.

## 4. Concurrency & throughput
- Giới hạn: `slots = min(5, verified_quota) − số phiên của orchestrator đang hoạt động`; khi quota **chưa xác minh**: 1. Tăng dần 1→2→…→5 sau mỗi lần dispatch thành công; khi bị từ chối (thông điệp concurrency/quota/429) → job quay lại queue (không tính lỗi), executor cooldown 15 phút, `verified_quota` = số phiên đang chạy lúc bị từ chối. Phiên người dùng tự mở trên cùng tài khoản làm giảm sức chứa — orchestrator không thấy được, chỉ phản ứng qua từ chối.
- Chi phí đo trên container này (1 lõi/job): KQML C00 27 s/fold; KAN+Fourier link 8 s/fold; KAN-only 8 s/fold; baseline nested CV ≈ 132 s/fold cho cả 9 mô hình (EBM 83 s).
- Ước lượng (giả định 4 vCPU/phiên, 3–5 phút overhead khởi động + pip): local 3 slot ≈ 400 fold-KQML/giờ; 1 tài khoản × 5 phiên × 4 tiến trình ≈ 20 worker ≈ 2 600 fold-KQML/giờ (≈ 6–7× local) khi job đủ dài (≥ 20–30 phút) để khấu hao overhead. Cỡ job khuyến nghị: 20–120 phút CPU, chia theo (config × branch × nhóm repeat) hoặc (dataset × method × seed-block).

## 5. Preflight (bắt buộc trước khi bật)
1. `python -m tools.experiment_orchestrator preflight --kaggle`: CLI version, owner, nguồn credential có mặt, gọi `kernels list --mine` thành công.
2. Smoke job (`tools/experiment_orchestrator/smoke/toy_job.py`) qua toàn bộ chu trình: bundle → push → QUEUED/RUNNING → COMPLETE → output → kiểm tra job-id/commit/sha256/schema → validated. Ghi nhận CPU/RAM/phiên thực tế từ log kernel vào bảng §1.
3. Một job thật nhỏ (1 config × 5 fold) so khớp kết quả với chạy local cùng seed (sai khác do môi trường Kaggle được ghi lại; nếu > 1e-6 trên AUROC → điều tra trước khi dùng cho so sánh).
4. Ramp concurrency như §4; ghi `verified_quota`.

## 6. Ngân sách & điều kiện mở rộng
- Không chi phí tiền; tiêu tốn quota miễn phí của 1 tài khoản. Ngân sách CPU theo `RESEARCH_RESOURCE_PLAN.md` (Stage I–IV) không đổi; Kaggle chỉ rút ngắn thời gian thực.
- Bật executor khi đủ: (a) người dùng duyệt Master Plan v0.2 (D-016); (b) credential hợp lệ của đúng 1 tài khoản qua kênh bí mật + xác nhận việc dùng phù hợp điều khoản Kaggle; (c) preflight §5 đạt.
- Đề xuất GPU/quantum hardware: ngoài phạm vi (D-011 simulator only); nếu workload vượt CPU (vd. > 16 qubit statevector) → đề xuất riêng, không giả định có sẵn.

## 7. Blockers
| ID | Blocker | Cách gỡ |
|---|---|---|
| B-K1 | Chưa có credential hợp lệ cho 1 tài khoản của người yêu cầu qua kênh bí mật | người dùng chọn 1 tài khoản của mình, tạo token mới, cung cấp qua secret của môi trường agent (không dán vào chat) |
| B-K2 | Kế hoạch v0.2 (orchestration) chưa duyệt | người dùng duyệt D-016 |
