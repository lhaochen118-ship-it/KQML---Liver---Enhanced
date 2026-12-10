# Priority Matrix, Hypothesis Dependency Graph & Ordered Verification Plan — P5 vòng 1 (P5.5)

> **Cập nhật 2026-12-10:** file này viết ngày 2026-12-09 (trước E041–E050, review lý thuyết, D-028/D-029); trạng thái trong file có thể lỗi thời (vd. RQ-13..RQ-17 đã được E043/E045–E047 trả lời; Conj T\* đã proved dưới A1–A6; development = DS-08/17/18/19). Trạng thái cập nhật từng RQ/I-xx/CD: `handoff/PHU_LUC_DAY_DU.md` mục A–C; findings mới nhất: `findings/FINDINGS_REGISTRY.md` (tới F-015).

| | |
|---|---|
| Ngày | 2026-12-09 |
| Đầu vào | `hypotheses/HYPOTHESES_P5_ROUND1.md` (H-P01..H-P24), `ideas/NOVELTY_MATRIX_AND_RANKING.md` (CD-1..CD-9), `docs/PREREGISTRATION.md` v1.0, `docs/RESEARCH_DECISION_GATES.md`, E040/E041 |
| Mục đích | Thứ tự kiểm chứng cho Stage II (P6/P7) tới G2; ≤ 3 thí nghiệm chính mỗi iteration (Master Plan P7.i.1) |
| ID thí nghiệm | X-1..X-9 dưới đây là **mã tạm** (không phải experiment ID — E042 `pqc_tuning_gap` và E043 `fourier_twin` đã được phiên chính đăng ký và đang chạy, phủ một phần X-1); phiên chính gán ID chính thức khi đăng ký trong `experiments/EXPERIMENT_REGISTRY.md` + `configs/experiment_manifest.yaml` (mỗi mục có `hypotheses`, `est_min_per_unit`, `decision_rule` — chống spam, `PARALLEL_EXPERIMENT_PLAN.md` §5) |

---

## 1. Priority matrix

Trục: **G2-impact** (thay đổi quyết định α/β/γ: 1–5) · **Info gain** (phân biệt giả thuyết cạnh tranh: 1–5) · **Cost** (CPU-h ước lượng) · **Risk** (rủi ro không kết luận được: L/M/H) · **Tier** (P1 = iteration 1, P2 = iteration 2, P3 = iteration 3, P4 = sau G2 / có điều kiện).

| Hypothesis | Cấp | G2-impact | Info gain | Cost (CPU-h) | Risk | Tier | Lý do |
|---|---|---|---|---|---|---|---|
| H-P09 twin bậc 2 | M4 | 5 | 5 | ~15 | L | **P1** | quyết định β/γ; rẻ; tái lập E040 trên seed 5–9 |
| H-P11 parity3 / hyperedge | M4 | 5 | 4 | ~1 (+chung H-P09) | L | **P1** | giải quyết ngoại lệ duy nhất của F-011 (điều kiện xem lại D-027); scratch đã cho tín hiệu ≈ |
| H-P07 all2all = phương sai | M3 | 3 | 4 | ~3 (+chung) | M | **P1** | cùng lần chạy với H-P09 (twin all-support) |
| H-P04 Thm C ngoài lưới | M1 | 3 | 3 | ~3 | L | **P1** | không dữ liệu; điều kiện để dùng audit B7 trong mọi thí nghiệm sau |
| H-P05 Conj T\* đối kháng | M1 | 2 | 4 | ~5 | L | **P1** | thuộc review D-022; rẻ |
| H-P01 link 1q không lợi ích mọi n | M2 | 3 | 4 | ~30 | M (CI ở n nhỏ) | **P1** | next action RESEARCH_STATE (T-MECH M1); đóng RQ\*-1q |
| H-P03 prior khớp phổ | M2 | 2 | 3 | ~10 | M | P1 (arm trong H-P01) | rẻ khi đi kèm H-P01 |
| H-P13 n-sweep không oracle | M5 | 5 | 5 | ~66–76 | M | **P2** | test pre-register H-S05; cần twin + đồ thị học + audit đã kiểm ở P1 |
| H-P12 giá của oracle | M5 | 3 | 3 | (trong H-P13) | M | P2 | lồng H-P13 |
| H-P14 học hyperedge | M5 | 3 | 3 | ~3 | L | P2 | lồng H-P13 |
| H-P08 all2all = tối ưu hoá | M3 | 2 | 4 | ~6 | M | P2 | thí nghiệm phân biệt với H-P07 |
| H-P22 FP-rate advantage ⟂ | M10 | 2 (γ) | 4 | ~5–15 | L | **P2** | đóng góp γ độc lập, rẻ |
| H-P23 inflation hard-case ⟂ | M10 | 1 | 3 | ~4 | L | P2 (cần phiên chính xác nhận vs D-024) | integrity |
| H-P15 Fourier wall | M6 | 4 | 5 | ~17 | M–H | **P3** | cửa sổ α duy nhất; cần I-17 (ball-cover) + twin ổn định |
| H-P16 low-rank twin | M6 | 4 | 5 | ~6 | M | P3 | bắt buộc đi cùng H-P15 |
| H-P17 entanglement ngoài support | M6 | 2 | 3 | ~3 | M | P3 (hậu xử lý H-P09 có thể sớm hơn) | |
| H-P24 ngân sách tần số | M7 | 2 | 3 | ~10 | M | P3 | |
| H-P19 cấu trúc target lâm sàng ⟂ | M9 | 2 (γ) | 3 | ~3 | M (ít dataset) | P3 | chờ dataset thay thế được gán vùng |
| H-P20 trần nhãn ILPD ⟂ | M9 | 1 | 3 | ~4 | L | P3 | |
| H-P06 zero quan trọng khi học | M1 | 2 | 3 | ~2 | M | P3 | sau H-P05 |
| H-P02 lợi ích = số bậc tự do | M2 | 1 | 3 | ~20 | M | P4 (chỉ nếu H-P01 bị bác bỏ) | có điều kiện |
| H-P21 synthetic twin dataset | M9 | 2 | 3 | ~8 | M–H | P4 | sau H-P19 |
| H-P10 α tồn tại | M4 | 5 | — | 0 (hợp nhất) | — | đánh giá tại G2 | tổng hợp H-P09/11/13/15–17 |
| H-P18 kiến trúc hybrid | M8 | 2 | 3 | ~10 | M | P4 (sau G2; P8) | Master Plan: G2 trước P8 |

---

## 2. Hypothesis dependency graph

```mermaid
flowchart TB
  subgraph THEORY["M1 lý thuyết (không dữ liệu)"]
    P04[H-P04 Thm C ngoài lưới] --> P05[H-P05 Conj T* đối kháng] --> P06[H-P06 zero quan trọng khi học]
  end
  P04 -->|audit B7 hợp lệ| P09
  P04 -->|audit B7| P13
  P04 -->|audit B7 + ball-cover I-17| P15
  E041([E041 đang chạy]) --> P11

  subgraph STRUCT["M3–M5 cấu trúc"]
    P09[H-P09 twin bậc 2] --> P13[H-P13 n-sweep không oracle]
    P11[H-P11 parity3 / hyperedge] --> P14[H-P14 học hyperedge]
    P09 --> P07[H-P07 all2all = phương sai]
    P07 <-->|cạnh tranh| P08[H-P08 all2all = tối ưu hoá]
    P13 --> P12[H-P12 giá của oracle]
    P14 --> P13
  end

  subgraph WALL["M6–M7 scaling / phổ"]
    P15[H-P15 Fourier wall] <-->|cạnh tranh| P16[H-P16 low-rank twin]
    P15 --> P17[H-P17 entanglement ngoài support]
    P09 --> P24[H-P24 ngân sách tần số]
  end
  P09 --> P15
  P11 --> P15

  subgraph ONEQ["M2 RQ*-1q"]
    P01[H-P01 không lợi ích mọi n] -->|nếu bác bỏ ở n nhỏ| P02[H-P02 số bậc tự do]
    P01 --> P03[H-P03 prior khớp phổ]
    P02 <-->|cạnh tranh| P03
  end

  subgraph DIV["⟂ M9–M10 divergent"]
    P22[H-P22 FP-rate]:::div
    P23[H-P23 inflation hard-case]:::div
    P19[H-P19 cấu trúc target]:::div --> P21[H-P21 synthetic twin dataset]:::div
    P20[H-P20 trần nhãn ILPD]:::div
  end
  P01 -->|cặp mô hình tương đương| P22
  P09 -->|cặp PQC≈twin| P22

  P09 & P11 & P13 & P15 & P16 & P17 --> P10{{H-P10 α tồn tại? → G2}}
  P10 -->|α| P18[H-P18 kiến trúc hybrid · P8]
  P10 -->|β| P18
  P10 -->|γ| GAMMA[báo cáo γ: CD-1 + CD-7 + CD-8]
  classDef div fill:#eee,stroke:#888;
```

Đường găng tới G2: **E041 → H-P04 (audit) → H-P09/H-P11 → H-P13 → (H-P15/H-P16) → H-P10 → G2.** Nhánh M2 (RQ\*-1q) và nhánh ⟂ chạy song song, không chặn G2.

---

## 3. Kế hoạch kiểm chứng có thứ tự (Stage II, P6/P7)

Nguyên tắc: (1) ≤ 3 thí nghiệm chính/iteration; (2) thí nghiệm rẻ có information gain cao trước; (3) mỗi thí nghiệm có decision rule khai báo trước; (4) synthetic exploratory seed 0–9 (seed 5–9 = tái lập "held-out" của E040/E041), **không** chạm seed 1000–1019 hay confirmatory datasets trước G3; (5) mọi lưới qua orchestrator, commit trước khi submit Kaggle; (6) ngân sách tuning **bằng nhau** giữa PQC và đối chứng — Stage II đề xuất 3 cấu hình/mô hình (PREREG mặc định 20 cho confirmatory) ⇒ ghi Decision Log trước khi chạy.

### Iteration P7.1 — "đóng các câu hỏi rẻ và quyết định" (~60–70 CPU-h)

| # | Thí nghiệm (ID đề xuất) | Hypotheses | Thiết kế tóm tắt | CPU-h | Decision rule (khai báo trước) |
|---|---|---|---|---|---|
| 1 | **X-1 — Reachable-support twin certification** (phần lớn đã phủ bởi **E043** Fourier twin seed 0–9 + **E042** PQC tune seed 5–9 đang chạy; phần còn thiếu: twin trên G học trong inner CV, twin all-support cho H-P07, parity3/mixed_messy với twin hyperedge, phân tích entanglement) | H-P09, H-P11, H-P07 (twin), H-P17 (hậu xử lý), H-P24 (arm K) | Twin Fourier (oracle + G học trong inner CV), twin all-support (bậc ≤ 3 nếu bùng nổ), trên đúng split/test E040 cho 7 family có tương tác + parity3 + mixed_messy, n ∈ {200, 1000}, seed 0–9; chạy PQC (matched/mismatched/none/all2all, 3 lr) cho seed 5–9; hợp nhất E041 (HGB/MLP) | ~20 (twin ~3; PQC seed 5–9 ~15; phân tích entanglement ~2) | H-P09 xác nhận (twin non-inferior mọi ô) ⇒ CD-1 thành kết quả trung tâm, H-P13 chạy với twin làm đối chứng chính. Có ô PQC > twin + δ_S (p_Holm < 0.05) ⇒ đưa ô đó vào H-P13/H-P15 ưu tiên, mở H-P10. H-P11 TOST đạt ⇒ đóng điều kiện xem lại của D-027. |
| 2 | **X-2 — Kiểm chứng lý thuyết đối kháng** | H-P04, H-P05 (+ H-P06 nếu còn ngân sách) | ≥ 500 cấu hình ngẫu nhiên ngoài lưới E030 (đồ thị ER/cây/lưới, L ≤ 4, m ≤ 10) cho Thm C; ≥ 1 000 cấu hình có hướng (đối xứng frame, N(0) độc lập/chẵn, CNOT) cho Conj T\*; không dữ liệu | ~8 | 0 vi phạm ⇒ audit B7 dùng cho X-1 phần bổ sung/X-4 và lý thuyết vào review D-022 với bằng chứng mạnh hơn. Có phản ví dụ ⇒ ghi refuted (negative result), audit chỉ dùng chiều cần; **không** vá phát biểu. |
| 3 | **X-3 — Đóng RQ\*-1q có kiểm soát** | H-P01, H-P03 (+ H-P02 có điều kiện) | KAN cố định; arm: PQC 1 qubit, FourierLink đầy đủ (L2 tune), FourierLink parity, FourierLink MAP khớp phổ (Σ_k từ Monte-Carlo), (+ Random14/Deg7 nếu cần); outer 5×5, n ∈ {50, 100, 200, full}; ILPD drop18 + development datasets hiện có (DS-08) | ~40 | TOST ±δ_R đạt ở mọi n có CI đủ hẹp ⇒ RQ\*-1q đóng (finding mới, không đầu tư thêm). PQC − Full > δ_R ở n ≤ 100 (p_Holm < 0.05) ⇒ mở H-P02 (iteration 2) và xem MAP arm (H-P03). |

Song song không tính vào 3 thí nghiệm chính (agent, ~0 CPU): đọc/rà soát literature cho I-38 (meta-audit) và I-50 (GNN analog, `[UNVERIFIED]`).

### Iteration P7.2 — "test pre-register và cơ chế" (~85–100 CPU-h)

| # | Thí nghiệm | Hypotheses | Thiết kế | CPU-h | Decision rule |
|---|---|---|---|---|---|
| 1 | **X-4 — n-sweep topology không oracle** | H-P13, H-P12, H-P14 | 7 family (chain, star, pairwise_sparse_low, xor_pairwise, parity3, mixed_messy, small_n_pairwise), n ∈ {50, 100, 200, 400, 800, 1600}, seed 0–9; PQC {learned, oracle, mismatched, all2all} × 3 cấu hình; cổ điển {twin learned/oracle, EBM auto/matched, HGB, HGB matched, LR}; ước lượng đồ thị + hyperedge trong inner CV; audit B7 trước train; số epoch cố định cho n ≤ 100. Có thể chia 2 nửa: n ∈ {100, 400, 1600} trước (~35 CPU-h), phần còn lại nếu cần. | ~66–76 | Không family nào có PQC hơn max(twin, EBM) ≥ δ_S / tỉ lệ mẫu ≤ 1/1.5 (p_Holm < 0.05) ⇒ bằng chứng G2 β/γ cho RQ\*-mq. Ngược lại ⇒ kiểm α(ii) (mất khi mismatched) + đưa family đó vào X-7. |
| 2 | **X-5 — Cơ chế all2all (đồng luân topology)** | H-P08 (vs H-P07 từ X-1) | CPhase(γ) mọi cạnh: init khớp vs ngẫu nhiên vs +L1; ‖∇‖ ở init; 5 family × 2 n × 10 seed | ~6 | init-matched ≈ matched (TOST δ_S) và > random ⇒ thành phần tối ưu hoá (structure-first I-32 có giá trị engineering). init-matched suy giảm ⇒ phương sai (H-P07) ⇒ bỏ I-32. |
| 3 | **X-6 ⟂ — Meta-science: FP-rate + inflation hard-case** | H-P22, H-P23 | 200 split × k ∈ {1, 5, 20} cấu hình cho cặp tương đương (C01 vs C02; PQC vs twin từ E042) + power với cặp khác biệt thật; mô phỏng loại k ca khó (k ∈ {0, 9, 18, 36}) với control loại ngẫu nhiên | ~10–20 | H-P22: FP ≥ 20% ⇒ CD-7 là đóng góp γ độc lập. H-P23 **chỉ chạy sau khi phiên chính xác nhận** việc dùng ILPD keep-all làm nền mô phỏng không vi phạm D-024 (nếu không: chỉ synthetic). |

### Iteration P7.3 — "cửa sổ α cuối cùng + giải thích dữ liệu thật" (~45–55 CPU-h)

| # | Thí nghiệm | Hypotheses | Thiết kế | CPU-h | Decision rule |
|---|---|---|---|---|---|
| 1 | **X-7 — Fourier-wall regime + low-rank twin** | H-P15, H-P16, H-P17 | Family "product_k" k ∈ {2..5} (+ adversarial additive và target rank-cao), d = 10, n ∈ {200, 800}, seed 0–9; topology phủ hyperedge (I-17, audit sạch); twin đầy đủ, CP R ∈ {1, 2, 4}, HGB matched, MLP; đo rank tensor hệ số PQC | ~23 | PQC > twin đầy đủ nhưng ≈ low-rank ⇒ cửa sổ đóng (β mạnh). PQC > low-rank R ≤ 4 (p_Holm < 0.05) trên target rank-cao ⇒ ứng viên α hẹp (H-P10), cần entanglement không giải thích ngoài support (H-P17) sai để claim "lượng tử". |
| 2 | **X-8 ⟂ — Hồ sơ cấu trúc target lâm sàng + trần nhãn ILPD** | H-P19, H-P20 | fANOVA theo bậc, đơn điệu, phổ shape function trên ILPD + development datasets (không chạm confirmatory); learning curve + đồng thuận đa mô hình trên ILPD | ~7 | (a)–(c) H-P19 đúng ⇒ đoạn "vì sao clinical refuse" trong paper (γ); có dataset uy tín mang tương tác ⇒ đề xuất case study T-INT thật (chỉ vùng exploratory/development). |
| 3 | **X-9 — Ngân sách tần số vs spectral bias** | H-P24 | pairwise_sparse_high; PQC L ∈ {2, 3, 6}, a cố định/học; twin K ∈ {2, 3, 6}; seed 0–9 | ~10 | TOST PQC(L) vs twin(K = L) ⇒ "spectral bias" trong hybrid = ngân sách tần số (β). PQC kém twin cùng tần số ⇒ bất lợi thật của tham số hoá (γ). |

Sau P7.3 (hoặc sớm hơn nếu đủ bằng chứng): **G2** — đánh giá H-P10 theo PREREG §6. Có điều kiện: H-P02 (nếu X-3 bác bỏ H-P01), H-P06 (sau X-2), H-P21 (sau X-8), H-P18 (sau G2, trong P8).

### Ngân sách và lịch
| Iteration | Thí nghiệm chính | CPU-h ước | Wall-clock (Kaggle pool 16 tài khoản + local 4 lõi) |
|---|---|---|---|
| P7.1 | X-1 (E042+E043 đang chạy + phần bổ sung), X-2, X-3 | ~60–70 | < 1 ngày |
| P7.2 | X-4, X-5, X-6 | ~85–100 | ~1 ngày |
| P7.3 | X-7, X-8, X-9 | ~40–45 | < 1 ngày |
| Tổng tới G2 | 9 | **~185–215** | nằm trong ngân sách Stage II (~35% của ~600 CPU-h, `RESEARCH_RESOURCE_PLAN.md`) |

Quy tắc cắt (chống spam, `PARALLEL_EXPERIMENT_PLAN.md` §5): nếu X-1 (E042+E043) xác nhận H-P09 **và** H-P11 mạnh (TOST đạt cả hai n), X-4 chạy nửa đầu (n ∈ {100, 400, 1600}) trước và chỉ mở rộng nếu có ô PQC ≥ twin − δ_S ở n nhỏ; nếu X-1 và X-4 đều âm, X-7 vẫn chạy (là kiểm tra duy nhất của lập luận Fourier wall) nhưng với 5 seed trước.

---

## 4. Điểm cần phiên chính quyết định / mâu thuẫn với tài liệu trạng thái

1. **Seed cho G2**: PREREG §1 ghi H-S05 "primary Stage II" trên "synthetic confirmatory seeds", nhưng seed 1000–1019 bị khoá tới sau G3 và G2 phải quyết định trong Stage II. Đề xuất: G2 dùng seed exploratory 0–9 (5–9 = tái lập held-out của E040/E041), seed 1000–1019 chỉ dùng ở P11 — cần ghi addendum/Decision Log.
2. **Phân vùng dữ liệu**: PREREG v1.0 §2 (đóng băng) vẫn liệt kê DS-03, DS-09, DS-12 (development), DS-13 (confirmatory), DS-15 (exploratory) — đã bị loại theo chỉ thị người dùng. Cần addendum §8. Hệ quả: G2-α(iii) và screening P8 ("≥ 2/3 dataset development") hiện chỉ có DS-08 cho tới khi dataset thay thế được gán vùng.
3. **H-S06 / RQ-07**: kết luận "chỉ DS-15 có tín hiệu" trong registry nay thành "không dataset nào đã giữ có tín hiệu tương tác" (DS-15 bị loại) — nên cập nhật diễn đạt.
4. **Ngân sách tuning**: PREREG mặc định 20 cấu hình random search; kế hoạch Stage II đề xuất 3 cấu hình/mô hình (bằng nhau giữa PQC và đối chứng) vì chi phí PQC — cần ghi lệch trước khi chạy.
5. **H-P23 vs D-024**: mô phỏng inflation cần ILPD keep-all làm nền; D-024 cấm "chạy thêm keep-all cho thăm dò/ablation". Đề xuất coi đây là phân tích integrity (phục vụ trình bày D-024), cần phiên chính xác nhận; nếu không, chỉ chạy trên synthetic.
6. **Margin trong `RESEARCH_DECISION_GATES.md` §G2** (0.01 AUROC thực, F1 recovery) khác PREREG (δ_R = 0.02, ΔAP) — PREREG ghi là thay thế, nhưng file gates chưa cập nhật (không mâu thuẫn thực chất, dễ gây nhầm).
7. **`ideas/IDEA_BANK.md`** bản seed (I-01..I-10) đã được thay bằng bản đầy đủ (giữ ID) — theo phạm vi deliverable của P5.
8. **[Scratch] parity3**: Fourier twin cùng support ≈ PQC khớp (Δ +0.004 / −0.002, 5 seed) — tín hiệu sơ bộ rằng ngoại lệ parity3 của F-011 là confound bậc; chưa phải finding (không đăng ký, oracle, không kiểm định). Không cập nhật F-011 trước E041 + X-1 (E042/E043).
9. **Trùng lặp với thí nghiệm đã chạy**: trong lúc P5 viết, phiên chính đã đăng ký E042 (`pqc_tuning_gap`: tune PQC khớp L ∈ {1..4} × lr, seed 5–9) và E043 (`fourier_twin`: Fourier twin cùng cấu trúc, seed 0–9). Hai thí nghiệm này phủ phần oracle của X-1 / H-P09 (và phần confounder "PQC không tune" của H-P09/H-P13); X-1 chỉ cần bổ sung twin trên G học, twin all-support (H-P07), twin hyperedge cho parity3/mixed_messy (H-P11) và phân tích entanglement (H-P17). Mã X-1..X-9 trong tài liệu này không phải experiment ID.
