# `benchmarks.synthetic`: synthetic benchmark có ground-truth functional ANOVA (P4.5)

Đặc tả đầy đủ (định nghĩa, công thức, giới hạn): [`../BENCHMARK_SPECIFICATION.md`](../BENCHMARK_SPECIFICATION.md).
Kiểm chứng (G1-F4): [`experiments/E021_synthetic_oracle/`](../../experiments/E021_synthetic_oracle/).

## File
| File | Nội dung |
|---|---|
| `basis.py` | Hàm cơ sở 1-D (`legendre`, `fourier`, `spline`, `sigmoid`, `step`, `sign`, `abs`), mỗi hàm có mean 0 / variance 1 **chính xác** dưới U[-1,1]; các pool `linear, poly, low, smooth, high, monotone, step, sign, abs, mixed` |
| `generator.py` | `generate(spec, seed, data_seed)` → `Task` (X, y, X_full, eta, missing_mask, `gt: GroundTruth`); `DEFAULT_SPEC` liệt kê mọi tham số |
| `families.py` | 13 họ task có tên + rationale (`FAMILIES`, `make_task`, `list_families`) |
| `metrics.py` | Estimator model-agnostic (`fanova_mc`, `h_statistic`, `mixed_partial_fd`, `ebm_pair_importance`, `as_logit`, `with_eval_noise`) + metric khôi phục (`edge_recovery`, `triple_recovery`, `share_error`) |
| `test_generator.py`, `test_metrics.py` | Unit tests (80 test, ~45 s trên 1 core) |

## Cách dùng nhanh
```python
from benchmarks.synthetic.families import make_task, list_families
from benchmarks.synthetic import metrics as M

task = make_task("chain", seed=3)                 # tái lập hoàn toàn từ (family, seed)
X, y, gt = task.X, task.y, task.gt                # X có thể chứa NaN (missingness); task.X_full đầy đủ
test = task.sample(5000, data_seed=100_003)       # test set mới, cùng cấu trúc
small = make_task("chain", seed=3, n=100)         # mẫu lồng nhau: small.X == task.X[:100]
reg = make_task("pairwise_sparse_low", seed=0, task="regression", noise={"sd": 0.5})

gt.edges_superset, gt.edges_pure, gt.hyperedges   # đồ thị tương tác thật (chỉ số cột của X)
gt.pair_strength("superset"), gt.shares           # variance share chính xác
gt.f(X_full), gt.link(X_full), gt.proba(X_full)   # hàm thật (noise-free) trên link scale

# đo tương tác của một mô hình đã fit (PHẢI dùng link scale cho classifier)
f_hat = M.as_logit(model.predict_proba)           # hoặc ebm.decision_function
fa = M.fanova_mc(f_hat, task.X_full, n_mc=2000, seed=0)
rec = M.edge_recovery(fa.tii_pair, gt.edges_superset, gt.d, gt.pair_strength("superset"))
rec["recall"], rec["f1"], rec["auroc"], rec["ap"], rec["spearman_all"]
# chance level của recall@k khi xếp hạng ngẫu nhiên = |E| / C(d, 2)
```
Override bất kỳ khoá nào của `DEFAULT_SPEC` qua `make_task(name, seed, **overrides)` (deep-merge; `shares`
được thay toàn bộ ở mức family). Ví dụ: `pairs={"kind": "explicit", "edges": [[0, 1], [1, 2]]}`,
`basis={"pair": "high"}`, `correlation={"kind": "ar1", "rho": 0.5}`, `missing={"kind": "mcar", "rate": 0.2}`,
`prevalence=0.2`, `noise={"label_flip": 0.1}`, `permute=False`.

## Chạy test
```bash
VIRTUAL_ENV=.venv uv pip install pytest          # pytest 9.2.0 đã được cài vào .venv cho P4.5
.venv/bin/python -m pytest benchmarks/synthetic -q -p no:cacheprovider
```
(`-p no:cacheprovider` tránh tạo `.pytest_cache/` ở gốc repo.)

## Lưu ý khi dùng cho T-INT / T-MECH
- Cột của X được **hoán vị ngẫu nhiên theo seed** (`permute=True`): topology mạch "theo thứ tự chỉ số"
  không vô tình khớp đồ thị thật. Topology *khớp* phải được dựng từ `gt.edges_*` (oracle) hoặc từ đồ thị
  ước lượng trên train; topology *không khớp* nên giữ cùng số cạnh/bậc.
- Ground truth định nghĩa trên **link scale** và **X đầy đủ**; estimator cần hàm logit của mô hình.
- `fanova_mc`/`h_statistic` là *interventional*; với `correlated_pairwise` xem
  `gt.info["joint_diagnostics"]` (phần tương tác không định danh được on-manifold).
