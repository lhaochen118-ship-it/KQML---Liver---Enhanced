# E044 — X-3: đóng RQ\*-1q có kiểm soát (H-P01, H-P03; trigger H-P02)

| | |
|---|---|
| Trạng thái | ✅ **sweep xong** (2026-12-09, Kaggle, 120 job = 600 unit = 7500 dòng (fold, sub); đủ 25 outer fold mọi ô). Kết quả §9; số liệu tự sinh ở `summary.md`, `summary_contrasts.json`. Thăm dò/development — không phải confirmatory. |
| Plan | `ideas/PRIORITY_AND_DEPENDENCIES.md` §3, iteration P7.1, dòng X-3 |
| Hypotheses | H-P01, H-P03 (+ H-P02 có điều kiện) — `hypotheses/HYPOTHESES_P5_ROUND1.md`; tinh chỉnh H-S01 (PREREG §1) |
| Protocol | `docs/PREREGISTRATION.md` v1.0 + A1–A3 (outer 5×5, inner 5-fold, δ_R = 0.02, Nadeau–Bengio, Holm, DS-18 A2) |
| Vùng dữ liệu | DS-01 ILPD drop18 (exploratory) + DS-08, DS-17, DS-18, DS-19 (development). **Không** DS-04/DS-14/DS-16 (confirmatory), DS-20 (reserve), DS-01-keep18 (D-024) — `run.py` từ chối các ID này. |
| File | `run.py` (CLI 1 unit), `heads.py` (model + link arms), `spectrum_prior.py` → `spectrum_prior.json` (Σ_k Monte-Carlo), `aggregate.py` → `summary.md`, `smoke/` (smoke test, không phải kết quả sweep) |

## 1. Câu hỏi
Với **cùng KAN** (kiến trúc + huấn luyện của KQML gốc), link 1 qubit (PQC) có khác các link cổ điển cùng lớp hàm
(FourierLink bậc 14) ở bất kỳ n nào không? Nếu PQC có lợi ở n nhỏ, đó là do prior phổ (H-P03) hay số bậc tự do (H-P02)?

## 2. Thiết kế

### 2.1 Resampling (PREREG §3.1, §3.2, A2)
- **Outer**: `RepeatedStratifiedKFold(5, 5, random_state=2026)` trên toàn dataset; `repeat r` = fold 5r..5r+4
  (`outer_fold_id` = 5r + fold). Outer-test luôn đầy đủ.
- **DS-18** (A2): training pool = subsample phân tầng `min(n_outer_train, 2000)`, `random_state = 2026 + outer_fold_id`.
  n-sweep của DS-18 lấy từ pool 2000 này (lồng nhau).
- **n-sweep** (B8): n ∈ {50, 100, 200, full}; n < full: subsample phân tầng cỡ n từ training pool,
  `random_state = 3000 + 100·outer_fold_id + sub`, sub ∈ {0, 1, 2} (3 subsample seed/fold); **giống hệt giữa mọi arm**
  (ghép cặp). n = full: toàn bộ pool (1 "sub"). Mọi dataset có outer-train ≥ 234 > 200.
- **Inner**: `StratifiedKFold(5, shuffle=True, random_state=2026 + outer_fold_id)` **chỉ trên tập train (đã subsample)**.
  Mỗi config của arm được fit trên 5 inner split, early stopping theo focal loss trên inner-val (patience 20, ≤ 223 epoch).
  Config chọn theo **mean inner-val AUROC** (hoà → config đầu theo thứ tự lưới). Ngưỡng = argmax balanced accuracy
  (= Youden) trên OOF inner của config được chọn. **Refit** trên toàn tập train với số epoch = median(best epoch của 5
  inner fit), không dùng val; đánh giá một lần trên outer-test.
- **Preprocessing** fit trong từng tập train (inner-train khi tuning, toàn tập train khi refit): nominal → impute mode +
  one-hot (level của train; level lạ → toàn 0); cột khác → impute median (nhị phân: mode) + missing indicator nếu tỉ lệ
  thiếu trong train > 5% (PREREG §3.1); sau đó **pipeline chiếu gốc của KQML** (`src.kqml.features.FeaturePipeline`:
  scaler + PCA(7) + FA(7) + LDA(1), x·cos x, ×0.502π). Với ILPD điều này chỉ khác C00 ở cách impute 4 giá trị A/G
  (median thay IterativeImputer).

### 2.2 Model và huấn luyện (KAN cố định)
x → KAN([d, 16, 8, 1], grid 7, k 3; như `HybridModel(backbone='kan', kan_fast=True)`) → z → **link g(z)** → Linear(1→1)
→ sigmoid. Focal loss (α 0.3, γ 1) + ENS class weight đúng như `src.kqml.train` (`batch_mean_bug`, F-006), Adam,
batch 32. Learning rate của KAN + fc_out = 1e-3 (gốc) ở **mọi** arm; chỉ tham số của link có `head_lr` riêng.
KAN init, fc_out init và thứ tự batch giống hệt giữa các arm (seed `1000·rep + 10·fold + sub`; head init dùng generator
riêng), nên khác biệt giữa arm chỉ đến từ link.

### 2.3 Arms
| arm | link g(z) | tham số link | siêu tham số tune |
|---|---|---|---|
| (a) `pqc` | mạch gốc 1 qubit: QAOAEmbedding(13 lớp, local_field Y) + BasicEntanglerLayers(2×1, RX), ⟨Z⟩ | 15 (dim ảnh 14, F-009) | head_lr |
| (b) `fourier_full` | c0 + Σ_{k≤14} a_k cos kz + b_k sin kz (= C01) | 29 | head_lr × λ (L2 đồng nhất) |
| (c) `fourier_parity` | cos φ·E(z) + sin φ·O(z); E chuỗi cosin bậc ≤ 14 (α_0..14), O chuỗi sin (β_1..14), φ học | 30 | head_lr × λ (L2 trên α_{≥1}, β) |
| (d) `fourier_map` | như (b), penalty Σ_j (w c_j)² / Σ_j, Σ_j = E_θ[c_j(θ)²] của PQC tại init (Monte-Carlo 10⁴, `spectrum_prior.json`), chuẩn hoá mean 1; init hệ số theo √Σ_j | 29 | head_lr × λ (thang prior) |
| (e) `kan_only` | identity (= C02) | 0 | — (1 config) |
| (opt) `fourier_mapshuf` | như (d) với Σ_j hoán vị cố định (control của H-P03 §11) | 29 | head_lr × λ |

Ghi chú kỹ thuật (quan trọng khi đọc kết quả):
1. **Penalty đặt trên hệ số hiệu dụng thang logit w·c** (w = trọng số fc_out). Nếu chỉ phạt c, optimizer có thể thu
   nhỏ c và phóng to w, làm L2 vô hiệu. Hằng số c0/α_0 không bị phạt (trùng bias).
2. **PQC được mô phỏng bằng vector Bloch thực (`heads.PQCBloch`)** — cùng mạch, cùng tham số và phân phối init với
   `src.kqml.models.PQCSim`/PennyLane TorchLayer; `heads.check_pqc_bloch()` cho sai khác giá trị và gradient = 0
   (trùng bit ở float32, 10 lần rút) và nhanh hơn PQCSim ~3×. `src/` không bị sửa.
3. **Arm parity, về mặt tập hợp, bằng đúng lớp FourierLink bậc 14 đầy đủ** (với φ ∉ {0, π/2, …}, mọi (A_k, B_k) đều
   viết được thành (cos φ α_k, sin φ β_k)). Khác biệt với (b) chỉ ở tham số hoá + hình học của penalty + động lực tối
   ưu — đúng như họ cha {cos φ E + sin φ O} của `theory/PROOF_F009_parity.md` §3. Họ ràng buộc thật sự (dim 14, ràng
   buộc Bloch) chính là arm (a).
4. Prior phổ (`spectrum_prior.json`, 2.9 s, kiểm khớp PQCSim ≤ 6.4e-7): E[a_k² + b_k²] giảm từ 1.5e-1 (k = 1) xuống
   2.6e-6 (k = 14) — khớp O-001. Mean ≈ 0 (|mean| ≤ 4e-3, do φ đều). E[w²] = 1 với xavier 1×1 nên Σ của w·c = Σ của c.
   Σ là của **init**, không phải sau train (confounder H-P03 §16).
5. Quan sát khi hiệu chỉnh (1 split, không phải kết quả): latent z của KAN có std ≈ 0.1–0.6, tức link hoạt động trên
   một đoạn ngắn quanh 0 — tần số cao gần như không được dùng; với head_lr = 1e-3 và early stopping ở ~15–40 epoch,
   tham số link gần như đứng yên ở init. Vì vậy head_lr được tune cho **mọi** link arm (cả PQC và Fourier đều nhạy:
   DS-08 n=100, PQC 0.734 → 0.800, Fourier full 0.738 → 0.779 khi head_lr 1e-3 → 1e-2; trung bình 5 inner fold, fold 0).

### 2.4 Ngân sách tuning (đã chọn: K = 6 config / link arm)
- PREREG §3.1: development dùng 20 cấu hình random search; A3 cho phép ≥ 3 chỉ ở Stage II synthetic. Ở đây chọn
  **K = 6, bằng nhau giữa (a)–(d) (và mapshuf)**; `kan_only` không có siêu tham số link (1 config).
  - `pqc`: head_lr ∈ logspace(−3, −1, 6) = {1e-3, 2.5e-3, 6.3e-3, 1.6e-2, 4.0e-2, 1e-1}.
  - `fourier_*`: head_lr ∈ {1e-3, 1e-2, 1e-1} × λ ∈ {1e-2, 1}. (Hiệu chỉnh trên 1 split DS-01/DS-08: λ ≤ 1e-3 không
    đổi gì; λ = 10 làm sụp link; λ ∈ [1e-2, 1] là vùng có tác dụng.)
- Lý do không dùng 20: chi phí ~3.3× K = 6 (≈ 330 CPU-h, §6.2), trong khi X-3 được lên ~40 CPU-h. K = 6 là mức nhỏ nhất cho phép lưới
  (head_lr × λ) có ≥ 2 mức λ mà vẫn bằng ngân sách PQC. **Đây là lệch khỏi PREREG §3.1 (20 cấu hình) cho đánh giá
  development → phiên chính cần ghi addendum (A4) trước khi chạy**, hoặc đổi `CFG["K"] = 20` trong `run.py`
  (lưới Fourier khi đó 4 head_lr × 5 λ; PQC 20 head_lr).
- Vì tuning lồng trong inner CV, chênh lệch ngân sách (kan_only 1 vs 6) không gây lạc quan hoá ước lượng outer; nó chỉ
  có thể giúp arm có nhiều config hơn.

## 3. Metrics và output
`runs/<dataset>_<arm>_n<n>_r<repeat>.jsonl`, một dòng / (fold, sub): AUROC (chính), Brier, log-loss,
balanced accuracy tại ngưỡng inner (`bacc`) và tại 0.5, AUPRC, ECE 15 bin equal-mass, ngưỡng, config được chọn + điểm
inner của mọi config (mean/OOF AUROC, val loss, best epoch), số epoch refit, hệ số Fourier hiệu dụng của link đã train
(`link_coef`, 29 số, thang logit — cho phân tích "khoảng cách giữa link" của H-P03), thống kê z trên test,
`fit_seconds` (CPU-s cộng mọi fit), `wall_seconds`, `cfg_hash`. Resumable: (fold, sub) đã có dòng bị bỏ qua; inner fit
đã xong được cache ở `runs/cache/<unit>.inner.jsonl` (không collect).

## 4. Phân tích (`aggregate.py` → `summary.md`, `summary_contrasts.json`)
Trung bình 3 subsample seed trong mỗi outer fold trước, rồi ghép cặp qua 25 outer fold. Contrast (Δ = A − B):
`pqc − fourier_full`, `pqc − fourier_parity`, `fourier_parity − fourier_full` (họ H-P01); `pqc − fourier_map`,
`fourier_map − fourier_full`, `fourier_map − fourier_mapshuf` (họ H-P03); `pqc − kan_only` (control).
Nadeau–Bengio: var = s²(1/J + n_test/n_train), df = J − 1, **n_train = cỡ tập train thực dùng** (n, hoặc pool) — bảo
thủ ở n nhỏ; sensitivity với n_train = pool đầy đủ (`CI90 (NB n_pool)`). CI 95% + CI 90%, TOST ±δ_R = 0.02,
test hiệu ứng tối thiểu |Δ| > δ_R; Holm trong họ = hypothesis × dataset (theo yêu cầu X-3); biến thể PREREG §4.4
(hypothesis × vùng dữ liệu) báo cáo kèm.

## 5. Decision rules (chép nguyên từ X-3 / H-P01..H-P03; `aggregate.py` in ra tự động)
- **X-3**: TOST ±δ_R đạt ở mọi n có CI đủ hẹp ⇒ RQ\*-1q đóng (finding mới, không đầu tư thêm). PQC − Full > δ_R ở
  n ≤ 100 (p_Holm < 0.05) ⇒ mở H-P02 (iteration 2) và xem MAP arm (H-P03).
- **H-P01** — xác nhận: TOST ±δ_R đạt (90% CI trong ±0.02) cho PQC vs mỗi FourierLink ở mọi n mà CI đủ hẹp, trên
  ILPD **và** ≥ 1 development dataset; n có CI quá rộng báo cáo "không kết luận". Bác bỏ: ở bất kỳ n nào,
  |Δ| > δ_R với p_Holm < 0.05 (họ: 3 contrast × 4 n × dataset).
- **H-P02** (chỉ khi H-P01 bị bác bỏ ở n nhỏ; arm Random14/Deg7/tanh-bound **không** có trong E044) — xác nhận: TOST
  giữa PQC và Random14/Deg7 ở n ≤ 100 **và** PQC − Full > 0 với p_Holm < 0.05; bác bỏ: PQC − Random14 > δ_R.
- **H-P03** — xác nhận: TOST ±δ_R (MAP vs PQC) ở mọi n; và MAP − Shuffled-Σ > 0 khi PQC − L2 > 0. Bác bỏ:
  PQC − MAP > δ_R với p_Holm < 0.05 ở ≥ 1 n.
- "CI đủ hẹp" được hiện thực hoá là nửa độ rộng CI 90% < δ_R (điều kiện cần để TOST có thể đạt).

## 6. Smoke test và chi phí

### 6.1 Smoke (đúng code của sweep; output ở `smoke/`, **không phải kết quả**, không dùng cho suy luận)
- `spectrum_prior.py`: 2.9 s; numpy simulator + DFT khớp `PQCSim` ≤ 6.4e-7. `heads.check_pqc_bloch()`: sai khác 0.
- 1 unit / arm: DS-08, n = 50, repeat 0 (15 (fold, sub), 4 worker) — tất cả chạy xong, `aggregate.py smoke` chạy được
  (`smoke/summary_smoke.md`, đánh dấu J = 5 < 25). Wall time (máy dùng chung với phiên khác, load 4→24 trên 4 lõi,
  nên chỉ mang tính tham khảo): kan_only 61 s, pqc 503 s, fourier_full 230 s, fourier_parity 278 s,
  fourier_map 405 s, fourier_mapshuf 537 s. Config được chọn phân bố trên cả lưới (không dồn về biên).
- Resume: xoá dòng kết quả → chạy lại chỉ refit từ cache; kết quả AUROC trùng bit giữa chạy 4 process và tuần tự
  (cũng sau khi đổi lịch submit — xem §8.10).

### 6.2 Chi phí (CPU-time của process, `cost_probe.py` → `smoke/cost_probe.jsonl`)
Đo 1 inner fit / config + 1 refit trên outer fold 0 / sub 0 cho mỗi (dataset, n, arm); ngoại suy
CPU/(fold, sub) = 5·Σ inner + refit; parity ≈ full, mapshuf ≈ map. **Đo dưới tải nặng** (load ≈ 24 trên 4 lõi) nên
có thể cao hơn máy sạch tới ~1.5–2× (so với đo đơn lẻ lúc tải thấp); một mẫu/ô nên nhiễu (số epoch early stopping).

CPU-phút / unit (pqc / fourier_full / fourier_map / kan_only):

| dataset | n = 50 | 100 | 200 | full |
|---|---|---|---|---|
| DS-01 | 6/4/3/1 | 15/11/13/3 | 9/12/9/2 | 14/9/9/1 |
| DS-08 | 9/7/11/2 | 12/6/9/1 | 34/14/19/3 | 12/6/7/1 |
| DS-17 | 9/6/6/1 | 11/7/11/2 | 16/10/16/2 | 13/10/11/1 |
| DS-18 | 36/14/15/2 | 26/14/20/2 | 59/22/28/3 | 48/25/37/4 |
| DS-19 | 21/13/14/2 | 35/14/16/2 | 43/17/19/2 | 9/7/7/1 |

Tổng (500 unit = 5 dataset × 5 arm × 4 n × 5 repeat, K = 6): **≈ 101 CPU-h** đo dưới tải (ước máy sạch ~60–100):
pqc 36.5, fourier_full 19.0, fourier_parity ~19.0, fourier_map 23.3, kan_only 3.2; + fourier_mapshuf (tuỳ chọn) ~23.
Theo dataset: DS-01 13.2, DS-08 15.5, DS-17 13.6, DS-18 36.0, DS-19 22.8. Unit lớn nhất: DS-18 n=200 pqc ≈ 59
CPU-phút (≈ 15–20 phút trên 4 lõi). Với K = 20 (PREREG): ×(101/31) ≈ 3.3 ⇒ **~330 CPU-h** — không vừa ngân sách.

**So với kế hoạch**: X-3 được lên ~40 CPU-h (ước của H-P01: 3 arm × 2 dataset, không tính inner CV). Thiết kế đầy đủ
vượt ~2.5×. Đề xuất chạy theo **2 giai đoạn**: (A) DS-01 + DS-08, 5 arm ≈ **29 CPU-h** — đủ cho quy tắc H-P01/X-3
("ILPD **và** ≥ 1 development dataset"); (B) DS-17, DS-19, DS-18 ≈ 72 CPU-h — chạy sau khi đọc (A) hoặc nếu (A) không
kết luận / cần robustness (phiên chính quyết định). Không chọn gì từ kết quả test của (A) cho (B): thiết kế (B) đã cố định ở đây.

## 7. Manifest entry đề xuất (YAML, chép vào `configs/experiment_manifest.yaml` — agent không sửa `configs/`)
`datasets/` và `data/external/` không nằm trong bundle mặc định (`src, scripts/orchestration/job_entry.py, data/raw, env`);
DS-01 đọc `data/raw` + `src.kqml.data` (đã có trong bundle). pennylane không cần cho đường chạy (PQC = `PQCBloch`), nhưng
giữ pip giống mặc định/E011 cho nhất quán. `units_per_job: 5` gói 5 repeat của cùng (dataset, arm, n) (thứ tự matrix).

```yaml
  E044_rq1q_closure_A:  # X-3 stage A: close RQ*-1q under control (H-P01, H-P03; H-P02 trigger) on ILPD drop18 + DS-08
    phase: P7.1 (Stage II, exploratory + development real data)
    hypotheses: [H-P01, H-P02, H-P03, H-S01]
    decision_rule: "aggregate.py: paired Nadeau-Bengio over 25 outer folds per (dataset, n); TOST +-0.02 (90% CI) PQC vs each FourierLink; |d|>0.02 with p_Holm<0.05 rejects H-P01; PQC-Full>0.02 at n<=100 (p_Holm<0.05) triggers H-P02; report, do not select"
    priority: 43
    command: python experiments/E044_rq1q_closure/run.py {dataset} {arm} {n} {rep} {cpu}
    matrix:
      dataset: [DS-01, DS-08]
      arm: [pqc, fourier_full, fourier_parity, fourier_map, kan_only]
      n: ["50", "100", "200", full]
      rep: [0, 1, 2, 3, 4]
    units_per_job: 5
    bundle_extra: [datasets/__init__.py, datasets/loaders.py, data/external/DS-08_HeartDisease_Cleveland,
                   experiments/E044_rq1q_closure/run.py, experiments/E044_rq1q_closure/heads.py,
                   experiments/E044_rq1q_closure/spectrum_prior.json]
    collect: ["experiments/E044_rq1q_closure/runs/*.jsonl"]
    seed_collected: true
    pip: [torch==2.9.1+cpu, --extra-index-url, "https://download.pytorch.org/whl/cpu", pykan==0.2.8,
          pennylane==0.42.3, scikit-learn==1.7.1]
    est_min_per_unit: 5      # wall minutes on a 4-core slot (≈ 12 CPU-min/unit average; DS-18 units up to ~60 CPU-min)
    timeout_min: 300

  E044_rq1q_closure_B:  # X-3 stage B: remaining development datasets (same design, fixed before stage A results)
    enabled: false          # main session enables after reviewing stage A (or immediately if budget allows)
    phase: P7.1 (Stage II, development real data)
    hypotheses: [H-P01, H-P02, H-P03, H-S01]
    decision_rule: "as E044_rq1q_closure_A"
    priority: 39
    command: python experiments/E044_rq1q_closure/run.py {dataset} {arm} {n} {rep} {cpu}
    matrix:
      dataset: [DS-17, DS-19, DS-18]
      arm: [pqc, fourier_full, fourier_parity, fourier_map, kan_only]
      n: ["50", "100", "200", full]
      rep: [0, 1, 2, 3, 4]
    units_per_job: 5
    bundle_extra: [datasets/__init__.py, datasets/loaders.py, data/external/DS-17_Colon_NCCTG,
                   data/external/DS-18_FLChain_Olmsted, data/external/DS-19_HeartDisease_Hungarian,
                   experiments/E044_rq1q_closure/run.py, experiments/E044_rq1q_closure/heads.py,
                   experiments/E044_rq1q_closure/spectrum_prior.json]
    collect: ["experiments/E044_rq1q_closure/runs/*.jsonl"]
    seed_collected: true
    pip: [torch==2.9.1+cpu, --extra-index-url, "https://download.pytorch.org/whl/cpu", pykan==0.2.8,
          pennylane==0.42.3, scikit-learn==1.7.1]
    est_min_per_unit: 8
    timeout_min: 420
```
Control H-P03 (Σ xáo trộn): thêm `fourier_mapshuf` vào `arm` (A: +~4 CPU-h; A+B: +~23 CPU-h) — cần cho tiêu chí thứ hai
của H-P03 ("MAP − Shuffled-Σ > 0 khi PQC − L2 > 0"); không có trong đề xuất mặc định vì chi phí.
Kiểm tra trước khi submit: `orch.py plan` (100 job cho A+B), commit trước (bundle sạch), cache `runs/cache/` không collect.

## 8. Vấn đề mở / lệch cần phiên chính quyết định
1. **Ngân sách tuning K = 6 ≠ PREREG §3.1 (20) cho development** → cần addendum (A4) trước khi chạy, hoặc đặt
   `CFG["K"] = 20` (~330 CPU-h). A3 chỉ miễn cho Stage II synthetic.
2. **Chi phí vượt X-3 (~40 CPU-h)**: đầy đủ ~101 CPU-h (đo dưới tải); đề xuất 2 giai đoạn (§6.2).
3. **Họ Holm**: yêu cầu X-3 = hypothesis × dataset (cột chính); PREREG §4.4 nói hypothesis × *vùng dữ liệu* — cả hai được
   báo cáo; cần chọn một cho claim.
4. **Hiệu chỉnh Nadeau–Bengio khi subsample**: chính = n_train thực (n), rất bảo thủ ở n = 50 (n_test/n ≈ 1.2–2.2);
   sensitivity = pool đầy đủ. Lựa chọn này quyết định nhiều ô "không kết luận" ở n ≤ 100.
5. **Missing indicator** (> 5% trong train, PREREG §3.1) được thêm — khác E020 (không thêm để tránh missingness mang tín
   hiệu nhãn). Ảnh hưởng chủ yếu DS-18 (creatinine 17%), DS-19 (chol 7.5%); giống nhau ở mọi arm nên không lệch contrast.
6. **Arm parity = lớp FourierLink đầy đủ về tập hợp** (§2.3 ghi chú 3): contrast parity − full chỉ đo hiệu ứng tham số
   hoá/penalty, không phải ràng buộc lớp hàm. Ràng buộc thật (dim 14) là chính PQC. Nếu muốn họ con ràng buộc cổ điển
   (ví dụ thêm ràng buộc Bloch E² + O² ≤ 1, hoặc tanh-bound) — thuộc H-P02, chưa cài.
7. **Prior MAP từ phân phối init** (U[0, 2π]), không phải phân phối sau train (H-P03 §16); thang λ tune trong inner CV.
8. `kan_only` có 1 config (không có siêu tham số link); tuning lồng nên không gây lạc quan hoá, chỉ bất lợi cho kan_only.
9. **n = 50**: inner-val ≈ 10 dòng (DS-18: ~1 ca dương/fold) → early stopping và chọn config rất nhiễu; refit dùng median
   best epoch. Ngưỡng BA lấy từ OOF gộp của 5 inner model rồi áp cho model refit (xấp xỉ chuẩn).
10. Thay đổi code sau smoke (không đổi số): (i) lịch submit inner fit dần (≤ 2·cpu đang chạy) để refit chạy ngay và
    dòng kết quả được ghi dần (trước đó refit xếp sau mọi inner fit → job bị timeout không để lại dòng nào);
    (ii) ghi thêm `cpu_seconds`; (iii) clone state dict thay deepcopy. Đã kiểm: AUROC trùng bit với smoke.
    Dòng smoke không có `cpu_seconds` (cột thời gian smoke = wall trong worker).
11. `patience = 20`, `max_epochs = 223`, head_lr và lưới λ được chọn từ hiệu chỉnh trên **fold 0 / sub 0 của outer
    repeat 0** (DS-01, DS-08, DS-19; chỉ inner-val, không nhìn outer-test). Cùng phạm vi dữ liệu với sweep —
    nhìn trước ở mức "dải siêu tham số", cần khai báo trong addendum.
12. Arm H-P02 (Random14 subspace, Deg7, tanh-bound) **chưa cài** — chỉ chạy nếu trigger H-P02 bật.
13. Timing của Kaggle chưa đo; `est_min_per_unit`/`timeout_min` là ước theo CPU-time local.

## 9. Kết quả (2026-12-10; `aggregate.py` → `summary.md`; phân tích phụ ở cuối mục đánh dấu post-hoc)

### 9.1 Quyết định theo quy tắc khai báo trước (§5, A4)
| Quy tắc | Kết quả |
|---|---|
| H-P01 (TOST ±0.02 PQC vs mỗi FourierLink, mọi n có CI đủ hẹp, ILPD **và** ≥ 1 development) | **không kết luận**: không bác bỏ (0/60 contrast PQC − Fourier có \|Δ\| > δ_R với p_Holm < 0.05; p thô nhỏ nhất 0.21), nhưng cũng không xác nhận — với NB bảo thủ (n_train = n) nửa độ rộng CI 90% ≥ 0.023 ở mọi ô, nên TOST không thể đạt. DS-08 n=200: CI 90% [−0.024, +0.023] (sát margin). |
| X-3 / RQ\*-1q | **chưa đóng theo quy tắc hình thức** (thiếu power cho TOST); về thực chất: không có dấu hiệu nào PQC khác FourierLink |
| Trigger H-P02 (PQC − Full > δ_R ở n ≤ 100, p_Holm < 0.05) | **không** — Δ(PQC − Full) ở n ≤ 100 nằm trong [−0.000, +0.041], không ô nào có ý nghĩa ⇒ arm Random14/Deg7/tanh-bound không chạy |
| H-P03 (MAP ≡ PQC ở mọi n; MAP − Σ xáo trộn > 0) | **chưa xác nhận**: PQC − MAP trong [−0.052, +0.022], không ý nghĩa, TOST không đạt; MAP − mapshuf trong [−0.009, +0.019], TOST đạt duy nhất ở DS-08 n=200 ⇒ hình dạng prior phổ không có tác dụng đo được |

### 9.2 Kết quả chính (AUROC, trung bình 25 outer fold)
- **PQC ≈ FourierLink**: \|Δ\| giữa PQC và FourierLink đầy đủ ≤ 0.046 ở cả 20 ô (5 dataset × 4 n), dấu không nhất quán (Δ thô từ −0.046 (DS-18 full) tới +0.041 (DS-18 n=50)); tương tự với parity và MAP. Với sensitivity NB n_pool, CI 90% hẹp hơn (DS-08 n=200 [−0.022, +0.022]; DS-19 n=100 [−0.022, +0.026]) nhưng vẫn chưa nằm gọn trong ±0.02.
- **KAN-only (bỏ link) tốt nhất ở 20/20 ô**, hơn link tốt nhất +0.011…+0.060 (trung bình +0.028); PQC − KAN-only âm ở 20/20 ô (−0.012…−0.068). Riêng từng ô không qua Holm (NB bảo thủ); CI 90% NB loại 0 ở 3 ô (DS-08 n=200, DS-18 full, DS-19 n=200). Contrast này là control đã khai báo; mẫu hình 20/20 là quan sát mô tả, không phải kiểm định khai báo trước (Wilcoxon qua 4 dataset development không thể < 0.125, §4.2).
- Thứ hạng của PQC trong 6 arm: 2–6 (không ổn định) — không có chế độ n nào PQC nhất quán đứng đầu.
- Metric phụ (Brier): PQC thấp hơn FourierLink đầy đủ ở 14/20 ô (vd. DS-08 full 0.179 vs 0.193; mô tả, chưa kiểm định) nhưng cao hơn KAN-only ở 16/20 ô (4 ô còn lại: DS-17, chênh ≤ 0.002) ⇒ không có lợi thế phụ so với baseline cùng kiến trúc.
- DS-18 (FLChain) n ≤ 200: CI NB rất rộng (±0.15…±0.56) vì n_test/n_train lớn (pool 2000, test ~1580); kết luận DS-18 dựa chủ yếu vào n = full.

### 9.3 Diễn giải
1. Trên dữ liệu thật development, link 1 qubit không mang lợi ích ở bất kỳ n nào so với FourierLink cổ điển cùng bậc — nhất quán với F-009 (PQC là họ con ~14 chiều của FourierLink) và F-010 (ILPD). Prior phổ của PQC (H-P03) không có tác dụng đo được.
2. Mọi link 1-D (lượng tử hay cổ điển) đặt sau KAN đều làm **giảm** AUROC so với bỏ link: latent z của KAN đã là bộ phân loại tốt; link tuần hoàn thêm phi tuyến trên đoạn hẹp của z và tăng phương sai khi tune head_lr. Thành phần "lượng tử" trong KQML-Liver không chỉ bỏ được (F-010) mà còn có hại nhẹ, nhất quán qua 5 dataset.
3. Hạn chế: K = 6 cấu hình (A4); KAN-only 1 cấu hình (bất lợi cho nó, nên hướng kết luận 2 là bảo thủ); NB với n_train = n rất bảo thủ ở n nhỏ; một kiến trúc KAN cố định (của KQML gốc).
