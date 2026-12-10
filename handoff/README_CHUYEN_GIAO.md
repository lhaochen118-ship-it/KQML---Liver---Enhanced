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

## 0. Tóm tắt một trang

1. **Công trình gốc (KQML-Liver)**: hybrid KAN + PQC cho ILPD. Tái lập **chính xác** (confusion matrix TP81/FN0/TN10/FP20). Nhưng: (i) PQC thực thi chỉ 1 qubit, không entanglement ⇒ là đa thức lượng giác 1 biến bậc ≤ 14, và cụ thể là họ con parity ~14 chiều của FourierLink 29 hệ số; (ii) dưới CV 5×5, KQML kém LR/SVM/EBM (−0.06…−0.17 AUROC); (iii) 18 dòng bị loại trước split xuất phát từ việc loại dòng dựa trên lỗi phân loại trên test set của một paper khác ⇒ lạc quan hoá metric; (iv) accuracy/recall ở ngưỡng 0.5 không phân biệt được KQML với bộ phân loại hằng.
2. **Câu hỏi trung tâm (RQ\*)**: module lượng tử có đóng góp inductive bias (nhất là cho tương tác giữa thuộc tính) mà thành phần cổ điển cùng ngân sách không tái tạo được không? Tách RQ\*-1q (link 1 qubit của KQML) và RQ\*-mq (PQC nhiều qubit, topology theo đồ thị tương tác).
3. **Kết quả Stage II**: **không có lợi thế lượng tử nào** sống sót trước surrogate cổ điển cùng cấu trúc — ở mọi bậc tương tác, có/không oracle, cả "Fourier wall". Trên dữ liệu thật, link 1 qubit ≈ FourierLink cổ điển và **kém việc bỏ hẳn link** (KAN-only tốt nhất 20/20 ô).
4. **Lý thuyết (dương)**: tập term ANOVA biểu diễn được của PQC re-uploading được mô tả chính xác bằng light cone đại số + parity Pauli-path (Thm N, C, T, T\*, tính chặt cone symplectic) — proved (reviewed, giả định tường minh).
5. **G2 = β**: đóng góp = dequantization/twin certification + lý thuyết reachable-term + audit KQML + phương pháp quantum-inspired cổ điển (P8). P8 vòng 1 (E050): xem §5.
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
| P8 vòng 1 | xem §5 | [development + thăm dò] | E050 |

Phương pháp/ý tưởng đã thử và thất bại (không xoá, để tránh lặp): tuning PQC rộng hơn (E042); PQC topology học bằng FAST (E045); prior phổ MAP cho FourierLink (E044); M-α1/M-α2 bị bỏ sau G2; arm H-P02 (Random14/Deg7) không chạy vì không trigger.

## 3. Bảng thí nghiệm (đầy đủ: `experiments/EXPERIMENT_REGISTRY.md`)

| ID | Nội dung | Kết quả | Dấu |
|---|---|---|---|
| E000 | Audit sơ bộ ILPD, 18 dòng | F-002, F-003, F-004 | − (cho paper gốc) |
| E001 | Cấu trúc tầng lượng tử | 1 qubit, trig poly bậc 14 (F-001) | − |
| E010 | Tái lập chính xác | trùng bit (F-005) | + (tái lập) |
| E011/E012 | CV 5×5 + 11 ablation | mọi thành phần lượng tử bỏ được (F-010) | − |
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
| E050 | P8 screening LCAM/AFLR | xem §5 | xem §5 |
| E900/E901 | Orchestrator smoke; chéo backend | OK | + (hạ tầng) |

## 4. Quyết định quan trọng (đầy đủ: `docs/DECISION_LOG.md`, D-001..D-035)
- D-010 → D-024: **drop18** là dữ liệu chính (người dùng quyết định, giảm tái lập); keep-all chỉ là một sensitivity ở kết quả chính cuối.
- D-020: tách RQ\*-1q / RQ\*-mq. D-023: dùng 16 tài khoản Kaggle (chủ tài khoản đồng ý). D-028/D-029: **chỉ dataset uy tín**; phân vùng cuối: exploratory = synthetic 0–9 + DS-01 ILPD drop18; development = DS-08 Cleveland, DS-17 Colon, DS-18 FLChain (pool 2000), DS-19 Hungarian; **confirmatory (khoá, chưa chạm)** = DS-04 Mayo PBC, DS-14 Heart Failure, DS-16 GBSG2, synthetic 1000–1019; sanity DS-02, DS-10; dự trữ DS-20 Rotterdam.
- D-027: G1 đạt (trigger T2). `docs/PREREGISTRATION.md` v1.0 + A1–A4 khoá protocol (AUROC primary; δ_S 0.01, δ_R 0.02; Nadeau–Bengio; Holm).
- D-034: **G2 = β**. D-035: kết quả sàng lọc P8 vòng 1 (§5).

## 5. P8 vòng 1 — E050 (sàng lọc khai báo trước, `methods/P8_METHOD_PORTFOLIO.md` §5)
__E050_RESULTS__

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
- Q-02 (merge vào `main`?) chưa trả lời — chưa merge.

## 8. Việc tiếp theo (khi người dùng cho chạy tiếp)
__NEXT_ACTIONS__
