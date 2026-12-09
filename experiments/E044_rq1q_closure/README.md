# E044 — X-3: đóng RQ\*-1q có kiểm soát (H-P01, H-P03; trigger H-P02)

| | |
|---|---|
| Trạng thái | **code + smoke xong; sweep CHƯA chạy** (phiên chính submit qua orchestrator). Chưa có kết quả khoa học nào. |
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
- Lý do không dùng 20: chi phí ước ~4.8× (bảng §5); toàn X-3 được lên ~40 CPU-h. K = 6 là mức nhỏ nhất cho phép lưới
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
(điền sau smoke — xem §6 bên dưới)

## 7. Manifest entry đề xuất
(xem bên dưới)

## 8. Vấn đề mở / lệch cần phiên chính quyết định
(xem bên dưới)
