# E047 — X-7 "Fourier-wall regime + low-rank twin" (thăm dò, synthetic)

- Trạng thái: **đã cài đặt + smoke test cục bộ; CHƯA chạy lưới đầy đủ** (chờ phiên chính commit + submit qua orchestrator).
- Kế hoạch: `ideas/PRIORITY_AND_DEPENDENCIES.md` §3 P7.3 hàng X-7; hypotheses H-P15, H-P16, H-P17 (mô tả), H-P10 (hợp nhất); ý tưởng I-21/I-20/I-17, hướng CD-3. PREREG §4 (δ_S = 0.01), §5 (Holm), A3 (seed exploratory 0–9, ngân sách tuning ≥ 3 cấu hình, bằng nhau giữa mô hình được so).
- File: `tasks.py` (family mới, xây trên primitives `benchmarks.synthetic`, **không** sửa `benchmarks/`), `run.py` (một unit), `aggregate.py` (→ `summary.md`).

## 1. Câu hỏi
Cửa sổ α trung thực cuối cùng (F-011, F-012: mô hình cổ điển cùng cấu trúc ≥ PQC ở bậc 2–3): khi bậc tương tác k tăng, twin Fourier **đầy đủ** trên reachable support có (2K+1)^k hệ số/hyperedge ("Fourier wall") trong khi PQC có O(k·L) tham số. (i) PQC có thắng twin đầy đủ ở k lớn không (H-P15)? (ii) nếu có, twin **low-rank** (CP R ≤ 4, cùng basis lượng giác mỗi feature) có khép khoảng cách không (H-P16)? (iii) trên target rank cao (rank > 4), PQC có vượt low-rank không (ứng viên α hẹp, H-P10)?

## 2. Family (`tasks.py`; d = 10, X ~ U[-1,1]^10 độc lập, nhãn Bernoulli(sigmoid(η)), không nhiễu nhãn/missing)
| family | η / s (s = 3.0) | ghi chú |
|---|---|---|
| `product_k{k}` | √0.3 · Σ_{v∈S} k^{-1/2} ψ_v(x_v) + √0.7 · Π_{v∈S} φ_v(x_v) | tương tác rank-một trên hyperedge S, \|S\| = k (cố ý ưu ái low-rank — để kiểm H-P16) |
| `highrank_k{k}` | cùng main effect; tương tác = tổng (chuẩn hoá phương sai 1) của M = 8 tích rank-một độc lập trên **cùng** S | target rank cao (adversarial cho low-rank twin). Rank ma trận hoá (bipartition cân bằng, 99 % năng lượng) của GT seed 0: k=2: 2, k=3: 3 (chặn trên 3 do kích thước 1-D), k=4: 6, k=5: 5 ⇒ với k ≥ 4 CP rank ≥ 5 > 4 được chứng nhận; k = 3 rank CP tổng quát 5 nhưng chỉ chứng nhận ≥ 3 |
| `additive_k{k}` | Σ_{v∈S} k^{-1/2} ψ_v(x_v) | đối chứng adversarial: không tương tác — twin/additive phải thắng |

- k ∈ {2, 3, 4, 5}; S = k-tập con ngẫu nhiên theo seed của 10 cột; 10 − k feature còn lại không liên quan.
- Mỗi nhân tử 1-D = hướng ngẫu nhiên trong span{sin u, cos 2u, sin 2u}, u = (π/2)x, chuẩn hoá **chính xác** mean 0 / variance 1 dưới U[-1,1] (sin u lẻ; cos 2u, sin 2u có tích phân 0) ⇒ mỗi tích trên biến độc lập là thành phần fANOVA thuần; share chính xác (0.3 main / 0.7 bậc k).
- **Công bằng về biểu diễn**: target nằm chính xác trong lớp twin K = 2 (basis E043, u = (π/2)x) và trong lớp PQC L ≥ 2 có light cone phủ S (encoding khởi tạo a = π/2; Cor N1: bậc theo x_q ≤ r − d(hub, q) + 1 = L với lá của star). Mọi khác biệt là thống kê/tối ưu hoá, không phải expressivity.
- Bayes AUROC (seed 0, mẫu tham chiếu 100k): product 0.88–0.91, highrank 0.91–0.92, additive 0.92–0.93.
- Tất định theo (family, seed): cấu trúc từ `generator._rng(seed, STRUCT, family)`; train data_seed = seed (lồng nhau theo n — đã kiểm X/y của n=200 là prefix của n=800); test = 5000 dòng mới, data_seed = 100000 + seed; split val 20 % theo `rng(seed)` như E040. Ground truth support (S, term, share, Bayes AUROC, M) ghi vào mỗi dòng kết quả (`gt`).

## 3. Mô hình (unit = family, n, seed; train chỉ trên train; chọn cấu hình theo val AUROC; test dùng 1 lần)
| model | mô tả | ngân sách tuning |
|---|---|---|
| `pqc_star` | ReuploadPQC (E040 `qmodel.py`), CZ **star trên S** (hub theo seed) ⇒ S ⊆ B_G(hub, 1) (I-17, k − 1 cạnh, không cạnh ra ngoài S); Adam 400 epoch, early stop val loss (patience 60) | 3 cấu hình (L, lr) ∈ {(2, .05), (3, .05), (2, .02)} |
| `twin_full` | E043 `fit()`: logistic L2 trên đặc trưng lượng giác, main mọi feature + **toàn bộ tensor** trên reachable support (mọi tập con của S = light cone của PQC, `cone_groups`) | K ∈ {1,2} × 8 C = 16 (như E043/E045; nhiều hơn PQC ⇒ bảo thủ với α) |
| `twin_full_eq3` | như trên, K = 2 | 3 cấu hình C ∈ {0.01, 0.1, 1} (bằng PQC) |
| `twin_add` | E043 `fit()` không nhóm (chỉ main) | 16 |
| `cp_r1`, `cp_r2`, `cp_r4` | twin CP: logit = c + Σ_j w_j·b(x_j) + Σ_r λ_r Π_{v∈S} a_{r,v}·[1, b(x_v)], b = basis K = 2; Adam 400 epoch, early stop val loss | 3 cấu hình (lr, weight decay) ∈ {(.05, 1e-4), (.05, 1e-2), (.02, 1e-3)} mỗi R (bằng PQC) |
| `hgb_matched` | HistGradientBoosting chỉ trên X[:, S] (oracle feature) | 8 (lưới E045) |
| `hgb` | HistGradientBoosting mọi feature | 8 |
| `mlp` | MLPClassifier (64, 64), early stopping trong train | 3 (alpha ∈ {1e-3, 1e-2, 1e-1}) |

- **Audit reachable support trước train (B7/I-17)** cho mỗi cấu hình PQC: (a) cấu trúc — S nằm trong một ball B_G(q, L), không có nhóm reachable nào ngoài S; (b) số — superset importance Υ²_S/Var(f) tại tham số khởi tạo > 1e−8 (không có zero GF(2)/đối xứng frame triệt tiêu term bậc k). Audit hỏng ⇒ unit dừng với lỗi (không train).
- **Rank hiệu dụng (mô tả, H-P16 dự đoán / H-P17)**: sau train, hàm logit của PQC đã chọn trên lưới 8^k điểm trên S (feature khác = 0; star chỉ trong S nên feature ngoài S chỉ cộng hằng), bỏ mean + main (phép chiếu Hoeffding trên lưới), ma trận hoá theo bipartition cân bằng nhất, SVD ⇒ `rank99` và `rank_entropy`; cùng thống kê cho ground truth (product ⇒ 1, kiểm tra đúng ở smoke). Đây là cận dưới của CP rank. Không đo entanglement/can thiệp CPhase (phần H-P17 đầy đủ để sau nếu cần).
- Ghi mỗi dòng: test AUROC, val AUROC, cấu hình chọn, số tham số, fit giây, S, hub, cạnh, gt; PQC thêm audit, epochs_run, eff_rank, eff_rank_gt.

## 4. Quy tắc quyết định (khai báo trước; chép từ X-7 / H-P15..H-P17 / H-P10; `aggregate.py`)
Δ ghép cặp theo seed trong mỗi ô (family, n); p = t-test ghép cặp hai phía (như E045); Holm trong từng họ kiểm định; δ_S = 0.01; TOST ±δ_S.
- **C15 / H-P15** (họ: 8 ô product): Δ = pqc_star − twin_full. *Xác nhận*: Δ ≥ δ_S, p_Holm < 0.05 ở k ≥ 4 (≥ 1 n). *Bác bỏ*: twin_full ≥ PQC − δ_S ở mọi k (non-inferiority một phía, p < 0.05 mọi ô). Phụ: twin_full_eq3.
- **C16 / H-P16** (họ: 16 ô product + highrank): Δ = pqc_star − max_R cp_rR (bar tốt nhất theo seed). *Xác nhận*: TOST ±δ_S đạt ở mọi k và n. *Bác bỏ*: Δ ≥ δ_S, p_Holm < 0.05 ở ≥ 1 ô. Phụ: R chọn trên val (`cp_val`).
- **X-7**: PQC > twin đầy đủ (C15 có ý nghĩa) nhưng ≈ low-rank (TOST hoặc Δ ≤ 0 cùng ô) ⇒ **cửa sổ đóng** (β mạnh: dequantization có cấu trúc). PQC > low-rank R ≤ 4 (Δ ≥ δ_S, p_Holm < 0.05; họ: ô highrank) trên target rank cao ⇒ **ứng viên α hẹp** (H-P10) — vẫn cần H-P17 (entanglement giải thích ngoài support) sai mới được claim "lượng tử", và cần vượt **mọi** bar cổ điển (C10: Δ = pqc_star − max(twin_full, twin_full_eq3, twin_add, cp_r*, hgb_matched, hgb, mlp) ≥ δ_S, p_Holm < 0.05).
- **CADV** (ô additive): Δ = pqc_star − max(twin_add, twin_full), kỳ vọng ≤ 0; PQC thắng ở đây ⇒ cảnh báo pipeline/tuning.
- Tiên nghiệm (ghi trước, H-P10 §9): **âm** — dự đoán twin CP R ≤ 2 ≈ PQC ở mọi k; rank hiệu dụng của PQC đã train ≤ 2.
- Cut rule (`PRIORITY_AND_DEPENDENCIES.md` §3): X-1 và X-4 đều âm (F-011, F-012) ⇒ X-7 chạy **5 seed trước (0–4)**; mở rộng seed 5–9 (đủ "≥ 10 seed" cho G2-α) chỉ khi có ô với Δ ≥ δ_S ở C15/C16/CA/C10 hoặc TOST C16 chưa kết luận được vì phương sai.

## 5. Smoke test cục bộ và chi phí
Cục bộ, 2 worker, máy dùng chung (load ~17–24 trên 4 lõi ⇒ wall-time phồng; báo CPU time = user + sys của `time`).
Kết quả smoke (seed 0) để ở scratchpad, **không** ở `runs/`; AUROC 1 seed chỉ để kiểm pipeline, không diễn giải.

| unit (seed 0) | CPU (user+sys) | wall | ghi chú |
|---|---|---|---|
| product_k2 n=200 | 0.9 min | 0.97 min | đủ 10 mô hình; audit sạch; rank GT = 1 (kiểm đúng) |
| product_k3 / k4 / k5 n=200 | 0.9 / 0.9 / 1.5 min | 1.0 / 1.0 / 1.8 min | |
| highrank_k2..k5 n=200 | 1.0 / 1.1 / 1.0 / 1.5 min | 1.1 / 1.2 / 1.2 / 1.7 min | |
| additive_k2..k5 n=200 | 1.1 / 1.0 / 1.4 / 2.1 min | 1.2 / 1.1 / 1.5 / 2.1 min | |
| product_k5 n=800 | 3.3 min | 3.4 min | đơn vị nặng nhất về twin (twin_full_eq3 3145 đặc trưng, 18 s; twin_full 16 cấu hình 60 s) |
| additive_k2 n=800 | 3.2 min | 3.3 min | PQC chiếm ~190 s wall (3 cấu hình) |

- Chi phí chủ yếu là PQC (3 cấu hình × statevector 10 qubit); CP twin < 3 s, HGB < 5 s, MLP < 10 s, twin_full ≤ 60 s.
- Audit (smoke, mọi family): S nằm trong ball, 0 nhóm reachable ngoài S, Υ²_S/Var(f) tại init > ngưỡng 1e−8 cho mọi cấu hình (giảm theo k: k = 2 ~1e−2, k = 5 từ 5e−6 (highrank_k5) đến 3e−4; sai số làm tròn float32 ước ~1e−10 ⇒ biên an toàn chỉ ~10²–10⁴ — theo dõi khi chạy lưới).
- **Ước tính**: n=200 ≈ 1.3 CPU-min/unit (trung bình), n=800 ≈ 3.3 CPU-min/unit ⇒ ≈ 0.9 CPU-h/seed cho 12 family × 2 n. **5 seed (0–4, cut rule): ≈ 4.6 CPU-h; 10 seed: ≈ 9.2 CPU-h** — nhân hệ số an toàn 2 (máy chung, Kaggle có thể chậm hơn) vẫn ≤ ~18 CPU-h < ngân sách ~25 CPU-h của X-7. Không cần cắt family; 120 unit (5 seed) hoặc 240 unit (10 seed).

## 6. Đề xuất manifest (chưa thêm vào `configs/experiment_manifest.yaml` — phiên chính quyết định)
```yaml
  E047_fourier_wall:   # X-7: Fourier-wall regime + low-rank CP twin (H-P15, H-P16, H-P17 descriptive, H-P10); 5 seeds first (cut rule)
    phase: P7.3 (Stage II exploratory)
    hypotheses: [H-P15, H-P16, H-P17, H-P10]
    decision_rule: "PQC − twin_full ≥ delta_S=0.01 (p_Holm<0.05) at k≥4 but PQC ≈ best CP R≤4 (TOST) => window closes (beta); PQC − best CP R≤4 ≥ delta_S (p_Holm<0.05) on highrank_k* => narrow alpha candidate (H-P10; needs H-P17 false + beat every classical bar)"
    priority: 40
    command: python experiments/E047_fourier_wall/run.py {family} {n} {seed} {cpu}
    matrix:
      family: [product_k2, product_k3, product_k4, product_k5, highrank_k2, highrank_k3, highrank_k4, highrank_k5,
               additive_k2, additive_k3, additive_k4, additive_k5]
      n: [200, 800]
      seed: [0, 1, 2, 3, 4]          # cut rule: seeds 5-9 only if a cell shows delta >= delta_S or TOST is undecided
    bundle_extra: [benchmarks, experiments/E040_tint_topology/run.py, experiments/E040_tint_topology/qmodel.py,
                   experiments/E043_fourier_twin/run.py, experiments/E047_fourier_wall/run.py,
                   experiments/E047_fourier_wall/tasks.py]
    collect: ["experiments/E047_fourier_wall/runs/*.jsonl"]
    pip: [torch==2.9.1+cpu, --extra-index-url, "https://download.pytorch.org/whl/cpu", scikit-learn==1.7.1,
          interpret-core==0.7.8]
    est_min_per_unit: 6      # 1 slot; smoke: n=200 ~1.3, n=800 ~3.3 CPU-min
    timeout_min: 300
```
Ghi chú: E040 `run.py` phải có trong bundle (E043 `run.py` chạy `from run import setup` lúc import), dù E047 dùng `setup` riêng trong `tasks.py`. E047 không import `interpret`; `interpret-core` giữ chỉ để `pip` giống hệt E045 (có thể bỏ). `aggregate.py` chạy cục bộ sau khi collect. Với `{cpu}` = 4 trên Kaggle, 10 mô hình chạy song song (ProcessPoolExecutor) ⇒ wall/unit ≈ thời gian PQC.

## 7. Giới hạn / vấn đề mở
- Oracle hyperedge (topology và support twin dùng S thật) — X-7 kiểm **biểu diễn/thống kê** khi cấu trúc biết trước; phần không oracle đã đóng ở X-4 (F-012).
- Một topology phủ (star, độ sâu tối thiểu); không so chain/clique (I-17 trade-off) và không có pqc_none/can thiệp CPhase (H-P17 đầy đủ).
- PQC, CP, MLP: 3 cấu hình; twin_full 16 (bảo thủ với α) + bản 3 cấu hình; HGB 8 như E045.
- highrank_k2: rank ≤ 3 ⇒ CP R = 4 biểu diễn chính xác (không phải ô "rank cao" thật); highrank_k3: rank > 4 chỉ là tổng quát, không chứng nhận bằng bipartition.
- p từ t-test với 5 seed (cut rule) có power thấp; claim G2-α cần ≥ 10 seed (PREREG §6).
- PQC dừng sớm sớm (smoke: epochs_run 77–176 ⇒ best epoch ~20–120, patience 60, như E045); phần năng lượng tương tác của PQC đã train thấp ở k ≥ 4 (smoke 0.07–0.19 so với 0.69 của GT) ⇒ nếu PQC thua, có thể là tối ưu hoá chứ không phải biểu diễn (H-P15 §7 "PQC cũng suy giảm do tối ưu hoá"); không đổi protocol sau khi thấy kết quả — ghi nhận khi diễn giải.
- Tiền đề "PQC ít tham số": PQC dùng 141 (L = 2) / 191 (L = 3) tham số cho cả 10 qubit, cùng cỡ CP R = 4 (85–145) và nhỏ hơn twin đầy đủ chỉ khi K = 2, k ≥ 4 (649 / 3145).
