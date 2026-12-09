# E021: Kiểm chứng synthetic benchmark (oracle F4 + EBM sanity)

- Phase: P4.5. Gate: G1-F4. Hypotheses phục vụ: H-S03, H-S04, H-S05 (chưa kiểm chứng; E021 không test chúng).
- Code: `benchmarks/synthetic/` (đặc tả: `benchmarks/BENCHMARK_SPECIFICATION.md`).
- Chạy (từ gốc repo, 1 thread): `.venv/bin/python experiments/E021_synthetic_oracle/run.py`
- Config/seed: `config.json` (structure seeds 0–4; MC seed 2021+seed; test data_seed 100000+seed). Log: `run.log`. Kết quả: `results.json`.
- Env: py3.11.18, numpy 2.2.6, scipy 1.17.1, sklearn 1.7.1, interpret 0.7.8; **pytest 9.2.0 được cài thêm vào `.venv`**
  (`VIRTUAL_ENV=.venv uv pip install pytest`). Wall-clock 621 s (~0.17 CPU-giờ, 1 core).
- Trạng thái: ✅ done. **F4: PASS** (unit tests pass + oracle recall ≥ 0.9 ở mọi họ có tương tác).

## (a) Unit tests
`python -m pytest benchmarks/synthetic -q -p no:cacheprovider` → **80 passed** (41.6 s). Bao gồm: factor mean 0 / var 1
(scipy `quad` độc lập); mỗi term là thành phần ANOVA thuần (E[term | x_{−v}] = 0, sai số ≤ 1e-9); Gram matrix QMC 2^15
≈ diag(share); share tổng = 1 (1e-12); MC fANOVA khớp share giải tích; tất định theo seed; mẫu lồng nhau theo n;
prevalence/label flip, MCAR/MAR, Spearman của copula, redundant, regression noise; estimator đúng trên hàm có đáp án đóng.

## (b) Oracle F4
Oracle = hàm thật noise-free trên link scale, coi như hộp đen; hàng tham chiếu = chính `task.X_full` của họ (n hàng,
n = 100 với `small_n_pairwise`); MC N = 2000; H-statistic n = 120. Estimator chính: TII (superset) vs `edges_superset`,
top-k với k = |E|. Trung bình (min) qua 5 seed:

| Họ | \|E\| (chance recall@k) | TII recall | Pure (pick-freeze) recall | H² unnorm recall | TII + nhiễu đánh giá 10% sd | TII trên thang xác suất | Bộ ba (TII) | Spearman(TII, share thật), mọi cặp |
|---|---|---|---|---|---|---|---|---|
| chain | 7 (0.16) | 1.00 (1.00) | 1.00 | 1.00 | 1.00 | 1.00 | — | 0.63 |
| correlated_pairwise | 3 (0.07) | 1.00 (1.00) | 1.00 | 1.00 | 1.00 | 1.00 | — | 0.45 |
| dense_weak | 28 (0.42) | 1.00 (1.00) | **0.95 (0.89)** | 1.00 | 1.00 | 1.00 | — | 0.88 |
| irrelevant_heavy | 3 (0.004) | 1.00 (1.00) | 1.00 | 1.00 | 1.00 | 1.00 | — | 0.17 |
| mixed_messy | 5 superset / 3 pure (0.11) | 1.00 (1.00) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.55 |
| pairwise_sparse_high | 3 (0.07) | 1.00 (1.00) | 1.00 | 1.00 | 1.00 | 1.00 | — | 0.46 |
| pairwise_sparse_low | 3 (0.07) | 1.00 (1.00) | 1.00 | 1.00 | 1.00 | 1.00 | — | 0.46 |
| parity3 | 3 superset / 0 pure (0.11) | 1.00 (1.00) | n/a | n/a (max H² share 0.03) | 1.00 | 1.00 | 1.00 | 1.00 |
| small_n_pairwise | 2 (0.13) | 1.00 (1.00) | 1.00 | 1.00 | 1.00 | 1.00 | — | 0.60 |
| star | 6 (0.13) | 1.00 (1.00) | 1.00 | 1.00 | 1.00 | 1.00 | — | 0.62 |
| xor_pairwise | 2 (0.07) | 1.00 (1.00) | 1.00 | 1.00 | 1.00 | 1.00 | — | 1.00 |

Thêm: AUROC xếp hạng TII = 1.00 ở mọi họ; MAE share TII ≤ 0.009 (`small_n_pairwise`, pool 100 hàng), ≤ 0.004 ở các họ
còn lại; dấu synergy (ρ_syn, các cặp |ρ| > 0.2) khớp 100%. Spearman trên mọi cặp thấp ở họ thưa chỉ vì đa số cặp có share 0
(ties), không phải lỗi xếp hạng. Họ cộng tính: TII lớn nhất ~1e-32 (bằng 0 chính xác). Normalised H² cũng đạt recall 1.00
**sau khi sửa** lỗi 0/0 (xem dưới).

**Diễn giải trung thực.** Với f không nhiễu, TII của cặp không tương tác = 0 chính xác ⇒ recall = 1 gần như theo cấu tạo.
Vì vậy F4 xác nhận *pipeline* (ground truth ↔ estimator ↔ chỉ số sau hoán vị ↔ tín hiệu đủ lớn so với nhiễu MC), **không**
xác nhận rằng tương tác học được từ n mẫu nhiễu. Hai điểm không tầm thường:
1. Estimator pure (pick-freeze) có nhiễu MC: `dense_weak` (28 cạnh, ~1.07% mỗi cạnh) recall 0.95, min 0.89 < 0.9 ở 1 seed.
   Không phải tiêu chí F4 (estimator chính là TII), nhưng nghĩa là: với tương tác yếu, dùng TII/H hoặc tăng N.
2. **Lỗi đã phát hiện và sửa trong lúc chạy**: lần chạy đầu, normalised H² cho recall 0.00–0.86 *ngay trên f thật* vì với cặp
   hai feature không liên quan, tử và mẫu đều là sai số làm tròn (~1e-30) và tỉ số vô nghĩa xếp trên cạnh thật. Đã thêm
   guard (H² := 0 khi mẫu ≤ 1e-10 × thang PD) + test; `results.json` hiện tại là lần chạy lại với code cuối (các số khác
   không đổi; mọi phần đều tất định).

Thang xác suất (họ cộng tính): link logistic tạo `nonadditive_share` 0.050 (`additive_linear`) và 0.091 (`additive_smooth`,
min 0.012) trên σ(η), dù logit cộng tính tuyệt đối ⇒ đo tương tác trên đầu ra xác suất của PQC sẽ thấy tương tác giả.
Ở các họ có tương tác, cạnh thật vẫn đứng đầu trên thang xác suất (recall 1.00) với s = 2; điều này không được đảm bảo khi
main effect mạnh hơn.

Tương quan (`correlated_pairwise`): oracle interventional vẫn recall 1.00, nhưng `additive_r2_joint` tối đa 0.51: khoảng
một nửa variance của mỗi term tương tác trùng với hàm cộng tính trên manifold dữ liệu (không định danh được từ dữ liệu).

## (c) EBM sanity (5 seed, n_train 1000, test 5000 mẫu mới cùng cấu trúc)
EBM `outer_bags=8, n_jobs=1`; additive = `interactions=0`, pairwise = `interactions=10`.

| Họ | Bayes AUROC | EBM additive | EBM pairwise | Δ (pair − add), mean ± sd | pair > add | Kỳ vọng | Kết quả |
|---|---|---|---|---|---|---|---|
| additive_smooth | 0.862 | **0.825** | 0.821 | −0.0045 ± 0.0044 | 1/5 | add ≥ pair | đúng hướng (add ≥ pair 4/5 seed; t-test p = 0.085, Wilcoxon p = 0.125: chênh nhỏ, không có ý nghĩa với 5 seed) |
| pairwise_sparse_low | 0.860 | 0.681 | **0.801** | +0.120 ± 0.009 | 5/5 | pair > add | đúng |
| xor_pairwise | 0.864 | 0.499 | **0.857** | +0.358 ± 0.010 | 5/5 | add ≈ 0.5, pair cần thiết | đúng |
| parity3 | 0.953 | 0.504 | 0.500 | −0.004 ± 0.008 | 1/5 | cả hai ≈ 0.5 (EBM không có bậc 3) | đúng: thất bại dự kiến của mô hình chỉ có pairwise |

Với 5 seed, Wilcoxon hai phía không thể đạt p < 0.0625 (giá trị ở hai họ pairwise); paired t-test p < 1e-5.
Khôi phục của EBM-pairwise (pair importance và TII trên logit của EBM): recall/F1/AUROC = 1.00 ở `pairwise_sparse_low` và
`xor_pairwise`; ở `parity3` TII-recall 0.00 (AUROC 0.38): EBM fit các cặp giả (nonadditive share 0.32) mà không có tín hiệu.
`nonadditive_share` ước lượng với N = 1000 có nhiễu ~±0.05 (EBM additive có giá trị âm tới −0.08) ⇒ chưa đủ chính xác
để định lượng tương tác giả nhỏ trên họ cộng tính; dùng N lớn hơn hoặc tổng TII.

## Hàm ý cho T-INT (I1/I2)
- Đo tương tác mô hình trên **logit**, với X_full của train; báo cáo chance level; dùng TII cho superset/bậc 3, H/EBM cho pure.
- `parity3` tách rõ capacity bậc 3 (light-cone, H-S04); `xor_pairwise` tách pairwise; `additive_*` là control tương tác giả.
- Topology khớp/không khớp: đồ thị ở chỉ số cột sau hoán vị (`gt.edges_*`); giữ số cạnh khi tạo topology không khớp.
- `correlated_pairwise`: khôi phục kém của mô hình học có thể là hệ quả định danh, không phải lỗi mô hình.

## Đăng ký (cần agent commit thêm vào `experiments/EXPERIMENT_REGISTRY.md`; agent này không được ghi ngoài benchmarks/ và E021/)
| E021 | Synthetic benchmark validation: unit tests + oracle interaction recovery (F4) + EBM add vs pairwise sanity | P4.5 | G1-F4; H-S03/H-S04/H-S05 (công cụ) | ✅ done | py3.11 pinned + pytest 9.2.0, interpret 0.7.8 | 0–4 (structure), 2021+s (MC), 100000+s (test) | ≈ 0.17 | 80/80 tests; oracle TII recall 1.00 ở 11/11 họ có tương tác; EBM: pair−add +0.120 (sparse_low), +0.358 (XOR), −0.004 (additive), −0.004 (parity3, cả hai ≈ 0.5) | `E021_synthetic_oracle/` |
