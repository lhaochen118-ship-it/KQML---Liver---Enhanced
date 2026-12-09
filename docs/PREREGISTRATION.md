# PREREGISTRATION — KQML-Liver Enhanced (P4.4 evaluation protocol + P4.6 pre-registration)

| | |
|---|---|
| Phiên bản | **v1.0** — đóng băng tại G1 (2026-12-09); hash SHA-256 của file này ghi trong `docs/DECISION_LOG.md` (D-027) |
| Phạm vi khoá | primary metric, phân vùng dữ liệu, protocol đánh giá, phân tích thống kê, margin, baseline bắt buộc, tiêu chí gate G2/G3, quy tắc báo cáo |
| Không khoá | kiến trúc phương pháp mới (khoá ở G3), danh sách ứng viên P8; hai mục này được pre-register bổ sung (addendum) trước khi chạy confirmatory |
| Thay đổi sau khi khoá | chỉ qua addendum có ngày, lý do, và **trước** khi nhìn dữ liệu bị ảnh hưởng; ghi Decision Log; bản cũ giữ trong git |
| Căn cứ | Master Plan v0.2 (P4.4/P4.6), `RESEARCH_DECISION_GATES.md`, D-010, D-020, D-021, D-022, D-024, D-026, `literature/DEEP_READ_SYNTHESIS.md` §3 (B1–B12) |

## 0. Những gì đã biết trước khi khoá (khai báo để reviewer đánh giá mức "nhìn trước")
- ILPD: E010–E013 (F-003, F-007, F-010) — KQML-Liver < LR/SVM/EBM; thành phần lượng tử bỏ được (TOST ±0.05).
- 14 dataset: E020 (P4.2) chạy LR/EBM/HGB trên **tất cả** dataset, gồm cả 3 dataset nay là confirmatory (DS-04, DS-13, DS-14). Đây là contamination mức "đã thấy AUROC baseline"; không có chọn mô hình/siêu tham số nào dựa trên chúng. Hệ quả: claim confirmatory trên ba dataset này chỉ dùng phép so sánh được khai báo ở đây; mọi kết quả E020 trên chúng được báo cáo là "đã nhìn trước" (D-026).
- Synthetic: E021 (oracle), E030/E031 (lý thuyết), E040/E041 (T-INT I2 pilot, seed 0–4 của các family). Seed confirmatory synthetic là các seed **chưa dùng** (§2).

## 1. Câu hỏi và hypotheses được pre-register
Câu hỏi trung tâm: RQ\* tách thành RQ\*-1q (audit KQML-Liver 1 qubit) và RQ\*-mq (PQC nhiều qubit, topology theo đồ thị tương tác) (D-020).

| ID | Phát biểu kiểm định (dạng bác bỏ được) | Vai trò | Dữ liệu | Quy tắc quyết định |
|---|---|---|---|---|
| H-S01 | PQC 1 qubit ≡ FourierLink bậc 14 (B1) về AUROC | confirmatory (Stage III) | development → confirmatory | TOST real-data margin δ_R (§4.3): tương đương ⇒ hỗ trợ |
| H-S02 | Hiệu năng gốc chủ yếu do protocol (ngưỡng/split/18 dòng) | đã kiểm (E010–E013); chỉ báo cáo | ILPD | không kiểm thêm (giảm tái lập, D-024) |
| H-S04 | ANOVA term khác 0 của mạch ⊆ reachable set (light-cone đại số + parity GF(2)) | lý thuyết + kiểm số | synthetic | 1 counterexample đã kiểm số (|term| > 1e-12 ngoài set) ⇒ bác bỏ |
| H-S05 | PQC topology khớp **vượt** surrogate cổ điển cùng cấu trúc (α) | **primary Stage II** | synthetic confirmatory seeds | tiêu chí α §6; nếu không, β hoặc γ |
| H-S06 | Tín hiệu tương tác trên dữ liệu y sinh công khai yếu | báo cáo mô tả | development | đã có E020; không claim confirmatory |
| H-S03, H-S07, H-S08 | phụ (spectral bias, faithfulness, calibration) | exploratory | exploratory | chỉ báo cáo; không vào claim chính |

Prior đã khai báo: H-S05 nghiêng **âm** (F-008; pilot E040: EBM cùng cặp ≥ PQC trên mọi family pairwise). Kết quả âm được báo cáo như đóng góp (γ/β).

## 2. Dữ liệu và phân vùng (D-026, đóng băng)
| Vùng | Dataset | Được dùng để |
|---|---|---|
| Exploratory | synthetic seed 0–9 (mọi family), DS-01 ILPD **drop18** (chính, D-024), DS-15 Diabetic Retinopathy | probing, chọn ý tưởng, debug |
| Development | DS-03 Hepatitis, DS-08 Cleveland, DS-12 Vertebral, DS-09 Pima | chọn kiến trúc/siêu tham số, screening P8 |
| Confirmatory locked | DS-04 Cirrhosis (Mayo PBC 4 năm), DS-14 Heart Failure (60 ngày), DS-13 Thoracic Surgery (1 năm); synthetic seed **1000–1019** (20 seed mới) | chỉ sau G3, một lần |
| Sanity (ceiling) | DS-02 HCV, DS-07 CKD, DS-10 WDBC | kiểm tra pipeline; không dùng cho claim |

- ILPD: cấu hình chính = drop18 (loại 18 dòng theo bản gốc, F-007 công bố đầy đủ). Kết quả chính cuối cùng có **một** sensitivity keep-all; không chạy keep18 ở các bước trung gian.
- Không dataset nào được di chuyển giữa các vùng sau khi khoá. Dataset mới (nếu thêm) chỉ được vào development hoặc một vùng confirmatory mới được pre-register riêng.

## 3. Protocol đánh giá (P4.4)
### 3.1 Resampling
- **Outer**: `RepeatedStratifiedKFold(n_splits=5, n_repeats=5, random_state=2026)` — 25 fold, ghép cặp giữa mọi mô hình. DS-07/DS-10 (sanity): 5×1.
- **Inner** (mọi lựa chọn: siêu tham số, early stopping, ngưỡng, đồ thị tương tác học từ dữ liệu, feature selection): `StratifiedKFold(5, shuffle=True, random_state=2026 + outer_fold_id)` **chỉ trên outer-train**. Ngân sách tuning bằng nhau giữa mô hình được so (cùng số cấu hình thử, mặc định 20 cấu hình random search; PQC và surrogate cùng ngân sách).
- **Preprocessing** fit trong outer-train (và inner-train khi tuning): impute median (numeric) / mode (categorical) + indicator missing nếu tỉ lệ thiếu > 5%; one-hot cho categorical; standardize; với encoding góc của PQC: min-max về [−π, π] fit trên train, clip ngoài khoảng.
- Synthetic: train = n mẫu đầu của task (seed), val nội bộ 20% của n cho early stopping, test = 5000 mẫu mới (`data_seed = 100000 + seed`); không CV.

### 3.2 Metrics
- **Primary: AUROC** (khoá).
- Secondary (khai báo, thứ tự ưu tiên): (1) Brier score; (2) log-loss; (3) balanced accuracy tại ngưỡng chọn trên inner-val (ngưỡng tối đa balanced accuracy); (4) ECE 15 bin equal-mass; (5) synthetic: interaction recovery — AP và recall@|E| của TII pair trên **thang logit** (`benchmarks/synthetic/metrics.fanova_mc`, n_mc ≥ 500) so với `gt.edges_superset` (ground truth interventional nếu feature tương quan); (6) sample-efficiency: AUROC theo n; (7) chi phí: số tham số, số qubit, số lần đánh giá mạch, thời gian fit.
- Sample-efficiency: synthetic n ∈ {50, 100, 200, 400, 800, 1600}; dữ liệu thật: subsample phân tầng trong outer-train n ∈ {50, 100, 200, full} (3 subsample seed / fold) — B8.

### 3.3 Ràng buộc riêng cho T-INT / RQ\*-mq (D-021, D-022)
- Topology "khớp" dựng từ `gt.edges_*` (oracle, chỉ synthetic) **hoặc** từ đồ thị học trong inner CV (thực/synthetic không oracle) — báo cáo tách riêng; topology "không khớp" giữ cùng số cạnh, chọn ngẫu nhiên theo seed.
- **Reachable-term audit** (B7) bắt buộc trước khi train mỗi topology: term mục tiêu phải nằm trong reachable set (light-cone + parity); topology triệt tiêu term mục tiêu bị loại và ghi lại.
- Surrogate cổ điển **cùng cấu trúc** là đối chứng chính: GA2M/EBM giới hạn trên tập cặp của entangler; với term bậc ≥ 3: mô hình cổ điển có cùng bậc (GBM giới hạn trên feature của hyperedge, JOINT trên tập light-cone — B4), vì EBM chỉ có term bậc ≤ 2 (bài học E040/E041 parity3).
- Khi KAN nén feature → qubit, recovery đo trên input gốc.

## 4. Phân tích thống kê
### 4.1 Trên một dataset thực
ΔAUROC ghép cặp theo fold; **Nadeau–Bengio corrected resampled t** (var × (1/J + n_test/n_train), df = J − 1); CI 95% (hai phía) và CI 90% cho TOST.
### 4.2 Qua nhiều dataset / synthetic
- Qua dataset: Wilcoxon signed-rank trên mean Δ per dataset (báo cáo kèm, không dùng làm claim khi < 6 dataset).
- Synthetic: đơn vị độc lập = seed; paired t qua seed (≥ 10 seed cho claim; confirmatory dùng 20 seed 1000–1019) + paired bootstrap CI 95% (10 000 resample) của Δ.
### 4.3 Margin (khoá; điều chỉnh so với đề xuất ban đầu của G2 — lý do bên dưới)
| Đại lượng | Margin | Dùng cho |
|---|---|---|
| δ_S: ΔAUROC synthetic (test 5000, 20 seed) | **0.01** | α (superiority SESOI), β (TOST) |
| δ_R: ΔAUROC dữ liệu thực | **0.02** | non-inferiority / TOST trên dataset thực |
| ΔAP interaction recovery | **0.05** | β (TOST); α SESOI = **0.10** |
| sample efficiency | tỉ lệ n ≤ 1/1.5 để đạt cùng AUROC | α (tuỳ chọn thay cho recovery) |
Lý do δ_R = 0.02 (không phải 0.01 như đề xuất G2 ban đầu): ở n ≈ 150–800, nửa độ rộng CI 95% corrected của ΔAUROC giữa hai mô hình tương tự là ≈ 0.02–0.05 (E011–E013, E020), nên margin 0.01 không thể đạt power hợp lý; giữ 0.01 trên synthetic nơi test lớn. Các phân tích P2 đã dùng ±0.05 là **thăm dò**, không phải margin khoá.
### 4.4 Đa kiểm định
Holm trong từng **họ** kiểm định đã khai báo: (a) mỗi hypothesis × vùng dữ liệu là một họ; (b) trong một họ, các contrast so với *bar tốt nhất* của mỗi lớp baseline (B9), không so với baseline yếu. Báo cáo p thô và p_Holm. Kết quả exploratory không hiệu chỉnh luôn ghi "thăm dò".
### 4.5 Báo cáo
Mọi mô hình/dataset đã chạy được báo cáo (kể cả âm, thất bại hội tụ); bảng chính kèm CI; không chọn seed/fold. Phân tích phụ sau khoá được đánh dấu post-hoc.

## 5. Baseline bắt buộc (B1–B12, `literature/DEEP_READ_SYNTHESIS.md` §3)
| Áp dụng cho | Baseline |
|---|---|
| RQ\*-1q / H-S01 | B1 FourierLink bậc 14 (tune L2 trong inner CV) + FourierLink ràng buộc parity (F-009); B2 cùng latent KAN → head cổ điển; B3 LR, KRR/RBF-SVM, HGB, EBM |
| RQ\*-mq / H-S05 | B4 GA2M/EBM giới hạn trên tập cặp entangler + JOINT/GBM cho hyperedge; B5 Fourier surrogate trên support reachable, RFF cùng số tham số; B6 PQC separable, topology ngẫu nhiên cùng số cạnh, all-to-all, topology theo tương quan input; B7 reachable-term audit trước train; B8 n-sweep; B12 entanglement của mạch đã train (báo cáo mô tả) |
| Mọi claim | B9 seed ghép cặp + Holm + paired bootstrap CI vs bar tốt nhất; B10 cùng representation (raw vs phase) cho mọi mô hình khi so sánh encoding; B11 sàng lọc interaction trước khi chạy lượng tử trên dữ liệu thật (E020 đã làm cho P4) |
Thiếu một baseline bắt buộc ⇒ claim tương ứng không được nêu.

## 6. Tiêu chí gate được khoá
- **G2 (sau P7)**: α = (i) trên ≥ 1 family synthetic, PQC topology khớp (không oracle hoặc oracle, báo cáo cả hai) vượt surrogate **tốt nhất cùng cấu trúc và bậc** với ΔAUROC ≥ δ_S **hoặc** ΔAP ≥ 0.10 **hoặc** sample-efficiency ≤ 1/1.5, p_Holm < 0.05 qua ≥ 10 seed; (ii) lợi thế mất khi topology không khớp; (iii) ≥ 1 dataset development: non-inferior AUROC (margin δ_R) + lợi thế ở ≥ 1 metric phụ đã khai báo. β = mọi lợi ích PQC được surrogate tái tạo (TOST δ_S / 0.05 AP) **và** có insight công bố được. γ = không α, và không variant nào vượt EBM/GA2M ở primary/secondary đã khai báo. Các định nghĩa khác giữ như `RESEARCH_DECISION_GATES.md`.
- **G3**: kiến trúc, siêu tham số, ngân sách, danh sách so sánh confirmatory ghi addendum §8 trước khi mở vùng confirmatory.
- **Screening P8**: loại ứng viên thua baseline mạnh nhất > δ_R trên ≥ 2/3 dataset development mà không có lợi thế phụ.

## 7. Tái lập và hạ tầng
Mọi lưới qua orchestrator (`configs/experiment_manifest.yaml`, `experiments/job_registry.jsonl`), bundle ghim commit; seed khai báo trong manifest; môi trường `env/requirements-pinned-py311.txt` (+ Kaggle py3.13 tương đương, E901). Không token/credential trong repo.

## 8. Addendum
### A1 — 2026-12-09: chỉ dùng dataset uy tín (D-028, người dùng quyết định; trước mọi phân tích confirmatory)
- Loại khỏi mọi vùng: DS-03, DS-05, DS-07, DS-09, DS-11, DS-12, DS-13, DS-15 (lý do từng dataset: D-028).
- Phân vùng tạm thời: exploratory = synthetic seed 0–9 + DS-01 ILPD drop18; development = DS-08 Cleveland (+ dataset mới); confirmatory locked = DS-04 Mayo PBC, DS-14 Heart Failure (+ dataset mới chưa từng chạm); synthetic seed 1000–1019; sanity = DS-02, DS-10.
- Dataset thay thế: chọn theo tiêu chí R1–R5 (D-028); ứng viên confirmatory chỉ được thống kê mô tả trước khi gán vùng. Phân vùng cuối ghi ở addendum A2. Không thay đổi nào khác của v1.0 (metric, margin, thống kê).
### A2 — 2026-12-09: phân vùng cuối sau thẩm định dataset uy tín (D-029; trước mọi phân tích confirmatory)
| Vùng | Dataset |
|---|---|
| Exploratory | synthetic seed 0–9; DS-01 ILPD drop18 |
| Development | DS-08 Heart Disease Cleveland; DS-17 Colon trial (Moertel 1990, tái phát/tử vong ≤ 5 năm); DS-18 FLChain (Dispenzieri 2012, tử vong ≤ 5 năm); DS-19 Heart Disease Hungarian (Detrano 1989) |
| Confirmatory locked | DS-04 Mayo PBC; DS-14 Heart Failure; **DS-16 GBSG2** (Schumacher 1994 RCT, tái phát/tử vong ≤ 3 năm — chưa từng chạy mô hình); synthetic seed 1000–1019 |
| Sanity | DS-02 HCV, DS-10 WDBC |
| Dự trữ (không dùng cho claim) | DS-20 Rotterdam — cùng bài toán với GBSG2 nên **không bao giờ** ở development; chỉ có thể dùng sau G3 như kiểm tra transport post-hoc |
- Đây là ngoại lệ có chủ đích với §2 ("dataset mới chỉ vào development hoặc vùng confirmatory pre-register riêng"): A2 chính là pre-registration riêng đó cho DS-16, được viết trước khi có bất kỳ mô hình nào trên DS-16 (chỉ thống kê mô tả, `datasets/REPUTABLE_DATASET_REVIEW.md`).
- Nhãn survival: sự kiện trước mốc = 1, theo dõi qua mốc = 0, kiểm duyệt trước mốc bị loại (như DS-04/DS-14); mốc và quy tắc chọn mốc ở review §6.
- DS-18 (n 7679): mọi mô hình (cổ điển và lượng tử) huấn luyện trên subsample phân tầng min(n_outer_train, 2000) của mỗi outer fold, seed 2026 + fold_id; test là toàn bộ outer-test. Kết quả cổ điển trên toàn bộ train chỉ báo cáo phụ.
### A3 — 2026-12-09: làm rõ seed cho G2 và ngân sách tuning Stage II (D-030; trước khi chạy các thí nghiệm liên quan)
- §1 H-S05 "synthetic confirmatory seeds" chỉ áp dụng cho claim **confirmatory sau G3**. Quyết định G2 (thăm dò, Stage II) dùng seed exploratory 0–9 (≥ 10 seed theo §6); seed 5–9 đóng vai replication held-out của E040. Seed 1000–1019 khoá tới G3.
- Ngân sách tuning Stage II thăm dò: tối thiểu 3 cấu hình/mô hình, **bằng nhau** giữa các mô hình được so (thay mặc định 20 của §3.1, vốn áp dụng cho đánh giá nested CV development/confirmatory). Đánh giá development/confirmatory giữ 20.
### A4 — 2026-12-09: E044 (X-3, đóng RQ\*-1q trên dữ liệu thật development) — khai báo trước khi chạy (D-032)
- Ngân sách tuning: **6 cấu hình/arm** (PQC: 6 giá trị head_lr; Fourier: head_lr {1e−3, 1e−2, 1e−1} × λ {1e−2, 1}), bằng nhau giữa các arm, thay cho 20 của §3.1 — lý do chi phí (20 cấu hình ≈ 330 CPU-h so với ≈ 125). Khoảng siêu tham số được hiệu chỉnh trên **inner validation** của repeat 0, fold 0 (không chạm outer-test) — công bố trong báo cáo.
- Họ Holm chính: theo **vùng dữ liệu** (§4.4: exploratory = DS-01; development = DS-08, DS-17, DS-18, DS-19); theo từng dataset báo cáo phụ. Nadeau–Bengio với n_train = n subsample (bảo thủ) là chính; bản dùng n_train đầy đủ là sensitivity.
- `fourier_parity` cùng lớp hàm với `fourier_full` ⇒ contrast này chỉ đo tham số hoá/penalty, không đo biểu diễn.
- Arm H-P02 (Random14, Deg7, tanh-bound) chỉ triển khai nếu trigger H-P02 kích hoạt.
- Addendum tiếp theo dự kiến tại G3: kiến trúc phương pháp khoá + danh sách so sánh confirmatory.
