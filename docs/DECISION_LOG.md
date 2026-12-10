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

### D-014 — Áp dụng Master Prompt V3.2; Master Plan v0.2; S′ (2026-12-09)
- V3.2 lưu tại `handoff/ORIGINAL_MASTER_PROMPT.pdf/.txt`; V3.1 chuyển sang `handoff/history/`; khác biệt: `handoff/PROMPT_CHANGES_V3.1_to_V3.2.md`.
- §2.1 thực thi tự chủ: Agent tự chạy Phase tiếp theo khi điều kiện vào thoả; chỉ hỏi khi thiếu quyền/token/dữ liệu/tài nguyên hoặc đổi mục tiêu cốt lõi. Kế thừa toàn bộ quyết định D-001..D-013.
- So sánh lại chiến lược với 5 tiêu chí song song (V1–V5): `RESEARCH_STRATEGY_COMPARISON.md` §V3.2; chọn **S′ = S + parallel portfolio execution** (`strategies/STRATEGY_S_PRIME_PARALLEL.md`). Trục khoa học, gate, cây α/β/γ không đổi.

### D-015 — Thiết kế orchestrator (2026-12-09)
- Kernel script tự chứa (bundle base64 pin theo commit) thay vì Kaggle Dataset: không lộ dữ liệu, không bước upload, tái lập theo sha256.
- Backend local chạy *cùng* kernel script (emulate) ⇒ một đường code cho cả hai; registry sự kiện append-only + replay ⇒ resume giữa phiên/agent.
- Phân lớp lỗi; retry có giới hạn chỉ với lỗi hạ tầng (`api`, `quota`, `lost`, `dependency`, `infra`).
- Kiểm chứng: E900 smoke local + SMOKE_KAGGLE (a2) thành công.

### D-016 — Pin môi trường Kaggle; cho phép trộn backend sau E901 (2026-12-09)
- Kaggle (py3.13, torch 2.11, jax 0.11.1) làm hỏng import pennylane ⇒ gỡ jax/jaxlib, pin torch 2.9.1+cpu.
- E901: shard C00 drop18 chạy trên Kaggle cho AUROC trùng local tới 1e-6 và cùng best_epoch ⇒ cho phép trộn local/Kaggle trong một experiment, với `env` ghi trong `job_meta.json`. Đổi image ⇒ lặp lại kiểm tra.

### D-017 — Pool tài khoản Kaggle (2026-12-09)
- Người dùng cung cấp 16 tài khoản; cả 16 xác thực được (kiểm tra read-only). Token lưu ngoài repo (`/root/.config/kqml/kaggle_tokens.env`, chmod 600); registry alias gitignored.
- V3.2 §18.1 và điều khoản Kaggle: không dùng nhiều tài khoản để lách quota. Vì chưa có xác nhận rằng các tài khoản thuộc những người khác nhau đã đồng ý đóng góp compute, **chỉ bật 1 tài khoản (`nhatlong`)**; 15 tài khoản còn lại `authorized: false` chờ người dùng xác nhận. Khuyến nghị người dùng tạo lại token vì token đã được dán trong chat.

### D-018 — ≤ 3 agent phân tích song song; P4 bắt đầu song song với P2/P3 (2026-12-09)
- Người dùng cho phép tối đa 3 agent song song. Phân vùng file tách biệt cho mỗi agent; phiên chính giữ quyền commit.
- Đợt 1: P3 literature (xong), P4.1–4.2 dataset audit + E020 (exploratory), P4.5 synthetic suite + E021. Đợt 2: P3.3 deep reading.
- P4 bắt đầu trước khi P2 xong là thay đổi so với DAG v0.1 (P2→P4); hợp lệ vì P4.1/4.2/4.5 không phụ thuộc kết quả P2 và không chạm dữ liệu confirmatory (chưa có partition).

### D-019 — Q-07 được trả lời; kích hoạt xem lại D-010 (2026-12-09) — **cần người dùng xác nhận**
- Nguồn (P3 agent, toàn văn; phiên chính chạy lại `literature/scripts/match_donaire_table8.py` và tái lập kết quả): Donaire et al., EAAI 164:113240 (2026), DOI 10.1016/j.engappai.2025.113240. Bài **không khuyến nghị** loại dòng; họ loại 18 bản ghi **khỏi test set của chính họ** vì mô hình của họ phân loại sai trong cả 10 lần chạy (§4.2 bước 4, Table 8). Đây là tiêu chí phụ thuộc mô hình/kết quả trên test set.
- `DROP_IDX_18` = 16/18 bản ghi Table 8 + bản sao thứ hai của 2 cặp trùng (33/34, 105/106); bỏ sót R05 (idx 69), R13 (idx 41). KQML loại trước split; Donaire loại khỏi test. Paper KQML trích dẫn DOI không tồn tại (…109327). Chi tiết: `literature/Q07_18ROWS.md` (→ F-mới, xem findings).
- D-010 tự đặt ràng buộc (3) "không dùng tiêu chí phụ thuộc mô hình" và điều kiện "xem lại khi tìm được paper và tiêu chí" ⇒ điều kiện xem lại đã kích hoạt. AGENTS.md cũng cấm dùng test data để chọn.
- **Đề xuất (chờ người dùng xác nhận vì D-010 là quyết định của người dùng):** cấu hình dữ liệu chính = **keep-all (chỉ loại duplicate chính xác, 570 dòng)**; drop18 = nhánh tái lập + sensitivity (báo cáo như một artifact của paper gốc). Trong lúc chờ: mọi so sánh then chốt chạy **cả hai nhánh** (chi phí nhỏ với orchestrator) để quyết định nào cũng có bằng chứng; bổ sung keep18 cho C03–C10 sau khi sweep hiện tại xong (không sửa `run.py` khi Kaggle đang submit).

### D-020 — Sau P3.3: tách RQ\* thành RQ\*-1q và RQ\*-mq; bổ sung baseline bắt buộc (2026-12-09) — áp dụng tạm thời, người dùng có thể đảo
- Bằng chứng: 12 công trình đọc toàn văn (`literature/DEEP_READ_SYNTHESIS.md`). Với KQML 1 qubit đã thực thi, RQ\* về cơ bản đã được trả lời (L-004, L-030, L-053, L-058: link 1 qubit là activation/trig-poly, tái tạo cổ điển được; lợi ích nếu có là regularization ngầm). L-037 đã phủ light-cone đại số + genericity cho **một** vòng entangling; nhiều lớp (L > 1) chưa được phủ. Conj-2 không áp dụng cho KAN hiện tại (KAN trộn feature trước PQC).
- Quyết định: **RQ\*-1q** (audit/replication: link 1 qubit có đóng góp gì ngoài regularization? — kiểm bằng C01/C02 + FourierLink ràng buộc parity/L2, F-009) và **RQ\*-mq** (pre-layer tách theo feature + PQC nhiều qubit, nhiều lớp re-uploading: đặc trưng hoá ANOVA terms đạt được theo đồ thị/độ sâu (E030 mở rộng), và topology từ đồ thị tương tác của target so với GA2M/JOINT + surrogate cùng support ở n nhỏ). Prior của RQ\*-mq nghiêng âm ⇒ thiết kế để kết quả âm công bố được (γ).
- Lý do tự quyết (V3.2 §2.1): tinh chỉnh câu hỏi theo bằng chứng, không đổi mục tiêu cốt lõi (đóng góp của module lượng tử trong hybrid KAN–PQC). Báo người dùng; đảo được.
- Baseline bắt buộc B1–B12 (`DEEP_READ_SYNTHESIS.md`) đưa vào P4.4 protocol.

### D-021 — P4.5 synthetic suite chấp nhận; G1-F4 đạt ở mức "pipeline đúng" (2026-12-09)
- `benchmarks/synthetic/` (13 họ, ground truth ANOVA, 80 unit tests — phiên chính chạy lại: 80/80 pass). E021: oracle TII recall 1.00 ở 11/11 họ có tương tác (5 seed, cả khi nhiễu 10%, thang xác suất, 3-way).
- Skeptic: với f không nhiễu, TII của cặp không tương tác = 0 chính xác ⇒ F4 chứng minh tính đúng của pipeline, **không** chứng minh khả năng học tương tác từ dữ liệu nhiễu; khả năng học được đo ở T-INT I2.
- Ràng buộc cho T-INT (ghi vào protocol P4.4): topology khớp dựng từ `gt.edges_*` (cột bị hoán vị theo seed), topology không khớp giữ cùng số cạnh; đo tương tác trên thang **logit**; với feature tương quan, ground truth là định nghĩa interventional; H/EBM pair không thấy 3-way thuần; nêu rõ phổ encoding (họ tần số cao); khi KAN nén feature → qubit, đo recovery trên input.
- pytest 9.2.0 cài vào `.venv` → `env/requirements-dev.txt` (đặt ngoài bundle? `env/` nằm trong bundle Kaggle nhưng file đã commit ⇒ không làm bẩn bundle).

### D-022 — Kết quả T-THEORY: định vị đóng góp lý thuyết khả dĩ cho RQ\*-mq (2026-12-09)
- Chứng minh do agent viết (`theory/PROOF_F009_parity.md`, `theory/CONJ2_MULTILAYER.md`); kiểm số tái lập được. Trước khi dùng làm claim: (1) review độc lập (reviewer agent, adversarial) từng chứng minh; (2) đọc toàn văn L-035 + arXiv:2604.04292 để chốt novelty.
- Ứng viên đóng góp lý thuyết (nếu qua review + novelty): đặc trưng ANOVA support của re-uploading nhiều lớp với CZ (mức feature, chính xác) + tiêu chuẩn parity mức term (GF(2)) — cung cấp "reachable-term audit" (baseline B7) để thiết kế topology cho RQ\*-mq.
- Hệ quả thiết kế: topology entangler cho T-INT I2 phải được kiểm bằng reachable-term audit trước khi huấn luyện (tránh topology "khớp đồ thị" nhưng triệt tiêu term mục tiêu, như ring-4 CZ).

### D-023 — Q-09: bật toàn bộ 16 tài khoản Kaggle (2026-12-09) — người dùng quyết định
- Người dùng xác nhận chủ 15 tài khoản còn lại là teammates đã đồng ý đóng góp compute và yêu cầu chạy. Mỗi tài khoản là compute của một người thật đóng góp cho dự án ⇒ không phải dùng nhiều tài khoản để lách quota (V3.2 §18.1). Thay thế hạn chế của D-017.
- 16/16 xác thực OK; username lấy từ `kaggle config view` (không đoán). Token vẫn chỉ ở `/root/.config/kqml/kaggle_tokens.env`. Khuyến nghị tạo lại token (đã dán trong chat) vẫn giữ.
- Kiểm tra: SMOKE_POOL (1 kernel / tài khoản) trước khi giao việc thật; tài khoản lỗi (vd. chưa xác minh điện thoại ⇒ không bật Internet cho pip) đặt `authorized: false` + ghi lý do.

### D-024 — Q-08: giữ **drop18** làm cấu hình dữ liệu chính; giảm tái lập (2026-12-09) — người dùng quyết định
- Người dùng: "Ko cần reproduce quá nhiều. Bỏ 18 dòng đó đi." ⇒ diễn giải: dữ liệu chính tiếp tục **loại 18 dòng** (như D-010); dừng các lượt tái lập bổ sung (E012_keep18 dừng ở 7/40 job, phần còn lại huỷ; `enabled: false`).
- Ràng buộc integrity giữ từ D-010 (người dùng đã chấp nhận trước đó): paper mô tả trung thực nguồn và tiêu chí của 18 dòng (F-007: loại theo lỗi phân loại trên test set của Donaire et al., áp dụng trước split), và kết quả **chính cuối cùng** (P11) kèm một phân tích độ nhạy keep-all. Không chạy thêm keep-all cho các thí nghiệm thăm dò/ablation.
- D-019 (đề xuất keep-all) không được áp dụng.

### D-025 — Novelty lý thuyết sau khi đọc L-035, L-097 (2026-12-09)
- Ứng viên đóng góp lý thuyết còn lại (novel-as-far-as-searched): Thm C (ANOVA support của re-uploading nhiều lớp với CZ đúng bằng graph ball, generic) và Prop P2/Cor P2′ (cản trở GF(2) làm main effect triệt tiêu cấu trúc). Lem P, Thm T, F-009 dùng như công cụ/audit, trích dẫn L-035/L-036/L-030.
- Đây là đóng góp nhỏ/kỹ thuật; vai trò trong paper: "reachable-term audit" cho thiết kế topology (E040) — không đủ làm đóng góp chính một mình. Chờ review độc lập (agent đang chạy) trước khi claim.
- E040 (T-INT I2 pilot, 70 unit synthetic) chạy trên pool 16 tài khoản (D-023).

### D-026 — P4.1–4.2 xong; chấp nhận phân vùng dataset (P4.3) — đóng băng trước P5 (2026-12-09)
- 14 dataset ngoài ILPD được tải + audit (`datasets/DATASET_AUDIT_REPORT.md`; license từ trang UCI/OpenML; SHA256 kiểm tra khi đọc; self-test loader chạy lại OK ở phiên chính). Loại: BUPA-selector (là split), Parkinsons (leak theo subject), bản trùng OpenML; NHANES hoãn.
- E020 (thay đổi protocol 5×5→5×3 ghi trước khi xem kết quả): H-S06 được hỗ trợ sơ bộ; trigger T2 của Strategy S ⇒ T-INT dựa chủ yếu trên synthetic, liver là case study.
- **Phân vùng** (theo `datasets/PARTITION_PROPOSAL.md`, sha256 440636fa0586859c…): exploratory = synthetic + ILPD + DS-15; development = Hepatitis, Cleveland, Vertebral, Pima; **confirmatory (khoá)** = Cirrhosis, Heart Failure, Thoracic + seed synthetic mới; sanity = HCV, CKD, WDBC (BUPA, Haberman tuỳ chọn).
- Integrity (công khai trong paper): E020 đã chạy baseline (EBM/HGB/LR, không phải phương pháp của dự án) trên các dataset confirmatory trong bước screening. Giới hạn: không dùng kết quả E020 trên các dataset này cho bất kỳ lựa chọn nào về phương pháp/siêu tham số; confirmatory dùng seed CV mới; phân vùng đóng băng từ commit này.
- Bổ sung vào G1 checklist: F3 (≥ 4 dataset y sinh đạt audit, ≥ 2 liver) — đạt (liver: ILPD, HCV, Hepatitis, Cirrhosis, BUPA*).

### D-027 — P4.4 + P4.6 xong; G1 đạt → Continue Stage II với trigger T2 (2026-12-09)
- `docs/PREREGISTRATION.md` v1.0 đóng băng: sha256 `66a10cfe9dc526a866ac98be0f4e82d8ffe8181f37ff414a9233a2f67c85674a`. Khoá: primary AUROC; nested CV 5×5 (inner 5-fold, seed 2026+fold); margin δ_S = 0.01 (synthetic), δ_R = 0.02 (thực; nới từ đề xuất 0.01 vì power — CI corrected ≈ ±0.02–0.05 ở n 150–800), ΔAP 0.05 (TOST) / 0.10 (SESOI α); Holm theo họ; B1–B12 bắt buộc; seed synthetic confirmatory 1000–1019; ràng buộc T-INT (D-021/D-022) + đối chứng cổ điển cùng **bậc** tương tác (bài học E040 parity3).
- G1 review: `reports/G1_GATE_REVIEW.md` — F1, F2, F3, F4, N1, U1 đạt; **T2 kích hoạt** (không dataset y sinh có tín hiệu tương tác rõ, E020) ⇒ T-INT chủ yếu synthetic, gan là case study; T1 không kích hoạt.
- Quyết định: **Continue** (P5–P7), ưu tiên chuẩn bị bằng chứng β/γ, giữ thiết kế α trung thực (topology học trong inner CV, không oracle). Xem xét lại nếu E041 cho thấy PQC thắng mọi đối chứng cổ điển cùng bậc trên parity3.

### D-028 — Chỉ dùng dataset uy tín (2026-12-09) — người dùng quyết định
- Yêu cầu người dùng: "chọn dùng những datasets uy tín, không dùng đồ tạp nham".
- Tiêu chí uy tín (áp dụng cho mọi dataset thực): R1 nghiên cứu gốc có bình duyệt, citation đã xác minh; R2 phân phối có quản lý (CRAN `survival`, dataset sách giáo khoa, UCI có DOI, PhysioNet open) + license cho nghiên cứu; R3 nhãn là chẩn đoán/kết cục lâm sàng định nghĩa rõ (survival → nhị phân tại mốc cố định, loại kiểm duyệt trước mốc); R4 không có lỗi/leakage nặng không sửa được; R5 được dùng trong literature phương pháp (prognostic modelling).
- **Giữ**: DS-01 ILPD drop18 (đối tượng nghiên cứu của bản gốc — bắt buộc; điểm yếu đã công bố F-002/F-007), DS-04 Mayo PBC (RCT, Dickson 1989), DS-08 Cleveland (Detrano 1989), DS-14 Heart Failure (Ahmad 2017; Chicco & Jurman 2020); sanity: DS-02 HCV, DS-10 WDBC.
- **Loại khỏi mọi vùng**: DS-03 Hepatitis (nguồn lâm sàng "unknown", n 155, 48% dòng thiếu, không mốc thời gian), DS-05 BUPA (nhãn không phải bệnh), DS-07 CKD (giá trị phi sinh lý, missingness dự đoán nhãn), DS-09 Pima (0 = thiếu, provenance bản OpenML chưa xác minh, plas chồng lấn định nghĩa nhãn), DS-11 Haberman (3 biến, đồ chơi), DS-12 Vertebral (nhỏ, đẳng thức tuyến tính, nhãn chỉnh hình không chuẩn hoá), DS-13 Thoracic (giá trị phi sinh lý, feature gần hằng), DS-15 Diabetic Retinopathy (feature là output thuật toán ảnh). Kết quả E020 trên chúng giữ trong lịch sử, không dùng tiếp.
- Thay thế: agent thẩm định ứng viên (GBSG2, Rotterdam, WHAS500, flchain, ACTG 320, Diabetes-130, HCC Survival, NAFLD Olmsted, PhysioNet 2012, Heart Disease các site khác) theo R1–R5 → `datasets/REPUTABLE_DATASET_REVIEW.md`; ứng viên confirmatory chỉ được thống kê mô tả (không fit mô hình). Phân vùng mới ghi vào addendum PREREGISTRATION khi có kết quả.
- Hệ quả: E020/H-S06 (bằng chứng "interaction yếu trên dữ liệu thật") còn dựa trên ILPD, Cleveland, Mayo PBC, Heart Failure (+ dataset mới khi screening development); DS-15 không còn là case "interaction thật"; T2 giữ nguyên (T-INT chủ yếu synthetic).

### D-029 — Phân vùng dataset cuối (addendum A2) sau thẩm định uy tín (2026-12-09)
- Agent thẩm định 15+ ứng viên theo R1–R5 (D-028) → `datasets/REPUTABLE_DATASET_REVIEW.md`; tải + audit DS-16..DS-20 (citation xác minh qua Crossref/PubMed; loader self-test DS-01..DS-20 OK ở phiên chính). Loại: ACTG320 (8.3% dương), Diabetes-130 (bệnh nhân lặp), HCC (n 165, 49 feature), WHAS500 (license chưa rõ, leakage sau nhập viện), Heart Disease Swiss/VA, v.v.
- Phân vùng: exploratory = synthetic 0–9 + ILPD drop18; development = DS-08, DS-17 Colon, DS-18 FLChain, DS-19 Hungarian; confirmatory = DS-04, DS-14, **DS-16 GBSG2** (chưa từng fit mô hình) + synthetic 1000–1019; sanity = DS-02, DS-10; dự trữ = DS-20 Rotterdam (không bao giờ ở development vì cùng bài toán với GBSG2).
- Ưu điểm phụ: DS-16 sạch hơn DS-13 cũ (không bị E020 chạm). Contamination E020 còn lại: DS-04, DS-14 (đã công bố §0).
- `docs/PREREGISTRATION.md` sau A2: sha256 `218ee6b3b7938d655e78adea6adcd5751b5dfec9a053390a4b7ad00bcf7e2004`.

### D-030 — P5 vòng 1 chấp nhận; định hướng Stage II (2026-12-09)
- Output P5 (agent): 25 RQ (`ideas/RQ_REGISTRY.md`), 53 ý tưởng đủ 12 trường + divergent pass I-42..I-53 (`ideas/IDEA_BANK.md`), 9 candidate direction + danh sách loại (`ideas/NOVELTY_MATRIX_AND_RANKING.md`), 24 hypothesis đủ 20 trường trên 10 cấp cơ chế (`hypotheses/HYPOTHESES_P5_ROUND1.md`), priority + dependency + 3 iteration ≤ 3 thí nghiệm (~185–215 CPU-h tới G2) (`ideas/PRIORITY_AND_DEPENDENCIES.md`). Phiên chính kiểm tra chéo: đạt completion criteria vòng đầu của P5 (≥ 15 RQ, ≥ 50 ý tưởng, ≤ 10 direction, ≥ 20 hypothesis, ≥ 6 cấp cơ chế).
- Thứ tự ưu tiên: **CD-1 twin certification** (Fourier twin cùng support/bậc tái tạo mọi lợi ích PQC — E041/E043 là bước đầu), **CD-2** topology học trong inner CV + n-sweep (kiểm định H-S05 không oracle), **CD-3** chế độ "Fourier wall" (tập tần số quá lớn cho twin dạng đầy đủ) vs twin low-rank CP/TT — cửa sổ α trung thực duy nhất còn lại.
- Giải quyết mâu thuẫn agent nêu: seed G2 = 0–9, ngân sách tuning Stage II ≥ 3 cấu hình bằng nhau (PREREGISTRATION A3, sha256 `969bcbba1c62ee6768e12a893511455f31ad30a2de8814b018fb0534a59e3fe9`); §2 đã được A1/A2 xử lý; margin trong `RESEARCH_DECISION_GATES.md` trỏ về PREREGISTRATION.
- **H-P23** (inflation do loại "ca khó" theo lỗi test): không dùng ILPD keep-all làm nền mô phỏng (người dùng: không tái lập thêm về 18 dòng, D-024) — nếu làm, chỉ trên synthetic; ưu tiên thấp.

### D-031 — Review lý thuyết + E041/E043: cập nhật trạng thái và định vị đóng góp (2026-12-09)
- Review adversarial (`theory/review/REVIEW_2026-12-09.md`, sha256 468a9ec1487a9445…): không có lỗi toán trong các mục "proved"; vấn đề là giả định phạm vi chưa nêu (độ đo đều [0,2π), lớp W₀) và bằng chứng bị mô tả mạnh hơn thực tế (401/401, 183/183 = kiểm tra nhất quán). Cập nhật trạng thái trong `theory/THEORY_NOTES.md`; F9.4 → proved (computer-assisted). Claim lý thuyết trong paper phải nêu rõ "uniform measure" và "with W₀", và **không** chuyển sang KQML/ILPD như thực chạy. Conj T\* + chiều ngược P2: cần người đọc thứ hai (chưa proved). Novelty mức Pauli-path: kiểm literature thêm trước khi claim.
- E041/E043: Fourier twin cổ điển cùng cấu trúc ≥ PQC khớp ở 13/14 ô, giải quyết ngoại lệ parity3 (F-011 cập nhật). H-S05 dạng mạnh không được hỗ trợ (oracle structure, bậc 2 và 3).
- Hệ quả: ưu tiên CD-1 (twin certification) như đóng góp thực nghiệm chính khả dĩ (kịch bản β); CD-2 (topology học trong inner CV, không oracle) và CD-3 (Fourier wall vs twin low-rank) là phép thử α còn lại — nếu cả hai âm → β/γ. Chờ E042 (tuning PQC) trước khi khoá kết luận F-011.

### D-032 — Chạy E044 (X-3) stage A + B ngay, kèm arm Σ xáo trộn (2026-12-09)
- E044 (agent): PQC 1 qubit (simulator Bloch chính xác, khớp PQCSim tới bit), FourierLink đầy đủ / parity / MAP (prior phổ Monte-Carlo 10⁴ mẫu) / MAP-shuffled, KAN-only; DS-01 ILPD drop18 + development DS-08, DS-17, DS-18, DS-19; n ∈ {50, 100, 200, full}; outer 5×5. Chi phí ≈ 125 CPU-h (đo dưới tải nặng) — vượt ước tính 40 CPU-h của X-3 nhưng nhỏ so với năng lực pool Kaggle; chạy cả A và B một lần để tránh vòng chờ.
- Lệch protocol ghi ở PREREGISTRATION A4 (sha256 `9eb67526e9c6f22c1b99ab14ebe23fbf07fc066be1f9f1a23b7ef0af242fed49`): 6 cấu hình/arm; Holm theo vùng dữ liệu; NB bảo thủ; contrast parity chỉ đo tham số hoá.
- Quy tắc quyết định giữ như H-P01..H-P03/X-3 (TOST ±0.02; trigger H-P02).

### D-033 — Kết quả người đọc thứ hai (X-2) và E047 (2026-12-09)
- Lý thuyết: Thm T, Thm C, tính chặt cone symplectic proved; Conj T\* nâng thành Thm T\* với giả định A1–A6 nêu tường minh; chiều ngược P2 chỉ đúng khi có W₀ (refuted khi không). Đây là đóng góp lý thuyết khả dĩ cho kịch bản β (reachable-term audit chính xác), cần kiểm novelty mức Pauli-path trước khi claim.
- E047 (F-013): cửa sổ α cuối (Fourier wall) đóng bởi twin CP low-rank. Cùng F-011, F-012: chuẩn bị G2 với kịch bản ưu tiên β, chờ E044 (RQ\*-1q trên dữ liệu thật) và E046.

### D-034 — G2: kịch bản β (2026-12-10)
- Bằng chứng: E040–E047 + lý thuyết (`reports/G2_GATE_REVIEW.md`). α không đạt: không ô synthetic nào PQC topology khớp vượt surrogate tốt nhất cùng cấu trúc (oracle E043, không oracle E045/E046, bậc cao E047); dữ liệu thật E044: PQC ≈ FourierLink, kém KAN-only 20/20 ô (F-014). γ không thoả đúng chữ: twin Fourier quantum-inspired vượt EBM khi tương tác bậc ≥ 3 (parity3).
- Quyết định: **β** — đóng góp = chứng nhận twin (surrogate cổ điển cùng cấu trúc tái tạo mọi lợi ích PQC) + lý thuyết reachable-term (Thm T/T\*/C) + audit KQML-Liver (F-007, F-009, F-010, F-014) + phương pháp quantum-inspired cổ điển (P8).
- P8: bỏ M-α1/M-α2; screening M-β1 (twin trên reachable support / CP low-rank trong KAN), M-β2 (KAN + lớp tương tác ANOVA thưa); baseline bắt buộc EBM/GA2M, HGB, LR, KAN-only.
- Điều kiện xét lại: nếu cuối P8 không ứng viên nào ngang EBM/HGB (non-inferior δ_R) với lợi thế phụ trên ≥ 1 dataset development ⇒ chuyển γ (benchmark + audit + negative result). RQ\*-1q: đóng về thực chất, không về hình thức (TOST ±0.02 thiếu power).
- Không đổi mục tiêu cốt lõi (β là một trong ba contribution đã khai báo ở Master Plan §1), nên agent tự tiếp tục; báo cáo người dùng.

### D-035 — P8 vòng 1: không ứng viên nào qua sàng lọc; dừng theo yêu cầu người dùng (2026-12-10)
- Bằng chứng: E050 (F-015). LCAM: không bị loại, non-inferior 3/4, không lợi thế phụ. AFLR: không bị loại, non-inferior 1/4, không lợi thế phụ. Áp dụng đúng quy tắc khai báo trước `methods/P8_METHOD_PORTFOLIO.md` §5 (kể cả Holm cho lợi thế phụ (a)); không đổi quy tắc sau khi thấy kết quả. Ô sát ngưỡng nhất (LCAM DS-17 Brier, CI95 chưa hiệu chỉnh loại 0, p_Holm 0.31) được ghi nhưng không tính — và so với EBM/HGB thì không có lợi thế.
- Hệ quả theo §5.5/D-034: vòng 2 P8 (tối đa một lần) hoặc γ. **Chưa thực thi**: người dùng yêu cầu dừng sau khi viết tài liệu chuyển giao. Khuyến nghị của agent: γ, kèm vòng 2 nhỏ chỉ khi khai báo trước giả thuyết cụ thể (LCAM-bag, LCAM bậc 3 cho parity3, LCAM không class-balanced) — chi tiết `handoff/README_CHUYEN_GIAO.md` §8.
- Phiên tiếp theo quyết định và ghi D-036.
