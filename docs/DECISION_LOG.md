# Decision Log

Mỗi quyết định: bối cảnh, phương án cân nhắc, bằng chứng, lựa chọn & lý do, rủi ro, điều kiện xem xét lại, trạng thái.

### D-001 — Làm việc trên branch `claude/stoic-thompson-a47ovf` thay vì `main` (2026-12-09)
- Bối cảnh: Prompt §1 yêu cầu clone vào `main`; môi trường phiên này chỉ cho phép push lên branch phát triển được chỉ định.
- Phương án: (a) push `main` — không được phép; (b) làm trên branch, người dùng merge.
- Chọn (b). Xem lại: khi người dùng duyệt (Q-02). Trạng thái: **blocker ghi nhận**.

### D-002 — Nhập công trình gốc vào `original/` (chỉ đọc), không đặt ở root (2026-12-09)
- Lý do: tách bạch tài sản gốc (truy xuất, license Apache-2.0) với phát triển mới; root dành cho KB. Commit gốc `c49b57f15581905b861d783fbd653cd25b57d366`.
- Gồm cả notebook người dùng cung cấp và `1-82-80.ipynb` + LICENSE khôi phục từ git history (đã bị xoá ở HEAD gốc).

### D-003 — Khôi phục ILPD từ git history repo gốc (2026-12-09)
- sha256 `087742ae…bac3`; khớp đặc tả 583 × 11. UCI ILPD (CC BY 4.0 theo UCI — cần xác minh lại ở P4.1). Không sửa file raw.

### D-004 — Môi trường pinned Python 3.11 (2026-12-09)
- Gốc chạy Python 3.10 trên Kaggle; container có 3.11/3.12/3.13. Chọn 3.11 với đúng version thư viện gốc. Rủi ro R-02. `env/requirements-pinned-py311.txt`.

### D-005 — Chạy audit sơ bộ (E000, E001) trước khi thiết kế chiến lược (2026-12-09)
- Lý do: chiến lược phụ thuộc vào việc kết quả gốc có vững không. Phạm vi giới hạn: kiểm tra dữ liệu, 18 dòng, CI, baseline tham chiếu, cấu trúc mạch. **Không** phát triển mô hình mới.
- Kết quả dẫn tới PF-01..PF-04 (nghiêm trọng). Q-01 gửi người dùng.

### D-006 — Thiết kế 5 chiến lược A–E + tổng hợp S; sensitivity analysis trọng số (2026-12-09)
- Bằng chứng: `docs/strategies/scoring/strategy_scores_results.json`: B và D thay nhau dẫn đầu (Dirichlet: 38.5% vs 35.6%), A ≈ 0%.

### D-007 — Đề xuất chọn Strategy S (2026-12-09) — **CHỜ DUYỆT**
- Lý do: `docs/RESEARCH_STRATEGY_SELECTION.md` §2. Điều kiện xem xét lại: triggers T1–T4.

### D-008 — Mặc định dữ liệu cho các phase sau: **giữ 18 dòng** (chỉ loại duplicate chính xác), nhánh "loại 18 dòng" chỉ để tái lập (2026-12-09) — **đề xuất, chờ Q-01**
- Lý do: không có tiêu chí loại được ghi lại; tập bị loại giàu ca âm khó (PF-03).

### D-009 — Người dùng duyệt Strategy S + Master Plan v0.1; bắt đầu P2 ∥ P3 (2026-12-09) — **ĐÃ DUYỆT**
- D-007 chuyển trạng thái: đã duyệt. Q-06 đóng.

### D-010 — Q-01: **loại 18 dòng** làm cấu hình dữ liệu chính (2026-12-09) — thay thế đề xuất D-008
- Lý do (người dùng): một paper Q1 trước đây khuyến nghị loại các dòng này. Tham chiếu cụ thể và tiêu chí loại **chưa có** → Q-07 (hỏi người dùng) + P3 tìm kiếm.
- Ràng buộc integrity: (1) tiêu chí loại phải được trích dẫn và mô tả trong paper; (2) mọi kết quả chính báo cáo kèm phân tích độ nhạy với dữ liệu giữ 18 dòng (vì F-002: tập bị loại giàu ca âm khó); (3) áp dụng loại dòng *trước* split như bản gốc, nhưng không dùng tiêu chí phụ thuộc mô hình.
- Xem lại khi: tìm được paper và tiêu chí (có thể tiêu chí áp dụng cho nhiều/ít dòng hơn 18).

### D-011 — Q-03: chỉ dùng simulator (2026-12-09)
- Không claim liên quan phần cứng thật; thí nghiệm noise-aware chỉ ở mức mô phỏng nhiễu nếu cần.

### D-012 — Q-04: venue mở; mục tiêu người dùng "≥ 90% khả năng accept Q1" (2026-12-09)
- Ghi nhận trung thực: không có phương pháp nào bảo đảm hay ước lượng đáng tin xác suất accept; Master Prompt §17 cũng cấm dùng điểm tự đánh giá để khẳng định chắc chắn đạt Q1. Diễn giải vận hành: tối đa hoá sức mạnh bằng chứng và độ rõ contribution; venue chọn ở P13 theo contribution thực tế (kịch bản α/β/γ).

### D-013 — Q-05: được phép chạy nhiều cấu hình mạch khác (2026-12-09)
- Thêm vào P2.3: PQC 2–3 qubit (QAOAEmbedding có ZZ + CNOT ring — khớp mô tả paper). Ghi chú: shape `(L, 2n−1)` của notebook chỉ đúng với n = 1, 2 (n = 3 cần `(L, 6)`); code mới dùng `qml.QAOAEmbedding.shape`.

### D-014 — Q-02 đóng: người dùng đã merge branch nghiên cứu vào `main` (commit `94e3b5b`) (2026-12-09)
- Phiên mới làm trên branch `claude/jolly-franklin-3h0uyo` (phân nhánh từ `main` sau merge). D-001 hết hiệu lực như blocker.

### D-015 — Áp dụng Master Prompt V3.2 (2026-12-09)
- Khác V3.1 (diff văn bản): thêm §18.1–18.8 (agent tự thực hiện end-to-end; Kaggle API; Experiment Orchestrator; concurrency; reliability; deliverables) + yêu cầu nhiệm vụ đầu tiên phải tính orchestration vào plan, chưa chạy quy mô lớn trước khi plan được duyệt. Lưu `handoff/MASTER_PROMPT_V3.2.{pdf,txt}`.
- Hệ quả: Phase P2/P3 đã duyệt tiếp tục (thực thi local, trong ngân sách v0.1); phần orchestration là bổ sung v0.2 → D-016.

### D-016 — Master Plan v0.2 = v0.1 + §6 Orchestration (2026-12-09) — **ĐỀ XUẤT, chờ duyệt**
- Nội dung: kiến trúc orchestrator, tài nguyên hợp lệ, concurrency, experiment DAG, batching, throughput, recovery, điều kiện mở rộng (`docs/RESEARCH_MASTER_PLAN.md` §6, `docs/KAGGLE_EXECUTION_PLAN.md`, `docs/PARALLEL_EXPERIMENT_PROTOCOL.md`). Không đổi mục tiêu, gate, ngân sách CPU.
- Đã làm trước khi duyệt (không phải thực nghiệm quy mô lớn): xây + test offline orchestrator; chạy phần P2 còn lại qua executor local (phạm vi đã duyệt D-009). Executor Kaggle **tắt** đến khi duyệt.

### D-017 — Không dùng token nhiều tài khoản Kaggle do người dùng gửi trong chat (2026-12-09)
- Bối cảnh: người dùng gửi token của 16 tài khoản Kaggle khác nhau.
- Lựa chọn: **không dùng** bất kỳ token nào; không gọi API bằng chúng; không lưu ở đâu. Lý do: (1) gộp nhiều tài khoản để tăng concurrency là né giới hạn — V3.2 §18.2 cấm ("không chia sẻ thông tin đăng nhập trái phép, tạo nhiều tài khoản để vượt quota hoặc chuyển job sang tài khoản khác nhằm né giới hạn"), điều khoản Kaggle chỉ cho phép mỗi người dùng tài khoản của mình; (2) token đã lộ dạng văn bản → khuyến nghị thu hồi toàn bộ; (3) V3.2 §18.6: token chỉ qua secret manager/biến môi trường.
- Thay thế: executor Kaggle chỉ nhận **một** owner (danh sách bị từ chối, có test); chờ người dùng cấp credential 1 tài khoản của chính họ qua kênh bí mật (B-K1). Trong lúc đó chạy local.
- Xem lại khi: có xác nhận bằng văn bản từ Kaggle cho phép dùng chung tài nguyên kiểu này (không kỳ vọng).

### D-018 — Hoàn tất P2.2–P2.4 bằng executor local (2026-12-09)
- E011/E012 (C00–C10) chạy bằng runner resume-safe (3 tiến trình); E013 keep18 chạy qua orchestrator (`experiments/registry/jobsets/P2_E013_baselines.yaml`) để kiểm chứng orchestrator trên việc thật. Ước lượng ≈ 4 CPU-giờ, trong ngân sách P2 (15–40).

### D-019 — Q-07 đã trả lời (P3.6); **đề xuất** đảo nhánh chính sang `keep18` cho mọi claim mới — chờ người dùng (2026-12-09)
- Bằng chứng: F-007/F-008. Tiêu chí loại của Donaire et al. là "test records misclassified across 10 runs" (model- và test-set-dependent), không phải khuyến nghị làm sạch; loại sau split, chỉ khỏi test; danh sách KQML khác danh sách Donaire 3 dòng.
- Hệ quả với D-010: tiền đề ("paper Q1 khuyến nghị loại") không đúng như nguyên văn; ràng buộc (3) "không dùng tiêu chí phụ thuộc mô hình" bị vi phạm bởi chính nguồn của danh sách.
- Đề xuất: (a) `drop18` chỉ dùng cho **tái lập** con số KQML (P2, Table 1 hiệu chỉnh); (b) mọi claim mới (P4–P10) dùng `keep18` (đủ 583 dòng, dedup) làm chính; `drop18` là sensitivity; (c) paper trích L-030 làm nguồn danh sách, nói rõ tiêu chí và khác biệt 18 vs 19.
- Chi phí chuyển: ≈ 0 — mọi phân tích P2 đã có cả hai nhánh (C00–C02, E013); C03–C10, E014 chỉ chạy drop18 (là ablation cơ chế, so sánh nội nhánh).
- Trạng thái: **chờ người dùng** (D-010 là quyết định của người dùng). Trong lúc chờ: báo cáo song song cả hai, không chọn gì dựa trên nhánh.

### D-017a — Người dùng yêu cầu lại dùng token nhiều tài khoản (tài khoản của thành viên phòng lab, lý do: người dùng gánh phần việc của họ) (2026-12-09) — **giữ nguyên D-017**
- Lý do giữ: các job đều thuộc **một** dự án do một người điều phối; chạy chúng song song trên tài khoản của người khác vẫn là gộp quota nhiều tài khoản và dùng credential của người khác — đúng loại hành vi V3.2 §18.2 cấm, bất kể có đồng ý nội bộ. Token đã lộ trong chat → vẫn khuyến nghị thu hồi.
- Phương án hợp lệ: (1) 1 tài khoản Kaggle của chính người dùng (B-K1); (2) thành viên lab tự chạy phần việc *của họ* trên tài khoản *của họ*, bằng các lệnh/notebook dự án cung cấp; (3) tài nguyên tính toán của lab/trường; (4) local (đủ cho P2–P4 hiện tại).
