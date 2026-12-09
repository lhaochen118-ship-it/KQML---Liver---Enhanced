# Benchmark Specification — Synthetic Interaction Benchmark (P4.5)

| | |
|---|---|
| Phiên bản | v1.0 (2026-12-09), code: `benchmarks/synthetic/` |
| Phase/Step | P4.5 (Master Plan v0.2); input cho G1-F4, T-INT (I1, I2), T-MECH (M2) |
| Hypotheses | H-S03 (spectral bias), H-S04 (light-cone/Conj-2), H-S05 (topology khớp ↔ sample efficiency) |
| Kiểm chứng | E021 (`experiments/E021_synthetic_oracle/`) — unit tests + oracle F4 + EBM sanity |
| Trạng thái | **đã kiểm chứng ở mức pipeline** (E021); chưa dùng để so sánh mô hình lượng tử |

## 1. Mục đích và nguyên tắc trung lập
Bộ task có **cấu trúc functional ANOVA biết trước** để hỏi: (i) module PQC có biểu diễn/học được lớp hàm
tương tác mà surrogate cổ điển cùng ngân sách không làm được không; (ii) topology entanglement khớp đồ thị
tương tác có cải thiện sample efficiency / interaction recovery không.

Trung lập: benchmark **không** được thiết kế để mô hình lượng tử thắng. Có họ task *ưu tiên mô hình cộng
tính/cổ điển* (`additive_linear`, `additive_smooth`, gần như `dense_weak`), họ *trung tính/khó cho mọi
mô hình* (`correlated_pairwise`, `mixed_messy`), họ *đòi hỏi tương tác* (`xor_pairwise`, `parity3`), họ
*tần số cao* có lợi cho Fourier features/cây hơn là mô hình có bias tần số thấp (`pairwise_sparse_high`).
Cột "favours" trong §5 là **kỳ vọng tiên nghiệm**, không phải kết quả.

## 2. Định nghĩa
**Reference distribution.** Mỗi feature có marginal U[-1,1]. Đo lường tham chiếu là **tích các marginal**
P⁰ = U[-1,1]^d (interventional). Khi các feature độc lập (mặc định), P⁰ trùng phân phối dữ liệu.

**Functional ANOVA (Hoeffding/Sobol).** Với X ~ P⁰, mọi f ∈ L² có khai triển duy nhất
f(x) = f₀ + Σ_{u≠∅} f_u(x_u) với E[f_u(X_u) | X_v] = 0 ∀ v ⊊ u. Các thành phần trực giao,
Var f = Σ_u σ²_u, σ²_u = Var f_u. *Variance share* của u: σ²_u / Var f.

**Tương tác.** Cặp (i,j) *tương tác* nếu ∃ u ⊇ {i,j} với σ²_u > 0. Phân biệt:
- *pure pairwise*: σ²_{ij} > 0 (thành phần bậc 2 thuần) → `gt.edges_pure`;
- *superset / total interaction*: Υ²_{ij} = Σ_{u⊇{i,j}} σ²_u > 0 → `gt.edges_superset` (2-section của mọi
  term bậc ≥ 2); một term 3-way {a,b,c} tạo 3 cạnh superset nhưng **không** có cạnh pure;
- *hyperedge*: term bậc ≥ 3 → `gt.hyperedges`.

**Synergy / antagonism.** Với mixed difference Δ_{ij}f(x,z) = f(x) − f(x_{i←z}) − f(x_{j←z}) + f(x_{ij←z})
(x, z độc lập ~ P⁰), định nghĩa signed index SI_{ij} = E[Δ_{ij}f · sign(x_i−z_i)·sign(x_j−z_j)] và bản
chuẩn hoá ρ_syn = SI_{ij}/√E[Δ²_{ij}] ∈ [−1, 1]. ρ_syn > 0: **synergy** (supermodular — tăng x_i có lợi
hơn khi x_j cao); ρ_syn < 0: **antagonism** (submodular). Với term a·φ_i(x_i)φ_j(x_j):
SI = a·m(φ_i)·m(φ_j), m(φ) = 2E[Xφ(X)] (đo tính đơn điệu). Với factor không đơn điệu (cos tần số cao,
U-shape) ρ_syn ≈ 0: synergy toàn cục *không xác định* dù tương tác mạnh — khi đó chỉ báo cáo độ mạnh.
Ground truth: `gt.info["pair_synergy"]`; ước lượng: `fanova_mc(...).signed_pair`.

**Thang đo.** Ground truth định nghĩa trên **link scale**: logit cho classification, giá trị trung bình
cho regression. Link logistic tự tạo tương tác trên thang xác suất (σ(a+b) không cộng tính) ⇒ mọi đo
lường tương tác của classifier phải dùng logit của xác suất dự đoán (`metrics.as_logit`).

## 3. Mô hình sinh dữ liệu (`generator.py`)
η(x) = b + s·f̃(x),  f̃(x) = Σ_t a_t Π_{v∈S_t} φ_{t,v}(x_v),  Σ_t a²_t = 1.
- Mỗi φ có E[φ(X)] = 0, E[φ²] = 1 dưới U[-1,1] **chính xác** (công thức đóng hoặc Gauss–Legendre tổng hợp
  chia tại knot/điểm gãy; với spline là chính xác tới sai số làm tròn). Mỗi tập biến S_t xuất hiện tối đa
  một lần. ⇒ Dưới P⁰ mỗi term là một thành phần ANOVA thuần với σ² = s²a²_t; **share chính xác = a²_t**,
  tổng = 1 theo cấu tạo (đã kiểm chứng số: E021(a), `test_terms_are_pure_anova_components`,
  `test_terms_orthogonal_qmc`).
- Regression: y = η + ε, ε ~ N(0, `noise.sd`²); Bayes R² = s²/(s²+sd²).
  Classification: y ~ Bernoulli(σ(η + ε)), ε ~ N(0, `noise.logit_sd`²); rồi lật nhãn với xác suất
  `noise.label_flip`. Intercept b giải bằng brentq trên mẫu tham chiếu 100k để prevalence (sạch) =
  `prevalence` (mất cân bằng lớp qua intercept).

### 3.1 Tham số (khoá của `DEFAULT_SPEC`)
| Nhóm | Khoá | Giá trị |
|---|---|---|
| Kích thước | `n`, `n_active`, `n_irrelevant`, `n_redundant`, `redundant_rho` | d = n_active + n_irrelevant + n_redundant |
| Main effects | `main` | `all` / `none` / k / danh sách slot |
| Đồ thị cặp | `pairs.kind` | `none, explicit(edges), chain, ring, star, clique/dense, disjoint(n_edges), random(n_edges)`; `n_nodes` |
| Đồ thị bậc 3 | `triples.kind` | `none, explicit(triples), chain, disjoint, random(n_triples)` |
| Độ mạnh | `shares` {main, pair, triple}; `alloc` | `equal`, `dirichlet(alpha)`, `decay(ratio)` trong cùng bậc |
| Dấu | `signs` {main, pair, triple} | `random / positive / negative` (synergy/antagonism khi factor đơn điệu) |
| Tần số / phi tuyến | `basis` {main, pair, triple}; `basis_opts` | pool: `linear` (√3x), `poly` (Legendre ≤3), `low` (Legendre 1–2, √2cos(πx+θ)), `smooth` (cubic B-spline ngẫu nhiên, `spline_knots`), `high` (√2cos(kπx+θ), k∈`high_k`=[3,6]), `monotone` (x hoặc tanh), `step` (ngưỡng), `sign` (XOR/parity), `abs` (V-shape), `mixed` |
| Tín hiệu | `signal_scale` s | độ lệch chuẩn của s·f̃ trên link scale (mặc định 2 ⇒ Bayes AUROC ≈ 0.86) |
| Tương quan | `correlation.kind` | `none, equi(rho), ar1(rho), block(rho, block_size), interacting(rho), pairs([[i,j,rho]])`; sửa PSD nếu cần (`psd_repaired`) |
| Nhiễu | `noise` | `sd` (regression), `logit_sd`, `label_flip` |
| Missing | `missing` | `none / mcar(rate) / mar(rate, mar_strength)`; MAR: P(miss) = σ(α + β·x_driver), driver = 1 feature relevant luôn quan sát được |
| Mất cân bằng | `prevalence` | None (b = `intercept`) hoặc tỉ lệ dương mục tiêu |
| Khác | `permute`, `n_ref`, `task` | hoán vị cột theo seed; mẫu tham chiếu; `classification/regression` |

**Tương quan & định danh.** Latent Z ~ N(0, R), X = 2Φ(Z) − 1 (Gaussian copula ⇒ marginal U[-1,1] chính xác,
nên main effect vẫn được centre chính xác; Spearman(X_i, X_j) = (6/π)·arcsin(R_ij/2)). Khi R ≠ I:
(a) các share giải tích vẫn mô tả **f dưới P⁰** (interventional) — đó là ground truth chính thức;
(b) dưới phân phối dữ liệu, term tương tác có trung bình ≠ 0, các thành phần tương quan, và một phần của
term tương tác **trùng với hàm cộng tính trên manifold dữ liệu** (vd. x_i·x_j ≈ x_i² khi ρ lớn). Phần này
được đo bằng `gt.info["joint_diagnostics"]["terms"][k]["additive_r2_joint"]` = R² của xấp xỉ cộng tính
(spline) tốt nhất của term theo chính các biến của nó dưới phân phối dữ liệu (≈ 0 khi độc lập; ≈ 0.46–0.51
ở `correlated_pairwise` với ρ_latent = 0.7). Phần đó **không định danh được** từ dữ liệu: mô hình học đúng
dữ liệu có thể biểu diễn nó bằng main effect, và một estimator interventional sẽ thấy ít tương tác hơn —
không nhất thiết là lỗi mô hình. Hierarchical-orthogonal (Hooker 2007) / Stone (1994) decomposition dưới
phân phối dữ liệu **không** được tính; chỉ báo cáo chẩn đoán trên.

**Feature thừa/nhiễu.** Irrelevant: không vào f (có thể tương quan với feature relevant nếu R cho phép).
Redundant: Z_r = ρ_red·Z_src + √(1−ρ_red²)·ε, không vào f; `gt.redundant_map` = {r: src} để chấm "lenient"
(`alias_map`) — mô hình dùng bản sao thay vì nguồn không bị phạt.

### 3.2 Tái lập
Mọi thứ là hàm tất định của (family, spec, seed[, data_seed]). Seed cấu trúc (đồ thị, factor, hệ số, dấu,
hoán vị, tương quan) = `seed`; dữ liệu dùng `data_seed` (mặc định = seed) với RNG stream riêng cho X, nhãn,
nhiễu logit, lật nhãn, missing ⇒ **mẫu lồng nhau theo n** (`make_task(f, s, n=100).X == make_task(f, s,
n=800).X[:100]`) — dùng cho đường cong sample efficiency n ∈ {50,…,800}. Test set: `task.sample(n, data_seed)`
với data_seed khác (E021 dùng 100000 + seed). RNG seed hoá bằng `SeedSequence([seed, tag, crc32(family)])`.

### 3.3 Đối tượng ground truth (`GroundTruth`)
`terms` (vars, order, coef, share, mô tả factor), `share_by_order`, `edges_pure`, `edges_superset`,
`hyperedges`, `pair_strength("pure"|"superset")`, `triple_strength()`, `feature_roles`, `redundant_map`,
`latent_corr`, `info` = {prevalence_clean/observed, `bayes_auroc` (AUROC kỳ vọng của η với nhãn ~ Bernoulli),
`main_effect_projection_auroc` (AUROC của riêng phần main effect của η — ước lượng *headroom* của mô hình
cộng tính; = 0.5 ở XOR/parity), `pair_synergy`, `joint_diagnostics`; regression: `snr`, `bayes_r2`}.
Hàm: `gt.f` (s·f̃), `gt.link`, `gt.proba`, `gt.term_values`. JSON: `gt.to_dict()`/`to_json()`.

## 4. Metrics (`metrics.py`)
Mọi estimator nhận hộp đen f: (n,d) → (n,) trên **link scale** và các hàng tham chiếu X (đầy đủ, không NaN).
| Estimator | Công thức | Đích | Chi phí (lượt gọi f) |
|---|---|---|---|
| `fanova_mc` — TII | Υ²_u = 2^{−\|u\|}E[(Σ_{v⊆u}(−1)^{\|u\|−\|v\|} f(x_{v←z}))²] (Liu & Owen 2006; Fruth et al. 2014) | superset (cặp), hyperedge (bộ ba) | N(2 + d + #cặp + #bộ ba) |
| `fanova_mc` — pure | V^closed_{ij} − V_i − V_j, V_u^closed = E[f(B)(f(A_B^u) − f(A))] (Saltelli 2010) | pure pairwise | (chung) |
| `fanova_mc` — first/total | V_i (Saltelli), VT_i = ½E[(f(A) − f(A_B^i))²] (Jansen); `nonadditive_share` = 1 − ΣV_i/Var f | phần không cộng tính | (chung) |
| `fanova_mc` — signed | SI, ρ_syn (§2) | synergy/antagonism | (chung) |
| `h_statistic` | Friedman–Popescu H² và tử số không chuẩn hoá (≈ σ²_{ij} pure) | pure pairwise | n²(d + #cặp) |
| `mixed_partial_fd` | E[(∂²f/∂x_i∂x_j)²] bằng sai phân trung tâm h | tương tác cục bộ (f trơn) | 4n·#cặp |
| `ebm_pair_importance` | `term_importances()` của các term cặp EBM | pure pairwise (EBM) | 0 |

Tính chất quan trọng: với f không nhiễu, TII của cặp không tương tác bằng **0 chính xác** (mọi số hạng
triệt tiêu), H của cặp không tương tác bằng 0 chính xác (PD thực nghiệm). Estimator pure (pick-freeze) có
SE ≈ √(E[f_B²Δ²]/N) — lớn khi bậc cao chiếm ưu thế (≈ 2·Var f/√N với parity bậc 3) ⇒ dùng TII để phát hiện.

**Khôi phục đồ thị** (`edge_recovery`, `triple_recovery`): chọn top-k cặp với k = |E_true| (cặp có điểm
≤ `tol` không bao giờ được chọn ⇒ mô hình cộng tính khôi phục 0 cạnh); trả về precision, recall, F1 tại k,
AUROC và AP của xếp hạng trên mọi cặp ứng viên, Spearman/Pearson với share thật (trên mọi cặp và chỉ trên
cạnh thật), tuỳ chọn `alias_map` (redundant → nguồn). Mức ngẫu nhiên của recall@k = k / C(d,2) (vd.
`dense_weak`: 28/66 = 0.42) — luôn báo cáo cùng. `share_error` cho sai số tuyệt đối của share ước lượng.

**Giao thức khuyến nghị cho mô hình đã fit (T-INT I2):** (1) logit của mô hình (`as_logit`); (2) hàng tham
chiếu = `task.X_full` của train (hoặc mẫu mới `task.sample_X`) — không dùng test để chọn gì; (3) TII với
N ≥ 2000 cho superset graph, `h_statistic` (n ≈ 120–200) hoặc EBM importance cho pure graph, bộ ba khi
family có hyperedge; (4) báo cáo F1@k, AUROC/AP, Spearman, chance level, và `nonadditive_share` (tương
tác giả ở họ cộng tính).

## 5. Các họ task (`families.py`)
Tất cả mặc định classification, n = 1000 (trừ `small_n_pairwise`), s = 2 (3 với XOR/parity), cột hoán vị.
Bayes/additive AUROC: seed 0, từ `results.json` của E021 (`task_summaries`).
| Họ | d (relevant) | Cấu trúc | Rationale (phân biệt gì) | Kỳ vọng tiên nghiệm ưu tiên | Bayes AUROC / main-effect-proj. AUROC |
|---|---|---|---|---|---|
| `additive_linear` | 8 (6) | 6 main tuyến tính | LR Bayes-optimal; khả năng tương tác chỉ thêm variance | LR / cộng tính | 0.865 / 0.865 |
| `additive_smooth` | 10 (8) | 8 main spline | đo tương tác giả (false-positive edges) | EBM-main / GAM | 0.863 / 0.863 |
| `pairwise_sparse_low` | 10 (6) | main 40% + 3 cặp rời tần số thấp 60% | task tương tác cơ sở (GA2M-friendly) | EBM-pairwise | 0.862 / 0.722 |
| `pairwise_sparse_high` | 10 (6) | như trên, factor cặp √2cos(kπx+θ), k=3..6 | spectral bias (H-S03) | Fourier/RFF, cây | 0.863 / 0.722 |
| `chain` | 10 (8) | chuỗi 7 cạnh, factor đơn điệu | topology chain khớp/không khớp (H-S05) | mô hình khớp topology | 0.859 / 0.721 |
| `star` | 10 (7) | hub + 6 lá | topology star vs chain | mô hình khớp topology | 0.855 / 0.727 |
| `xor_pairwise` | 8 (4) | 2 cặp XOR sign·sign, không main | main vô dụng; pairwise cần & đủ | mọi mô hình có pairwise | 0.865 / 0.500 |
| `parity3` | 8 (3) | parity bậc 3 thuần | main & pairwise vô dụng; cần bậc 3 (H-S04/Conj-2) | cây/MLP, mạch có light-cone ≥ 3 | 0.953 / 0.500 |
| `dense_weak` | 12 (8) | 28 cặp ~1.07% mỗi cặp, main 70% | all-to-all vs sparse; khôi phục khó | cộng tính (AUROC) | 0.857 / 0.795 |
| `correlated_pairwise` | 10 (6) | như sparse_low, ρ_latent 0.7 trong cặp | định danh / interventional vs conditional | không rõ (stress test) | 0.863 / 0.719 |
| `irrelevant_heavy` | 40 (6) | 3 cặp + 30 irrelevant + 4 redundant | chọn/nén feature trước mạch ít qubit | sparse (L1, cây, EBM) | 0.852 / 0.706 |
| `small_n_pairwise` | 6 (4) | n = 100, 2 cặp mạnh | sample efficiency (n ∈ {50..800} qua override) | mô hình phương sai thấp | 0.860 / 0.689 |
| `mixed_messy` | 10 (7) | main + 3 cặp + 1 bộ ba (phân cấp), prevalence 0.3, flip 5%, MAR 10%, equi ρ 0.2 | robustness thực tế | GBDT/EBM | 0.814 / 0.720 |
Hypotheses liên quan từng họ: `FAMILIES[name].hypotheses`.

## 6. Kiểm chứng (E021, chi tiết `experiments/E021_synthetic_oracle/README.md`)
(a) 80 unit tests pass: factor mean 0/var 1 (quadrature độc lập), term là thành phần ANOVA thuần
(E[term | x_{−v}] = 0 tới 1e-9), trực giao (QMC 2^15), share tổng = 1 (1e-12), MC fANOVA khớp share giải tích,
tất định theo seed, mẫu lồng nhau, prevalence/missing/tương quan/redundant/regression noise đúng; estimator
đúng trên hàm có đáp án đóng. (b) Oracle F4: TII trên hàm thật đạt recall@|E| = 1.00 (min qua 5 seed 1.00) ở cả 11 họ có
tương tác, kể cả với nhiễu đánh giá 10% sd và trên thang xác suất; bộ ba (parity3, mixed_messy) recall 1.00; estimator
pure pick-freeze yếu hơn ở `dense_weak` (0.95, min 0.89). Normalised H² có lỗi 0/0 (cặp hai feature không liên quan) đã
được phát hiện trong E021 và sửa. (c) EBM sanity (5 seed): additive ≥ pairwise trên `additive_smooth` (Δ −0.004, không có ý
nghĩa), pairwise vượt additive +0.120 (`pairwise_sparse_low`) và +0.358 (`xor_pairwise`), cả hai ≈ 0.5 trên `parity3`.
Chi tiết: README của E021.

## 7. Giới hạn đã biết
1. **Định danh dưới tương quan**: ground truth là interventional (P⁰). Dưới phân phối dữ liệu, một phần
   tương tác trùng với hàm cộng tính (`additive_r2_joint`); khôi phục kém ở `correlated_pairwise` có thể
   là đúng về mặt dữ liệu. Tương tác *conditional* (dựa trên E[f | X_S] dưới phân phối thật, như
   conditional SHAP/ALE) **khác** interventional; benchmark không cung cấp ground truth conditional.
2. **Estimator interventional ngoài manifold**: TII/H/PD đánh giá f tại điểm ghép từ các hàng khác nhau;
   với dữ liệu tương quan, mô hình bị truy vấn ở vùng ít dữ liệu ⇒ ước lượng phản ánh ngoại suy của mô hình.
3. **Link scale**: mọi kết luận về tương tác của classifier phải trên logit; đầu ra PQC (kỳ vọng/xác suất)
   cần biến đổi về logit trước khi đo — nếu không, link logistic tạo tương tác giả (E021 định lượng).
4. **Oracle F4 gần như tautological với TII** trên f không nhiễu (cặp không tương tác cho 0 chính xác):
   F4 kiểm tra *pipeline* (ground truth ↔ estimator ↔ indexing/hoán vị ↔ độ mạnh tín hiệu đủ phát hiện),
   **không** kiểm tra tính học được từ n mẫu nhiễu. Biến thể có nhiễu đánh giá (10% sd) và EBM sanity bổ
   sung phần này một phần.
5. **Estimator pure (pick-freeze) nhiễu** khi bậc cao chiếm ưu thế hoặc tương tác yếu (`dense_weak`);
   H-statistic và EBM-pair **không thấy** tương tác bậc 3 thuần (parity3 cho H ≈ 0 mọi cặp — đúng định
   nghĩa pure, nhưng sẽ "trượt" nếu đích là superset). Mixed-partial FD vô nghĩa với f bậc thang (sign/step,
   cây).
6. **Marginal chỉ U[-1,1]**: không có heavy tail, categorical, biến rời rạc, MNAR, distribution shift.
   Factor `sign`/`step` không trơn ⇒ ưu tiên mô hình cây; factor `high` ⇒ ưu tiên mô hình có tần số khớp.
7. **Tần số ↔ encoding**: √2cos(kπx) trên [-1,1] cần phổ mã hoá chứa tần số kπ theo đơn vị x. Với
   angle encoding θ = c·x và L lần re-upload, phổ PQC ⊆ {0, ±c, …, ±Lc}; so sánh H-S03 phải khai báo c, L
   và mapping chuẩn hoá feature (StandardScaler làm đổi thang x ⇒ đổi tần số hiệu dụng).
8. **Topology**: đồ thị thật ở chỉ số cột *sau hoán vị*. Mạch "khớp" phải dùng `gt.edges_*` (oracle) hoặc
   đồ thị ước lượng trên train; "không khớp" nên cùng số cạnh/phân bố bậc để tách hiệu ứng topology khỏi
   số tham số. Khi KAN nén d feature xuống m qubit, đồ thị trong không gian latent ≠ đồ thị input ⇒ đo khôi
   phục trên input bằng estimator hộp đen của toàn mô hình.
9. **Độ khó cố định**: s = 2 cho Bayes AUROC ≈ 0.86 ở hầu hết họ; parity3 dễ hơn (0.95), mixed_messy khó hơn
   (0.81). Đường cong theo `signal_scale`/noise cần override rõ ràng.
10. **Synthetic ≠ dữ liệu thật**: lợi thế trên synthetic không suy ra lợi thế trên liver data (H-S06,
    G2 α(iii) yêu cầu dataset thật).
