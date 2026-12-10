# TÀI LIỆU CHUYỂN GIAO — KQML-Liver Enhanced (tích luỹ P0 → P8 vòng 1)

| | |
|---|---|
| Ngày | 2026-12-10 |
| Branch | `claude/happy-thompson-819fjn` (mọi commit của phiên chat này) |
| Master Prompt | V3.2 (`handoff/ORIGINAL_MASTER_PROMPT.pdf` / `.txt`) |
| Điểm dừng | **G2 đạt (β, D-034) → P8 vòng 1 chạy xong (E050), đã sàng lọc theo quy tắc khai báo trước; DỪNG theo yêu cầu người dùng — không chạy thêm** |
| Nguồn chính thức | `RESEARCH_STATE.md` (nếu mâu thuẫn, ưu tiên file đó) |
| Agent mới đọc theo thứ tự | file này → `PROMPT_TIEP_TUC.md` → `RESEARCH_STATE.md` → `docs/DECISION_LOG.md` → `findings/FINDINGS_REGISTRY.md` → `experiments/EXPERIMENT_REGISTRY.md` → `methods/P8_METHOD_PORTFOLIO.md` |

Quy ước mức chứng cứ: **[kiểm chứng]** đã kiểm bằng số/toán, đủ protocol; **[thăm dò]** synthetic seed 0–9 hoặc ILPD; **[development]** dữ liệu thật vùng development; **[confirmatory]** — chưa có (vùng confirmatory chưa mở).

---

> **Tra cứu nhanh theo nội dung:**
> | Nội dung | Ở đâu |
> |---|---|
> | Findings **dương** | §1 (+ F-001..F-016 đầy đủ: `findings/FINDINGS_REGISTRY.md`) |
> | Findings **âm** / phương pháp thất bại | §2; phụ lục R (NR-001..NR-019) |
> | Thí nghiệm (mọi E-ID, số liệu, giới hạn) | §3, §5 (E050); phụ lục K (số liệu), N (giới hạn/lệch protocol), O (E014 trên nhánh `main`) |
> | Hypotheses (H-S01..08, H-P01..24) + trạng thái | §9 (cũng đã ghi vào `hypotheses/*.md`) |
> | Suy luận (chuỗi lập luận) | §10; G2 review `reports/G2_GATE_REVIEW.md` |
> | Hướng phát triển | §8 (việc tiếp theo), §11 (β/γ, lý thuyết, thực nghiệm phụ, không nên làm); phụ lục A (53 ý tưởng + trạng thái), B (RQ), C (CD-1..CD-9) |
> | Quyết định / câu hỏi người dùng | §4; phụ lục I (D-001..D-035), J (Q-01..Q-10), L (chỉ thị người dùng) |
> | Lý thuyết / literature | phụ lục D, E; §13 |
> | Claim của paper gốc và của dự án | phụ lục S |
> | Mâu thuẫn tài liệu đã phát hiện | phụ lục M |

> **Tóm tắt điều hành:** `handoff/EXECUTIVE_SUMMARY.md` · **Lịch sử:** `handoff/CHANGELOG.md`.
> **Phụ lục đầy đủ:** `handoff/PHU_LUC_DAY_DU.md` — nhánh song song trên `main` (mục O), tài khoản Kaggle alias (mục P), giới hạn từng thí nghiệm (mục N), toàn bộ D-001..D-035, Q-01..Q-10, số liệu từng thí nghiệm, 53 ý tưởng, 25 RQ + 8 GAP, CD-1..CD-9, mọi mệnh đề lý thuyết, literature (deep reads, B1–B12, novelty), audit PF-01..PF-09, 20 dataset + ứng viên bị loại, protocol/prereg A1–A4, chiến lược + trigger, rủi ro R-01..R-16, và 28 mâu thuẫn tài liệu đã phát hiện/xử lý (mục M).

## 0. Tóm tắt một trang

1. **Công trình gốc (KQML-Liver)**: hybrid KAN + PQC cho ILPD. Tái lập **chính xác** (confusion matrix TP81/FN0/TN10/FP20). Nhưng: (i) PQC thực thi chỉ 1 qubit, không entanglement ⇒ là đa thức lượng giác 1 biến bậc ≤ 14, và cụ thể là họ con parity ~14 chiều của FourierLink 29 hệ số; (ii) dưới CV 5×5, KQML kém LR/SVM/EBM (−0.06…−0.17 AUROC); (iii) 18 dòng bị loại trước split xuất phát từ việc loại dòng dựa trên lỗi phân loại trên test set của một paper khác ⇒ lạc quan hoá metric; (iv) accuracy/recall ở ngưỡng 0.5 không phân biệt được KQML với bộ phân loại hằng.
2. **Câu hỏi trung tâm (RQ\*)**: module lượng tử có đóng góp inductive bias (nhất là cho tương tác giữa thuộc tính) mà thành phần cổ điển cùng ngân sách không tái tạo được không? Tách RQ\*-1q (link 1 qubit của KQML) và RQ\*-mq (PQC nhiều qubit, topology theo đồ thị tương tác).
3. **Kết quả Stage II**: **không có lợi thế lượng tử nào** sống sót trước surrogate cổ điển cùng cấu trúc — ở mọi bậc tương tác, có/không oracle, cả "Fourier wall". Trên dữ liệu thật, link 1 qubit ≈ FourierLink cổ điển và **kém việc bỏ hẳn link** (KAN-only tốt nhất 20/20 ô).
4. **Lý thuyết (dương)**: tập term ANOVA biểu diễn được của PQC re-uploading được mô tả chính xác bằng light cone đại số + parity Pauli-path (Thm N, C, T, T\*, tính chặt cone symplectic) — proved (reviewed, giả định tường minh).
5. **G2 = β**: đóng góp = dequantization/twin certification + lý thuyết reachable-term + audit KQML + phương pháp quantum-inspired cổ điển (P8). P8 vòng 1 (E050): **không ứng viên nào qua** — LCAM/AFLR non-inferior nhưng không có lợi thế; dữ liệu development gần cộng tính, LR mạnh nhất 3/4 (F-015, D-035) ⇒ chờ quyết định vòng 2 / γ (khuyến nghị γ, §8).
6. Nếu đến cuối P8 không có phương pháp nào ngang EBM/HGB với lợi thế phụ ⇒ D-034 chuyển **γ** (benchmark + audit + negative results).

---

## 1. Findings DƯƠNG (điều được xác lập / hỗ trợ)

| ID | Phát biểu ngắn | Mức | Bằng chứng |
|---|---|---|---|
| F-001 | Tầng lượng tử thực thi = trig poly 1 biến bậc ≤ 14 (1 qubit, 0 cổng 2-qubit) | [kiểm chứng] (toán + số; kết quả đã biết, F-008) | E001 |
| F-005 | Tái lập chính xác KQML-Liver (bit-level confusion matrix); chế độ tăng tốc (KAN fast + PQCSim) trùng kết quả | [kiểm chứng] | E010, E901 (Kaggle ≡ local tới 1e-6) |
| F-009 | Link 1 qubit = cos φ·E(z) + sin φ·O(z), ~14 bậc tự do (độ đo 0 trong lớp 29 hệ số); chiều đúng 14 (computer-assisted) | [kiểm chứng] (proved, reviewed) | E031, E032, `theory/PROOF_F009_parity.md` |
| Thm N/C/T/T\* | Term ANOVA khả dĩ ⊆ light cone đại số (Thm N), support = đúng ball B_G(0,r) với θ generic (Thm C), tiêu chuẩn parity mức term (Thm T) và chiều ngược dưới A1–A6 (Thm T\*); tính chặt cone symplectic (CNOT); P2/P2′ "⇔" khi có W₀ | [kiểm chứng] (proved, reviewed + người đọc thứ hai; giả định: tham số đều [0,2π), W₀) | E030 (0/2280 vi phạm), E032, `theory/THEORY_NOTES.md`, `theory/CONJ2_MULTILAYER.md`, `theory/review/` |
| Novelty lý thuyết | Cận trên ball: đã biết; **Thm C (support đúng bằng ball, L>1)**: novel-as-far-as-searched; Lem P: đã biết | trung bình | D-025, `literature/NOVELTY_CHECK_THEORY_2026-12-09.md` |
| F-011 (dạng yếu) | Trong họ PQC, topology khớp đồ thị tương tác ≫ không khớp/none/all-to-all (+0.08…+0.44 AUROC) | [thăm dò] | E040 |
| F-013 (một nửa) | "Fourier wall" có thật: ở product_k5 n=800 PQC > twin Fourier đầy đủ (~3000 hệ số) | [thăm dò] | E047 |
| Twin certification (β) | Surrogate cổ điển cùng cấu trúc (EBM cùng cặp; Fourier twin cùng (hyper)cạnh; twin trên light cone; CP low-rank) tái tạo hoặc vượt **mọi** lợi ích PQC đã quan sát | [thăm dò] | E041, E043, E046, E047 |
| H-S06 | Tín hiệu tương tác trên dữ liệu y sinh công khai yếu (ILPD: ΔEBM pair −0.002) | [development/sơ bộ] | E020 |
| Synthetic suite | 13 family, 80/80 unit test, oracle interaction recovery 1.00 | [kiểm chứng] (pipeline đúng, không chứng minh learnability) | E021 |
| Hạ tầng | Orchestrator local + 16 tài khoản Kaggle, append-only job registry, bundle ghim commit; tái lập chéo backend | [kiểm chứng] | E900, E901, D-015..D-018 |

## 2. Findings ÂM (điều bị bác bỏ / không có lợi ích) — đóng góp ngang hàng

| ID | Phát biểu ngắn | Mức | Bằng chứng |
|---|---|---|---|
| F-002 | 18 dòng bị loại giàu ca âm khó (15/18 âm; 10/15 bị LR phân loại sai) | [kiểm chứng] (mô tả) | E000 |
| F-007 | Tiêu chí loại 18 dòng bắt nguồn từ loại bản ghi dựa trên lỗi phân loại **trên test set** của Donaire et al. 2026; KQML áp dụng trước split; DOI trích dẫn không tồn tại | cao (đối chiếu dữ liệu) | `literature/Q07_18ROWS.md` |
| F-003, F-004 | LR vượt KQML trên cùng split (AUROC 0.815 vs 0.700); trần ILPD ≈ 0.75–0.77 | [kiểm chứng] | E000, E013 |
| F-006 | Class weighting ENS của bản gốc gần như không hoạt động (bug batch-mean); C03 ≈ C00 | [kiểm chứng] | code + E012 |
| F-010 | CV 5×5: thay PQC bằng FourierLink (C01), bỏ PQC (C02), PQC 2–3 qubit đúng mô tả paper (C08/C09) đều tương đương C00 (±0.05); KQML `last` kém LR −0.141 (p_Holm 0.011) | [kiểm chứng] ILPD | E011–E013, `reports/BASELINE_VERIFICATION_REPORT.md` |
| Table 1 gốc | Accuracy/recall@0.5 của KQML không hơn majority classifier (Acc 0.727, Rec 1.0) | [kiểm chứng] | E011 |
| F-011 (dạng mạnh) | PQC topology khớp **không** vượt surrogate cổ điển cùng cấu trúc: EBM cùng cặp ≥ PQC mọi family bậc 2; Fourier twin ≥ PQC 13/14 ô (kể cả parity3 bậc 3); tuning PQC (E042) không đóng khoảng cách | [thăm dò] | E040–E043 |
| F-012 | Topology học trên train (không oracle): **0/21** ô α; PQC < bar cổ điển tốt nhất 21/21; ngoại lệ parity3 n=400 thu hẹp bởi twin trên light cone, HGB ≥ PQC | [thăm dò] | E045, E046 |
| F-013 | Fourier wall bị CP low-rank cổ điển (R ≤ 4) đóng lại; 0 ô PQC > mọi cổ điển | [thăm dò] | E047 |
| F-014 | Dữ liệu thật (5 dataset, n ∈ {50,100,200,full}): PQC ≈ FourierLink (\|Δ\| ≤ 0.052, 0/60 khác biệt); prior phổ của PQC không có tác dụng; **KAN-only tốt nhất 20/20 ô** (+0.028) ⇒ link (lượng tử hay cổ điển) còn có hại nhẹ | [development] | E044 |
| H-P01 | "Link 1 qubit không mang lợi ích ở bất kỳ n": **không kết luận hình thức** (không bác bỏ; TOST ±0.02 không đạt vì NB bảo thủ với 25 fold) | [development] | E044 |
| H-P02 | Trigger (PQC lợi ở n nhỏ do bậc tự do): **không kích hoạt** | [development] | E044 |
| H-P03 | Prior phổ PQC ≡ MAP FourierLink: chưa xác nhận; MAP ≈ MAP-Σ xáo trộn (prior không có tác dụng) | [development] | E044 |
| G2-α | Không đạt (i)(ii)(iii) | — | `reports/G2_GATE_REVIEW.md` |
| E020 | Chỉ DS-15 có tín hiệu tương tác (nghi artifact; dataset sau đó bị loại vì không đủ uy tín) | [development] | E020, D-028 |
| E014 | Overfit epoch cuối do link tuần hoàn, không theo bậc tần số (F-016; chạy trên nhánh `main`) | [exploratory, ILPD] | E014 |
| P8 vòng 1 | LCAM/AFLR không qua sàng lọc; non-inferior nhưng không lợi thế; LR/EBM mạnh nhất (F-015) | [development + thăm dò] | E050 |

Phương pháp/ý tưởng đã thử và thất bại (không xoá, để tránh lặp): tuning PQC rộng hơn (E042); PQC topology học bằng FAST (E045); prior phổ MAP cho FourierLink (E044); M-α1/M-α2 bị bỏ sau G2; arm H-P02 (Random14/Deg7) không chạy vì không trigger.

## 3. Bảng thí nghiệm (đầy đủ: `experiments/EXPERIMENT_REGISTRY.md`)

| ID | Nội dung | Kết quả | Dấu |
|---|---|---|---|
| E000 | Audit sơ bộ ILPD, 18 dòng | F-002, F-003, F-004 | − (cho paper gốc) |
| E001 | Cấu trúc tầng lượng tử | 1 qubit, trig poly bậc 14 (F-001) | − |
| E010 | Tái lập chính xác | trùng bit (F-005) | + (tái lập) |
| E011/E012 | CV 5×5 + 11 ablation | mọi thành phần lượng tử bỏ được (F-010) | − |
| E014 (nhánh `main`) | Link-degree ladder Fourier r 1–14, PQC r 2–14 | mọi link tuần hoàn kém KAN-only ở epoch cuối (−0.06…−0.11), không dose-response; best_val tương đương (F-016) | − |
| E013 | 9 baseline mạnh nested | SVM 0.775, EBM 0.768, LR 0.764 vs KQML 0.708/0.623 | − |
| E020 | Sàng lọc tương tác 15 dataset | tương tác yếu (H-S06) | − |
| E021 | Synthetic suite + oracle | pipeline đúng | + (hạ tầng) |
| E030/E031/E032 | ANOVA light cone; parity link; kiểm số chứng minh | Thm N/C/T/T\*, F-009 | + (lý thuyết) |
| E040 | PQC topology khớp vs không khớp | khớp ≫ không khớp, nhưng EBM cùng cặp ≥ PQC | ± |
| E041 | Đối chứng bậc ≥ 3 | HGB giới hạn ≈ PQC ở parity3 n=1000 | − |
| E042 | Tuning PQC | không đóng khoảng cách | − |
| E043 | Fourier twin cùng cấu trúc | twin ≥ PQC 13/14 | − (cho PQC) / + (β) |
| E044 | RQ\*-1q trên 5 dataset thật, n-sweep | PQC ≈ FourierLink; KAN-only tốt nhất (F-014) | − |
| E045 | Topology học, n-sweep | 0/21 α (F-012) | − |
| E046 | Twin trên light cone | thu hẹp ngoại lệ parity3 | + (β) |
| E047 | Fourier wall vs CP | CP đóng wall (F-013) | − (cho PQC) / + (β) |
| E050 | P8 screening LCAM/AFLR vs LR/EBM/HGB/KAN-only | không ứng viên qua; LCAM non-inferior 3/4, AFLR 1/4; không lợi thế phụ; trên synthetic không ô nào ứng viên > EBM, EBM hơn có ý nghĩa ở chain/star/xor n ≥ 400; parity3 chỉ HGB học được (F-015) | − (cho phương pháp mới) / + (non-inferior, minh bạch) |
| E900/E901 | Orchestrator smoke; chéo backend | OK | + (hạ tầng) |

## 4. Quyết định quan trọng (đầy đủ: `docs/DECISION_LOG.md`, D-001..D-035)
- D-010 → D-024: **drop18** là dữ liệu chính (người dùng quyết định, giảm tái lập); keep-all chỉ là một sensitivity ở kết quả chính cuối.
- D-020: tách RQ\*-1q / RQ\*-mq. D-023: dùng 16 tài khoản Kaggle (chủ tài khoản đồng ý). D-028/D-029: **chỉ dataset uy tín**; phân vùng cuối: exploratory = synthetic 0–9 + DS-01 ILPD drop18; development = DS-08 Cleveland, DS-17 Colon, DS-18 FLChain (pool 2000), DS-19 Hungarian; **confirmatory (khoá, chưa chạm)** = DS-04 Mayo PBC, DS-14 Heart Failure, DS-16 GBSG2, synthetic 1000–1019; sanity DS-02, DS-10; dự trữ DS-20 Rotterdam.
- D-027: G1 đạt (trigger T2). `docs/PREREGISTRATION.md` v1.0 + A1–A4 khoá protocol (AUROC primary; δ_S 0.01, δ_R 0.02; Nadeau–Bengio; Holm).
- D-034: **G2 = β**. D-035: kết quả sàng lọc P8 vòng 1 (§5).

## 5. P8 vòng 1 — E050 (sàng lọc khai báo trước, `methods/P8_METHOD_PORTFOLIO.md` §5)
Hoàn tất 2026-12-10: 1175/1175 unit (thật 125, synthetic 1050), 95 job Kaggle, 0 lỗi cuối. Số liệu: `experiments/E050_p8_screening/summary.md` (tự sinh), `summary.json`.

**Dữ liệu thật (n = full, nested 5×5, AUROC trung bình 25 fold):**

| dataset | LR | EBM | HGB | KAN-only | LCAM | AFLR | PQC (E044) | baseline mạnh nhất |
|---|---|---|---|---|---|---|---|---|
| DS-01 (exploratory) | **0.767** | 0.762 | 0.738 | 0.722 | 0.747 | 0.755 | 0.691 | LR |
| DS-08 Cleveland | 0.906 | **0.908** | 0.894 | 0.851 | 0.908 | 0.908 | 0.829 | EBM |
| DS-17 Colon | **0.691** | 0.683 | 0.681 | 0.663 | 0.687 | 0.682 | 0.651 | LR |
| DS-18 FLChain | **0.821** | 0.821 | 0.816 | 0.789 | 0.814 | 0.812 | 0.726 | LR |
| DS-19 Hungarian | **0.900** | 0.888 | 0.886 | 0.851 | 0.890 | 0.889 | 0.821 | LR |

Δ AUROC (ứng viên − baseline mạnh nhất), CI 90% NB:
- LCAM: DS-08 −0.000 [−0.013, +0.013]; DS-17 −0.004 [−0.018, +0.010]; DS-18 −0.007 [−0.019, +0.005]; DS-19 −0.010 [−0.023, +0.003]; (DS-01 −0.020 [−0.047, +0.006]).
- AFLR: DS-08 +0.001 [−0.013, +0.015]; DS-17 −0.009 [−0.028, +0.009]; DS-18 −0.009 [−0.023, +0.005]; DS-19 −0.011 [−0.032, +0.010]; (DS-01 −0.012 [−0.030, +0.007]).
- Lợi thế phụ (a) Brier/ECE15 (Holm 16 phép): **không** ô nào p_Holm < 0.05. Ô gần nhất: LCAM DS-17 ΔBrier −0.0105, CI95 [−0.019, −0.002] (loại 0 khi chưa hiệu chỉnh), p_Holm 0.31; ΔECE −0.035, p_Holm 0.08. Lưu ý Skeptic: "lợi thế" này là so với LR class-balanced (ECE 0.143, hiệu chuẩn kém do cân bằng lớp); EBM/HGB trên DS-17 có Brier 0.226–0.227 = LCAM ⇒ không phải lợi thế thật của LCAM. Ngược lại LCAM DS-08 Brier **kém** EBM (+0.024, CI95 [+0.002, +0.045], p_Holm 0.47). AFLR hiệu chuẩn ≈ EBM (DS-08 ΔBrier −0.001).

**Synthetic (7 family × n {100, 400, 1600} × 10 seed, exploratory):**
- (b) ứng viên − EBM: **không** ô nào ứng viên hơn EBM ≥ 0.01 có ý nghĩa. EBM hơn có ý nghĩa (Holm): LCAM ở chain n=400/1600, star n=1600, xor_pairwise n=1600 (−0.023…−0.044); AFLR ở chain n=400/1600, xor_pairwise n=400/1600 (−0.016…−0.033). Ở n=100 LCAM hơi hơn EBM ở xor_pairwise (+0.044, p 0.12) và small_n_pairwise (+0.015) — không ý nghĩa.
- parity3: chỉ HGB học được (n=400 0.769, n=1600 0.939); LCAM 0.548 ở n=1600 (triangle FAST đôi khi bắt được), AFLR/EBM/LR ≈ 0.50 — đúng kỳ vọng vì AFLR/EBM chỉ có cặp.
- (c) recovery AP AFLR − LCAM: không ô nào p_Holm < 0.05 (AFLR hơn ở n=1600 pairwise_sparse_low +0.195, mixed_messy +0.180, p_Holm 0.19/0.29; kém ở n=100, ví dụ xor_pairwise −0.283). Cả hai đạt AP = 1.00 ở xor/small_n n ≥ 400.

**Quyết định sàng lọc (§5, khai báo trước):**
- LCAM: không bị loại (Δ < −0.02 trên 0/4), non-inferior **3/4** (DS-08, DS-17, DS-18), lợi thế phụ (a)(b) **không** ⇒ **không qua**.
- AFLR: không bị loại, non-inferior **1/4** (DS-08), lợi thế phụ (a)(b)(c) **không** ⇒ **không qua**.
- ⇒ **Không ứng viên nào qua vòng 1** (D-035). Theo §5.5/D-034: vòng 2 P8 (tối đa một lần, phải có lý do khoa học rõ) hoặc chuyển γ.
- **Sensitivity hậu nghiệm (không đổi quy tắc, không đổi kết luận):** DS-18 là gần hoà giữa LR (0.8214) và EBM (0.8206) khi chọn "baseline mạnh nhất" (DS-08: EBM 0.9076 vs LR 0.9059). So với EBM trên DS-18: LCAM Δ −0.006, CI90 [−0.014, +0.002]; AFLR Δ −0.008, CI90 [−0.021, +0.004] ⇒ phân loại non-inferior giữ nguyên (LCAM có, AFLR không); verdict E050 không đổi.

**Diễn giải (F-015):** 4 dataset development gần như **cộng tính** — LR class-balanced là baseline mạnh nhất ở 3/4 và ngang EBM ở DS-08; mọi mô hình có tương tác (EBM, HGB, LCAM, AFLR) không hơn LR. Vì vậy ở dữ liệu thật này không có "chỗ" cho một phương pháp tương tác quantum-inspired chứng minh giá trị qua AUROC; phương pháp tương tác chỉ có thể thắng qua hiệu chuẩn/diễn giải/recovery — và vòng 1 không thấy lợi thế có ý nghĩa ở đó. Trên synthetic có tương tác, EBM (FAST + boosting cặp, outer bags) mạnh hơn cả LCAM (logistic trên Fourier) lẫn AFLR (CP hạng thấp + group lasso) ở n ≥ 400. Điểm dương duy nhất: LCAM/AFLR **non-inferior** với baseline mạnh nhất trên dữ liệu thật (Δ ≥ −0.011 mọi dataset development) với mô hình trong suốt (thành phần chính + cặp Fourier bậc ≤ 2) — đủ cho một câu "quantum-inspired twin không mất hiệu năng" trong β/γ, không đủ cho "phương pháp mới tốt hơn".

## 6. Trạng thái code / dữ liệu / hạ tầng
- Code gốc chỉ đọc: `original/`; dữ liệu thô `data/raw/` (chỉ đọc); dataset ngoài `data/external/` (+ SOURCE.md, SHA256SUMS), loader `datasets/loaders.py`.
- Thư viện tái lập: `src/kqml/` (pipeline đặc trưng, KAN fast, PQCSim, train). Môi trường: `env/requirements-pinned-py311.txt` (+ Kaggle py3.13, torch 2.9.1+cpu).
- Orchestrator: `scripts/orchestration/orch.py` (plan/status/run/retry/cancel; một instance tại một thời điểm), manifest `configs/experiment_manifest.yaml`, registry append-only `experiments/job_registry.jsonl`. Bài học vận hành: dùng `seed_pattern` (chỉ gói kết quả của chính unit) và giới hạn `max_script_mb` (2 MB) — script quá lớn bị Kaggle từ chối (sự cố E044_B).
- **Token Kaggle không nằm trong repo**: chỉ ở `/root/.config/kqml/kaggle_tokens.env` (chmod 600, `KAGGLE_API_TOKEN__<ALIAS>=…`), alias ở `configs/kaggle_accounts.local.yaml` (gitignored); phiên mới cần người dùng cung cấp lại. Mẫu: `configs/kaggle_accounts.example.yaml`.
- Mọi job đã chạy xong và đã thu kết quả; không còn job nào treo trên Kaggle.

## 7. Câu hỏi mở / rủi ro
- RQ\*-1q đóng về thực chất, **không** về hình thức (cần ≥ 50 outer fold hoặc margin rộng hơn để TOST ±0.02 đạt).
- Ô parity3 (đồ thị học, n=400): PQC 0.671 vs twin_cone 0.629 (không ý nghĩa; HGB 0.678 ≥ PQC) — nếu cần chứng nhận twin chặt cho paper: TOST δ_S với seed exploratory 10–19.
- Rủi ro β: giá trị của phương pháp quantum-inspired trên dữ liệu thật (P8) — xem §5.
- Q-02 (merge vào `main`?) chưa trả lời. **Lưu ý:** nhánh cũ đã merge vào `main` sớm (`94e3b5b`); sau đó một phiên khác làm tiếp trên `main` (16 commit: E014, orchestrator `tools/`, ID F-010..F-012/D-015..D-019/E020–E021 **khác nghĩa**) ⇒ hai nhánh phân kỳ; không merge thẳng — phụ lục mục O.
- Quan hệ với paper ACIVS 2026 đang review (overlap, disclosure) chưa có quyết định (Q-05/R-11) — cần trước P13.

## 8. Việc tiếp theo (khi người dùng cho chạy tiếp)
Trạng thái khi dừng (2026-12-10): **không còn job nào chạy**; E050 xong và đã tổng hợp; G2 = β (D-034); P8 vòng 1 = không ứng viên nào qua (D-035). Phiên mới làm theo thứ tự:

1. **Quyết định P8 vòng 2 hay γ** (D-035 để mở, khuyến nghị của agent bên dưới). Quy tắc §5.5: vòng 2 tối đa một lần và phải có lý do khoa học rõ, khai báo trước trong `methods/P8_METHOD_PORTFOLIO.md` (§7 mới) **trước khi** chạy.
   - Khuyến nghị: **chuyển γ, kèm một vòng 2 nhỏ chỉ khi có giả thuyết cụ thể**. Lý do: dữ liệu development gần cộng tính (F-015) nên vòng 2 khó tạo lợi thế AUROC; trên synthetic EBM thắng cả hai ứng viên ở n ≥ 400.
   - Nếu làm vòng 2, ứng viên hợp lý nhất (đã suy luận, chưa chạy): (i) **LCAM-bag** — LCAM + outer bagging/boosting cặp kiểu EBM (để tách hiệu ứng "Fourier vs bin" khỏi "bagging/boosting"); (ii) **LCAM bậc 3** — triangle bắt buộc từ FAST/H-statistic, nhắm parity3 (chỗ duy nhất LCAM > EBM, 0.548 vs 0.505 ở n=1600) — so với HGB (0.939) để trung thực; (iii) hiệu chuẩn: LCAM không class-balanced (tách lợi thế Brier khỏi hiệu ứng cân bằng lớp). Baseline mạnh nhất phải gồm EBM **và** LR không cân bằng lớp.
2. **Nếu γ**: viết lại contribution theo γ (benchmark + audit KQML-Liver + negative result + lý thuyết reachable-term). Tài liệu nền: `reports/G2_GATE_REVIEW.md` §γ, F-007, F-009, F-010, F-011..F-015, Thm T/T\*/C (`theory/`). Cập nhật Master Plan P8–P13 cho γ; ghi D-036.
3. **P9 (cả β/γ)**: (a) TOST δ_S ô parity3 learned n=400 với seed exploratory 10–19 (chứng nhận twin chặt); (b) đóng hình thức RQ\*-1q: thêm outer fold (≥ 50) hoặc khai báo margin rộng hơn — chỉ nếu cần cho paper.
4. **G3 / confirmatory** (DS-04, DS-14, DS-16, synthetic 1000–1019) vẫn **khoá** — chỉ mở sau khi khoá phương pháp + protocol cuối (P10). Không chạm trước.
5. Lý thuyết: novelty mức Pauli-path đã kiểm một phần (`literature/NOVELTY_CHECK_THEORY_2026-12-09.md`: L-035, L-036, L-097, L-098); còn mở: companion paper của L-036, các bài trích dẫn L-036, Strobl et al., Angrisani/Rudolph `[UNVERIFIED]`; kiểm mạch ngoại lệ reflection c₀ ≡ 0 của L-036 có vi phạm A1–A6 không (§13, phụ lục D.3).
6. Vận hành: nạp lại token Kaggle (người dùng cung cấp lại; chỉ vào `/root/.config/kqml/kaggle_tokens.env`, chmod 600), `orch.py status` để xác nhận không còn job; giới hạn background ~2h ⇒ chạy orch với `--max-hours 1.9` rồi chạy lại `orch.py run` để thu.
7. Q-02 (merge vào `main`) vẫn chờ người dùng — đọc phụ lục mục O trước (nhánh `main` phân kỳ, trùng ID khác nghĩa). Quan hệ với paper ACIVS (Q-05/R-11) cần hỏi người dùng trước P13.

---

## 9. Toàn bộ hypotheses và trạng thái (chi tiết 20 trường: `hypotheses/HYPOTHESIS_REGISTRY.md`, `hypotheses/HYPOTHESES_P5_ROUND1.md`)

### 9.1 Seed hypotheses (P1)
| ID | Phát biểu | Trạng thái | Căn cứ |
|---|---|---|---|
| H-S01 | PQC 1 qubit thay được bằng Fourier link cổ điển cùng bậc không mất hiệu năng | **hỗ trợ** (ILPD TOST ±0.05; 5 dataset dev: 0/60 khác biệt) — TOST ±0.02 hình thức chưa đạt | E012, E044, F-010, F-014 |
| H-S02 | Hiệu năng gốc chủ yếu do protocol (ngưỡng/split/18 dòng) | **hỗ trợ** | E000, E010–E013 |
| H-S03 | PQC re-uploading có spectral bias về tần số thấp mạnh hơn Fourier layer cổ điển | **chưa kiểm trực tiếp**; quan sát O-001 (biên độ hệ số ở init giảm từ 1.5e-1 (k=1) xuống 2.6e-6 (k=14)); prior phổ đưa vào MAP **không có tác dụng** trên dữ liệu thật (E044) ⇒ nếu có bias thì không quan trọng cho hiệu năng | E001, E044 |
| H-S04 | Term ANOVA biểu diễn được ⊆ light cone (encoding + entangler) | **proved** (Thm N/C/T/T\*); 0/2280 vi phạm | E030, E032, theory/ |
| H-S05 | Topology khớp đồ thị tương tác cải thiện sample efficiency vs không khớp/all-to-all | dạng yếu (trong họ PQC) **hỗ trợ**; dạng mạnh (vượt surrogate cổ điển cùng cấu trúc) **không hỗ trợ** ở bậc 2, 3, k ≤ 5, oracle và không oracle | E040–E047 |
| H-S06 | Tín hiệu tương tác trong dữ liệu y sinh công khai yếu | **hỗ trợ** (mạnh hơn sau E050: LR mạnh nhất 3/4 dataset development uy tín; không mô hình có tương tác nào hơn LR) | E020, E044, E050 (F-015) |
| H-S07 | Diễn giải trên feature gốc của bản gốc không trung thực (projection + x·cos x) | **chưa kiểm** (lập luận: PCA/FA/LDA trộn mọi feature ⇒ shape function của KAN không thuộc về feature gốc nào) | — |
| H-S08 | Class weights 13:1 + focal α=0.3 + không early stopping ⇒ xác suất lệch, ngưỡng 0.5 thiên lệch | **một phần**: weighting thực ra gần như không hoạt động (F-006); ngưỡng 0.5 cho spec 0.335; calibration chưa đo riêng | E011, E012 |

### 9.2 P5 round 1 (H-P01..H-P24)
| ID | Phát biểu (rút gọn) | Trạng thái | Căn cứ |
|---|---|---|---|
| H-P01 | Link 1 qubit không mang lợi ích ở bất kỳ n | **không kết luận hình thức** (không bác bỏ; thiếu power TOST) | E044 |
| H-P02 | Nếu PQC lợi ở n nhỏ thì do số bậc tự do ~14 | **không kích hoạt** (không có lợi ích để giải thích) | E044 |
| H-P03 | Prior phổ PQC ≡ FourierLink MAP với prior khớp phổ | **chưa xác nhận**; phần "MAP − Σ xáo trộn > 0" không được hỗ trợ | E044 |
| H-P04 | Support mức feature = graph ball (Thm C) ngoài lưới E030 | **xác nhận** (600/600 cấu hình mới, m ≤ 10, L ≤ 4) | X-2, theory/ |
| H-P05 | Conj T\* (chiều ngược mức term) | **proved dưới A1–A6** (1073/1073 kiểm số) | X-2 |
| H-P06 | Zero cấu trúc dự đoán trần học (topology bị cản mất đúng phần phương sai của term bị triệt tiêu) | **chưa kiểm** | — |
| H-P07 | Thâm hụt PQC all-to-all vs khớp là do phương sai | **chưa kiểm trực tiếp** (E040: all2all −0.08…−0.25 so với khớp) | E040 |
| H-P08 | … do tối ưu hoá (landscape) | **chưa kiểm** | — |
| H-P09 | Twin cổ điển cùng support non-inferior với PQC khớp (bậc 2) | **hỗ trợ** (twin ≥ PQC; EBM cùng cặp ≥ PQC) | E040, E043, E045 |
| H-P10 | (α) Tồn tại family mà PQC khớp vượt twin tốt nhất cùng support & bậc | **không hỗ trợ** (0 ô sau Holm, kể cả Fourier wall khi có CP) | E043, E045–E047 |
| H-P11 | Ngoại lệ parity3 của E040 là confound bậc | **hỗ trợ** (twin cùng hyperedge 0.914 vs PQC 0.887, n=200) | E041, E043 |
| H-P12 | PQC nhạy với lỗi ước lượng đồ thị hơn twin/EBM | **không hỗ trợ**: "giá oracle" (oracle − learned) của twin ≥ của PQC ở phần lớn ô (vd. chain n=400: twin 0.073 vs PQC 0.021; parity3 n=400: 0.427 vs 0.255); ngược lại ở pairwise_sparse_low, star n=400 | E045 |
| H-P13 | Không có lợi thế sample efficiency của PQC (G học) | **hỗ trợ** (0/21 ô) | E045, E046 |
| H-P14 | Ở n ≤ 400 hyperedge bậc 3 không học được với recall ≥ 0.5 | **hỗ trợ với FAST** (parity3 recall đồ thị 0.07–0.13); chưa thử estimator khác | E045 |
| H-P15 | Khi k tăng, twin Fourier đầy đủ suy giảm nhanh hơn PQC | **hỗ trợ một phần**: đúng ở product (k5 n=800: twin 0.715 vs PQC 0.768) và additive_k ≥ 4; **sai** ở highrank (twin ≥ PQC mọi k) | E047 |
| H-P16 | Twin low-rank CP/TT ≈ PQC ở mọi k | **hỗ trợ (mạnh hơn: CP ≥ PQC)** — vd. product_k5 n=800 cp_r2 0.805 vs 0.768; highrank_k4 n=800 cp_r4 0.827 vs 0.784 | E047 |
| H-P17 | Entanglement mạch đã train không giải thích Δ(PQC − twin) sau kiểm soát support | **chưa kiểm** (B12) | — |
| H-P18 | Lợi ích phân rã "KAN main + residual tương tác trực giao" đến từ phân rã ANOVA, không từ lượng tử | **không hỗ trợ dạng 'có lợi ích'**: AFLR (phân rã ANOVA cổ điển) không hơn LR/EBM ở E050 — không có lợi ích nào để quy nguyên nhân (§5) | E050 |
| H-P19 | Target lâm sàng trên dataset uy tín là additive–đơn điệu–tần số thấp | **hỗ trợ gián tiếp, mạnh hơn sau E050** (E020; E044: KAN-only > mọi link; E050: LR class-balanced mạnh nhất 3/4 dataset development, mô hình có tương tác không hơn) — chưa đo hồ sơ cấu trúc trực tiếp | E020, E044, E050 |
| H-P20 | Trần AUROC ILPD là giới hạn thông tin/nhãn | **chưa kiểm** (gợi ý: mọi lớp mô hình trong ±0.03, E013/E020) | — |
| H-P21 | Synthetic twin hiệu chỉnh theo hồ sơ cấu trúc tiên đoán xếp hạng mô hình trên dữ liệu thật | **chưa kiểm** | — |
| H-P22 | Protocol thông dụng sinh "lợi thế lượng tử" dương tính giả ≥ 20% | **chưa kiểm** (ý tưởng I-42) | — |
| H-P23 | Loại "ca khó" theo lỗi test thổi phồng AUROC phụ thuộc mô hình | **hỗ trợ mô tả trên ILPD** (drop18: KQML +0.031/+0.041, LR +0.013); mô phỏng chưa chạy (D-030: ưu tiên thấp, chỉ synthetic) | E011–E013 |
| H-P24 | Thâm hụt PQC trên tương tác tần số cao là do ngân sách tần số, không do spectral bias riêng | **chưa kiểm** | — |

## 10. Chuỗi suy luận (vì sao đi tới kết luận hiện tại)

1. **Từ code tới toán**: notebook chạy 1 qubit, encoding góc z (output KAN) lặp 13 lần + 2 RX ⇒ ⟨Z⟩ là trig poly bậc ≤ 14 của một biến (F-001). Phân tích sâu hơn: g = cos φ·E + sin φ·O (F-009) — tập link đạt được có độ đo 0 trong lớp Fourier 29 hệ số. ⇒ "Quantum models higher-order interactions" (claim của paper) không thể đúng với cấu hình đã chạy: mọi tương tác do KAN tạo, PQC chỉ là phi tuyến 1-D sau cùng.
2. **Từ toán tới dự đoán**: nếu PQC là họ con của FourierLink, thay PQC bằng FourierLink (dequantization) không được làm giảm hiệu năng, trừ khi tham số hoá tạo regularization ngầm có ích (alternative (a) của H-S01). ⇒ Kiểm: C01/C02 (E012) tương đương; n-sweep + parity + MAP (E044) không tìm thấy regularization có ích ở n nhỏ.
3. **Từ audit tới protocol**: các con số của paper dựa trên một split, ngưỡng 0.5, 223 epoch không early stopping, và 18 dòng bị loại dựa trên lỗi test của paper khác ⇒ mọi so sánh phải dùng CV lặp, AUROC, nested tuning, và nhánh dữ liệu được quyết định trước (drop18 theo người dùng, công bố F-007).
4. **Từ 1 qubit tới câu hỏi thật sự (RQ\*-mq)**: chỗ duy nhất một PQC có thể đóng góp *tương tác* là khi mỗi feature vào một qubit và entangler nối các qubit. Lý thuyết (Thm C/T) nói support tương tác của mạch = graph ball của entangler ⇒ ý tưởng "topology theo đồ thị tương tác của target". Nhưng cùng lý thuyết đó cho ngay một **twin cổ điển**: logistic trên tích Fourier của đúng các tập feature trong support. Câu hỏi quyết định: PQC có làm được gì mà twin cùng support không làm được?
5. **Thực nghiệm trả lời "không"** theo từng nấc kiểm soát: EBM cùng cặp (E040) → twin cùng hyperedge (E043) → tuning PQC (E042) → bỏ oracle, đồ thị học (E045) → twin trên light cone (E046) → chế độ mà twin đầy đủ bùng nổ tham số (E047) → twin CP hạng thấp vẫn ≥ PQC. Mỗi "cửa sổ α" được mở ra rồi đóng bởi một surrogate cổ điển đúng cấu trúc. Hiệu ứng "khớp ≫ không khớp" là hiệu ứng **cấu trúc**, có y hệt ở twin.
6. **Dữ liệu thật**: tín hiệu tương tác yếu (E020) và KAN-only tốt nhất (E044) ⇒ ngay cả một surrogate tương tác hoàn hảo cũng khó có lợi trên các dataset y sinh uy tín này; giá trị thực tế (nếu có) nằm ở diễn giải/calibration/tính đơn giản, không ở AUROC.
7. **G2**: α thất bại toàn diện; γ không thoả đúng chữ vì twin quantum-inspired vượt EBM khi có tương tác bậc ≥ 3 ⇒ β. Phần β còn phải chứng minh: phương pháp quantum-inspired có giá trị trên dữ liệu thật (P8).
8. **P8 vòng 1 (E050)**: hai phương pháp cổ điển lấy cảm hứng từ lý thuyết (LCAM = twin trên light cone đồ thị học; AFLR = additive + CP hạng thấp) ngang baseline mạnh nhất nhưng không hơn; LR class-balanced mạnh nhất 3/4 dataset ⇒ dữ liệu development gần cộng tính, không có "chỗ" cho lợi ích tương tác qua AUROC (F-015). Trên synthetic, EBM (bin + boosting + bagging) mạnh hơn Fourier-logistic ⇒ lợi thế của EBM ở n ≥ 400 nhiều khả năng đến từ ensemble/boosting chứ không từ cơ sở hàm — giả thuyết cho vòng 2 (LCAM-bag), chưa kiểm. Hệ quả: phần "phương pháp mới" của β chưa đứng được ⇒ γ là kịch bản trung thực nhất hiện nay.
9. **Bài học tổng quát**: một claim "lượng tử giúp học tương tác" chỉ đáng tin khi đã vượt surrogate cổ điển **cùng support, cùng bậc, cùng ngân sách tuning**, với topology không oracle, nhiều seed, và Holm — "certify before claim" (I-37).

## 11. Hướng phát triển (đề xuất của agent, xếp theo giá trị kỳ vọng / chi phí)

### 11.1 Hoàn tất β (chỉ áp dụng nếu vòng 2 P8 cho ứng viên qua — vòng 1 không có, D-035)
1. P9: cơ chế của phương pháp qua sàng lọc (ablation: bỏ tương tác, đổi K, đổi bộ học đồ thị; ổn định interaction recovery qua fold — I-40); sample-efficiency n ∈ {50, 100, 200, full}.
2. P10 → G3: khoá spec + code sạch + unit tests + addendum A5 (kiến trúc, siêu tham số, ngân sách, danh sách so sánh confirmatory) **trước** khi mở DS-04/DS-14/DS-16 và synthetic 1000–1019.
3. P11 confirmatory; P12 claims + adversarial review; keep-all sensitivity (một lần, D-024) trên kết quả chính.

### 11.2 γ (kịch bản khuyến nghị sau E050; vẫn công bố được, có thể mạnh hơn)
Paper "certify before claim" cho QML tabular lâm sàng, gồm: (a) audit tái lập KQML-Liver (F-001..F-010, F-007 leakage); (b) dequantization ladder 1 qubit trên 5 dataset (F-014); (c) twin certification RQ\*-mq trên synthetic có ground truth (F-011..F-013); (d) lý thuyết reachable-term (Thm C/T/T\*); (e) bộ công cụ: synthetic suite + reachable-term audit + twin + protocol pre-register (I-33, I-37); (f) tuỳ chọn: mô phỏng tỉ lệ "advantage" dương tính giả (I-42/H-P22) và inflation do loại ca khó (I-43/H-P23) — làm cho phần negative có tính tổng quát; (g) benchmark E050: twin quantum-inspired non-inferior nhưng không hơn LR/EBM trên 4 dataset development (F-015) — kết quả âm có giá trị cho cộng đồng QML tabular.

### 11.3 Hướng lý thuyết còn mở (giá trị cao, chi phí thấp — chỉ cần máy CPU)
- Hoàn tất novelty mức Pauli-path của Thm T\*/C (đã kiểm L-035, L-036, L-097, L-098 trong `literature/NOVELTY_CHECK_THEORY_2026-12-09.md`; còn: companion paper L-036, bài trích dẫn L-036, Strobl et al., Angrisani/Rudolph) trước khi claim; viết chứng minh gọn cho paper.
- I-34: hạng Jacobian (θ → hệ số Fourier) vs chiều twin — "bậc tự do hiệu dụng" của PQC nhiều qubit; tổng quát hoá F-009 (độ đo 0) sang m qubit.
- I-36: cận generalization qua trần biên độ hệ số (L-036) so với ridge norm của twin — có thể giải thích vì sao twin ≥ PQC.
- H-P06/I-18: zero cấu trúc (GF(2)) có quan trọng khi học không — thí nghiệm nhỏ, kết nối lý thuyết với hiệu năng.
- I-50: định lý support tương tự cho mô hình message-passing cổ điển trên đồ thị (bán-divergent; tách insight khỏi lượng tử).

### 11.4 Hướng thực nghiệm phụ (nếu còn ngân sách)
- H-P07/H-P08/I-19: vì sao all-to-all kém khớp (phương sai vs tối ưu hoá) — cơ chế "topology matters".
- H-P17/I-23: entanglement mạch đã train có giải thích gì sau khi kiểm soát support (B12).
- H-P14/I-16: bộ học hyperedge tốt hơn FAST ở n nhỏ (bottleneck của mọi mô hình có cấu trúc khi không oracle).
- I-46: ràng buộc đơn điệu lâm sàng cho KAN/additive ở n nhỏ; I-48: decision curve/net benefit; I-51: TabPFN như cận trên small-n (chỉ để định vị, không phải đối thủ phải thắng).
- H-P20/I-45: trần nhãn ILPD (giới hạn thông tin) — giải thích vì sao mọi mô hình kẹt 0.75–0.77.
- Đóng RQ\*-1q **hình thức**: tăng outer repeats (10×5) chỉ cho PQC vs FourierLink full tại n = full (rẻ: không cần n-sweep).

### 11.5 Không nên làm (đã chứng minh vô ích hoặc người dùng đã quyết)
Thêm tái lập 18 dòng/keep18 (D-024); dataset không uy tín (D-028); PQC phần cứng thật (D-011: chỉ simulator); tiếp tục tìm α trên synthetic bậc 2–5 với surrogate đã có (F-011..F-013); arm H-P02 (không trigger).

## 12. Bài học phương pháp và vận hành (đừng lặp lỗi)
- **Thống kê**: Nadeau–Bengio với n_train = n subsample rất bảo thủ ở n nhỏ ⇒ TOST ±0.02 gần như không thể đạt với 25 fold; muốn claim tương đương phải thiết kế power từ đầu. Báo cáo kèm sensitivity n_pool.
- **Ngân sách tuning bằng nhau** giữa các arm (A3/A4); KAN-only 1 cấu hình vẫn thắng ⇒ kết luận bảo thủ.
- **Mọi lựa chọn trong inner CV** (đồ thị, k, siêu tham số, ngưỡng, early stopping); smoke test không dùng để chọn; hiệu chỉnh dải siêu tham số chỉ trên inner-val của repeat 0 / fold 0 và phải khai báo (A4).
- **Confound bậc tương tác**: so PQC (bậc cao) với EBM (bậc ≤ 2) là không công bằng — luôn có đối chứng cùng bậc (E040 → E041/E043).
- **Orchestrator / Kaggle**: một `orch.py run` tại một thời điểm (truyền nhiều `--exp`); regex lỗi tạm thời phải tránh khớp chữ số trong slug; `seed_pattern` + `max_script_mb` (script ~6 MB bị Kaggle từ chối SaveKernel 400 — lỗi thật là bundle quá lớn, không phải tài khoản); commit trước khi submit (bundle sạch); background job bị giới hạn 2 giờ — chạy lại `orch.py run` để thu tiếp (job trên Kaggle không mất).
- **Import module trùng tên** (`run.py` ở nhiều thí nghiệm): nạp bằng `importlib` với tên riêng.
- **Baseline mạnh nhất theo AUROC ≠ baseline hiệu chuẩn tốt nhất**: LR class-balanced thắng AUROC nhưng ECE cao (DS-17 0.143, DS-08 0.215) ⇒ lợi thế phụ Brier/ECE "so với baseline mạnh nhất" có thể giả tạo; vòng sau nên so Brier/ECE với baseline hiệu chuẩn tốt nhất (EBM/HGB) hoặc LR không cân bằng lớp — khai báo trước.
- **EBM rất chậm** (≈ 25 s/cấu hình DS-08, 127 s parity3 n=400): job EBM là đuôi dài của lưới (E050 chờ ~1 giờ cho 3 job EBM cuối) ⇒ chia nhỏ unit EBM (units_per_job nhỏ hơn) hoặc giảm outer_bags khi sàng lọc.
- **CPU local** 4 lõi: chia worker hợp lý (E046 tuần tự quá chậm → 3 worker).

## 13. Mốc literature then chốt (đầy đủ: `literature/LITERATURE_REGISTRY.md`, `literature/DEEP_READ_SYNTHESIS.md`, `literature/NOVELTY_CHECK*.md`)
- Prop-1 (1 qubit re-uploading = trig poly) đã biết: L-004, L-030, L-053.
- Fourier wall / dequantization: L-038; QKAN tái tạo cổ điển, lợi ích = regularization ngầm: L-058, L-059.
- Topology theo tương quan feature (không phải đồ thị tương tác của target), không thắng nhất quán: L-050, L-051.
- Light cone / Pauli-path / selection rules: L-035, L-036, L-037, L-098; mạch không entangle ⇒ tensor hệ số rank-một: L-099.
- fANOVA purification: L-084. Nguồn 18 dòng: Donaire et al. 2026 (F-007, `literature/Q07_18ROWS.md`).
- Citation chưa xác minh đầy đủ được đánh `[UNVERIFIED]` trong registry.

## 14. Các hướng nghiên cứu ứng viên (CD, P5) — trạng thái (`ideas/NOVELTY_MATRIX_AND_RANKING.md`; 53 ý tưởng đủ 12 trường ở `ideas/IDEA_BANK.md`; 25 RQ ở `ideas/RQ_REGISTRY.md`)
| CD | Hướng | Trạng thái |
|---|---|---|
| CD-1 | Twin certification trên reachable support | **xong ở mức thăm dò** (E043, E046, E047) — kết quả trung tâm của β/γ; còn: TOST δ_S hình thức, seed 10–19 |
| CD-2 | Topology không oracle + n-sweep (H-S05 pre-register) | **xong** (E045): âm |
| CD-3 | Fourier wall + twin low-rank + đếm bậc tự do | **xong phần thực nghiệm** (E047): CP đóng wall; phần đếm bậc tự do (I-34) chưa làm |
| CD-4 | Cơ chế "topology matters" (phương sai/tối ưu hoá/vật cản; entanglement) | **chưa làm** (H-P06..H-P08, H-P17) |
| CD-5 | Đóng RQ\*-1q có kiểm soát | **xong** (E044): đóng thực chất, chưa đóng hình thức |
| CD-6 | Lý thuyết support + vật cản, kiểm chứng đối kháng | **xong phần chính** (Thm C/T/T\*/symplectic; review + người đọc thứ hai); còn novelty Pauli-path, I-36 |
| CD-7 ⟂ | Meta-science claim QML tabular (FP-rate, inflation hard-case, certify-before-claim, meta-audit) | **chưa làm** — ứng viên mạnh cho γ |
| CD-8 ⟂ | Cấu trúc target lâm sàng + trần nhãn + synthetic twin của dataset | **chưa làm** (gián tiếp: E020, E044, E050) |
| CD-9 | Phương pháp có điều kiện sau G2 (LCAM, KAN-main + residual, Fourier-KAN cấu trúc) | **P8 vòng 1 = E050** (LCAM, AFLR): không qua — §5, D-035 |
