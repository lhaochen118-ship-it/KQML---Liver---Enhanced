# PHỤ LỤC ĐẦY ĐỦ — tài liệu chuyển giao KQML-Liver-Enhanced (2026-12-10)

Bổ sung cho `handoff/README_CHUYEN_GIAO.md` (đọc README trước). Mục tiêu: **không sót nội dung hữu ích** — mọi quyết định, câu hỏi, thí nghiệm, ý tưởng, RQ, mệnh đề lý thuyết, literature, audit, dataset, protocol, rủi ro, và các mâu thuẫn tài liệu. Nội dung được rút từ file trong repo (nguồn ghi ở cuối từng phần); trạng thái suy ra từ findings mới hơn ghi "cập nhật". Không chứa token/credential.

Mục lục: L. Chỉ thị người dùng · I. Quyết định D-001..D-035 · J. Câu hỏi Q-01..Q-10 · K. Số liệu từng thí nghiệm · A. Ý tưởng I-01..I-53 · B. RQ + GAP · C. Novelty/CD/rủi ro direction · D. Lý thuyết · E. Literature · F. Audit & báo cáo · G. Dataset · H. Protocol, chiến lược, rủi ro, Master Plan · M. Mâu thuẫn tài liệu · N. Giới hạn từng thí nghiệm · O. Nhánh song song trên `main` · P. Tài khoản Kaggle (alias) · Q. Ghi chú repo khác · R. Negative results NR-001..NR-019 · S. Claim–Evidence Matrix (OC-01..OC-09, C-01..C-06) · T. Dữ kiện vận hành.

## L. Chỉ thị của người dùng (toàn bộ, theo thứ tự — phiên sau phải giữ)
1. Thực thi Master Prompt (V3.1 → V3.2) tự chủ; notebook = code paper, CSV = dữ liệu ILPD; mục tiêu bài báo Q1 (D-012: không ước lượng được xác suất accept).
2. Duyệt Strategy S + Master Plan v0.1 (D-009).
3. Q-01: loại 18 dòng (D-010); sau Q-07/Q-08: "Ko cần reproduce quá nhiều. Bỏ 18 dòng đó đi." (D-024) — không chạy thêm keep18; chỉ một sensitivity keep-all ở kết quả chính cuối.
4. Chỉ simulator (D-011); được chạy nhiều cấu hình mạch (D-013).
5. Cho phép tối đa 3 agent song song (D-018).
6. Kaggle: 16 tài khoản của teammates đã đồng ý (D-023); token không bao giờ vào repo/log/commit/handoff; không dùng tài khoản để lách quota.
7. "Hãy chọn dùng những datasets uy tín. Ko dùng đồ tào lao, tạp nham" (D-028).
8. Báo tiến độ khi được hỏi; khi một lưới job xong thì tạm dừng nếu được yêu cầu ("xong hết … job này thì tạm dừng mai tôi prompt cho chạy tiếp").
9. (2026-12-10) Viết tài liệu chuyển giao đầy đủ mọi finding dương/âm, thí nghiệm, hypothesis, suy luận, hướng phát triển, "không sót nội dung hữu ích nào"; commit lên nhánh chat; **dừng, không chạy tiếp**.

## I. Toàn bộ quyết định D-001..D-035 (một dòng mỗi quyết định; chi tiết `docs/DECISION_LOG.md`)

| ID | Quyết định | Ai quyết | Trạng thái hiện tại |
|---|---|---|---|
| D-001 | Làm trên branch phát triển thay vì `main` (không có quyền push `main`) | agent (ràng buộc môi trường) | còn hiệu lực; Q-02 (merge) chưa trả lời; branch hiện tại `claude/happy-thompson-819fjn` |
| D-002 | Công trình gốc vào `original/` (chỉ đọc), commit gốc `c49b57f…`; gồm cả `1-82-80.ipynb` + LICENSE khôi phục từ git history | agent | còn hiệu lực |
| D-003 | Khôi phục ILPD từ git history repo gốc (sha256 `087742ae…bac3`, 583 × 11); license UCI CC BY 4.0 | agent | còn hiệu lực |
| D-004 | Môi trường pinned Python 3.11 với đúng version thư viện gốc (gốc chạy 3.10 trên Kaggle) | agent | còn hiệu lực (Kaggle py3.13 được phép sau E901) |
| D-005 | Chạy audit sơ bộ E000/E001 trước khi thiết kế chiến lược → PF-01..PF-04 | agent | xong |
| D-006 | Thiết kế 5 chiến lược A–E + tổng hợp S; sensitivity trọng số (B và D thay nhau dẫn: Dirichlet 38.5% vs 35.6%; A ≈ 0%) | agent | xong |
| D-007 | Đề xuất chọn Strategy S | agent → người dùng duyệt (D-009) | đã duyệt |
| D-008 | Đề xuất mặc định giữ 18 dòng | agent | **bị thay** bởi D-010 |
| D-009 | Người dùng duyệt Strategy S + Master Plan v0.1; P2 ∥ P3 | người dùng | xong |
| D-010 | Q-01: loại 18 dòng (drop18) là cấu hình chính; ràng buộc integrity: nêu tiêu chí, sensitivity keep-all, không tiêu chí phụ thuộc mô hình | người dùng | còn hiệu lực (xác nhận lại ở D-024) |
| D-011 | Q-03: chỉ simulator, không claim phần cứng | người dùng | còn hiệu lực |
| D-012 | Q-04: venue mở; mục tiêu "≥ 90% khả năng accept Q1" — ghi nhận trung thực: không ước lượng được xác suất; venue chọn ở P13 theo α/β/γ | người dùng | còn hiệu lực |
| D-013 | Q-05: được chạy nhiều cấu hình mạch (PQC 2–3 qubit QAOAEmbedding); shape `(L, 2n−1)` của notebook chỉ đúng n = 1, 2 | người dùng | xong (E012) |
| D-014 | Áp dụng Master Prompt V3.2; Master Plan v0.2; S′ = S + parallel portfolio | agent | còn hiệu lực |
| D-015 | Thiết kế orchestrator: kernel tự chứa (bundle base64 theo commit), backend local = cùng script, registry append-only, retry chỉ lỗi hạ tầng | agent | còn hiệu lực |
| D-016 | Pin Kaggle (gỡ jax/jaxlib, torch 2.9.1+cpu); cho trộn backend sau E901 (AUROC trùng 1e-6) | agent | còn hiệu lực |
| D-017 | Pool 16 tài khoản: ban đầu chỉ bật 1 vì chưa xác nhận đồng ý; khuyến nghị tạo lại token | agent | **bị thay** bởi D-023 |
| D-018 | ≤ 3 agent song song; P4 bắt đầu song song P2/P3 | người dùng | còn hiệu lực |
| D-019 | Q-07 trả lời (Donaire et al. 2026 loại 18 bản ghi khỏi test set của họ vì phân loại sai 10/10 lần — tiêu chí phụ thuộc kết quả test); đề xuất đổi sang keep-all | agent (đề xuất) | **không áp dụng** (người dùng chọn D-024) |
| D-020 | Tách RQ\* → RQ\*-1q / RQ\*-mq; baseline bắt buộc B1–B12 | agent | còn hiệu lực |
| D-021 | Chấp nhận synthetic suite (13 họ, 80 tests); G1-F4 đạt ở mức "pipeline đúng"; ràng buộc T-INT (thang logit, topology không khớp cùng số cạnh, interventional ground truth...) | agent | còn hiệu lực |
| D-022 | Định vị đóng góp lý thuyết RQ\*-mq; topology phải qua reachable-term audit trước khi train (tránh ring-4 CZ) | agent | còn hiệu lực; review xong (D-031, D-033) |
| D-023 | Q-09: bật cả 16 tài khoản Kaggle (chủ là teammates đã đồng ý) | người dùng | còn hiệu lực (token phải nạp lại mỗi phiên) |
| D-024 | Q-08: giữ drop18 làm chính; dừng tái lập thêm (E012_keep18 dừng 7/40 job); kết quả chính cuối (P11) kèm một sensitivity keep-all | người dùng | còn hiệu lực |
| D-025 | Novelty lý thuyết sau L-035, L-097: còn Thm C + Prop P2/Cor P2′ (novel-as-far-as-searched); Lem P, Thm T, F-009 là công cụ, trích L-035/L-036/L-030; đóng góp nhỏ/kỹ thuật | agent | còn hiệu lực (cần kiểm Pauli-path) |
| D-026 | Phân vùng dataset ban đầu (14 dataset) + integrity: E020 đã chạm vài dataset confirmatory | agent | **bị thay** bởi D-028/D-029 |
| D-027 | Prereg v1.0 đóng băng (sha256 `66a10cfe…`); G1 đạt; trigger T2 (T-INT chủ yếu synthetic) | agent | còn hiệu lực |
| D-028 | Chỉ dataset uy tín (tiêu chí R1–R5); loại DS-03, 05, 07, 09, 11, 12, 13, 15 | người dùng | còn hiệu lực |
| D-029 | Phân vùng cuối (addendum A2, sha256 `218ee6b3…`): dev DS-08/17/18/19; confirmatory DS-04/14/16 + synthetic 1000–1019; dự trữ DS-20 | agent | còn hiệu lực |
| D-030 | P5 vòng 1 chấp nhận (25 RQ, 53 ý tưởng, 9 CD, 24 hypothesis); ưu tiên CD-1 → CD-2 → CD-3; A3 (sha256 `969bcbba…`) | agent | xong |
| D-031 | Review lý thuyết: không lỗi toán ở mục proved, nhưng giả định phạm vi (độ đo đều, W₀) phải nêu; F9.4 proved (computer-assisted); claim không chuyển sang KQML/ILPD | agent | còn hiệu lực |
| D-032 | Chạy E044 stage A + B một lần, kèm arm Σ xáo trộn; A4 (sha256 `9eb67526…`) | agent | xong |
| D-033 | Người đọc thứ hai: Thm T, C, cone symplectic proved; Conj T\* → Thm T\* với A1–A6; chiều ngược P2 chỉ đúng khi có W₀; E047 đóng α cuối | agent | còn hiệu lực |
| D-034 | G2 = β; bỏ M-α1/M-α2; xét lại → γ nếu P8 không có ứng viên | agent | còn hiệu lực |
| D-035 | P8 vòng 1: không ứng viên qua; vòng 2 hoặc γ để phiên sau quyết (khuyến nghị γ) | agent | **mở** — phiên sau ghi D-036 |

## J. Câu hỏi gửi người dùng Q-01..Q-10

| ID | Câu hỏi | Trả lời / trạng thái |
|---|---|---|
| Q-01 | 18 dòng bị loại: giữ hay loại? | loại (D-010, xác nhận D-024) |
| Q-02 | Merge branch vào `main`? | **chưa trả lời**; lưu ý: nhánh cũ đã được merge vào `main` sớm (`94e3b5b`), sau đó `main` và nhánh này phân kỳ — xem mục O |
| Q-03 | Phạm vi quantum hardware? | chỉ simulator (D-011) |
| Q-04 | Ưu tiên venue biomedical vs ML/QML? | venue mở, chọn ở P13 (D-012) |
| Q-05 | Ghi chú mâu thuẫn tài liệu: `RESEARCH_STRATEGY_SELECTION.md` ghi Q-05 = "liên hệ với paper ACIVS đang review", còn D-013 ghi Q-05 = "được chạy nhiều cấu hình mạch". Câu trả lời đã ghi: được chạy nhiều cấu hình mạch (D-013). **Quan hệ với paper ACIVS 2026 (overlap, disclosure, extended-work policy) chưa được giải quyết rõ** — Master Plan P13.4, rủi ro R-11 | một phần |
| Q-06 | Duyệt Strategy S + Master Plan v0.1? | duyệt (D-009) |
| Q-07 | Paper nào khuyến nghị loại 18 dòng, tiêu chí gì? | Donaire et al. EAAI 2026 — không khuyến nghị; loại khỏi test của họ theo lỗi phân loại (F-007, D-019) |
| Q-08 | Sau Q-07: giữ drop18 hay chuyển keep-all? | giữ drop18, giảm tái lập (D-024) |
| Q-09 | Dùng cả 16 tài khoản Kaggle? | có, teammates đồng ý (D-023) |
| Q-10 | Dataset nào đủ uy tín? | chỉ dataset uy tín R1–R5 (D-028/D-029) |

## K. Chi tiết số liệu từng thí nghiệm (theo `experiments/EXPERIMENT_REGISTRY.md` + README/summary từng thư mục)

| ID | Số liệu chính |
|---|---|
| E000 | 15/18 dòng bị loại là âm tính; 10/15 bị LR phân loại sai OOF (vs 13% ở các ca âm khác) ⇒ tập bị loại giàu "ca khó"; LR AUROC 0.815 vs gốc 0.700 trên cùng split gốc; LR CV AUROC 0.750 (giữ 18) / 0.763 (loại 18) |
| E001 | 1 qubit, 0 cổng 2-qubit, 14 cổng mã hoá; output là trig poly bậc 14 (phần dư bậc > 14 ≤ 1.3e-16) |
| E010 | Tái lập chính xác split gốc: TP 81 / FN 0 / TN 10 / FP 20, AUROC 0.6996; fast mode trùng; PQCSim khớp PennyLane ≤ 1e-5 |
| E011/E012 | CV 5×5 + 11 cấu hình ablation (dequantization Fourier, KAN-only, weighting, features, MLP backbone, 2–3 qubit): mọi thành phần lượng tử bỏ được không mất AUROC (F-010; chi tiết `reports/BASELINE_VERIFICATION_REPORT.md`, xem mục F) |
| E013 | 9 baseline nested, 2 nhánh × 25 fold: SVM 0.775, EBM 0.768, LR 0.764 vs KQML 0.708 (best_val) / 0.623 (last) |
| E020 | Chỉ DS-15 có ΔEBM > 0 (+0.033) nhưng LR ≥ EBM_pair (nghi artifact cộng tuyến; DS-15 sau đó bị loại); ILPD ΔEBM −0.002 [−0.011, +0.007]; 3 dataset trần hiệu năng |
| E021 | 80/80 tests; oracle TII recall 1.00 ở 11/11 họ có tương tác; EBM pair − add: +0.120 (sparse_low), +0.358 (XOR), −0.004 (additive), −0.004 (parity3, cả hai ≈ 0.5) |
| E030 | 0/2280 vi phạm chiều cần của light-cone; algebraic cone giải thích 2270/2280; zero cấu trúc chỉ xuất hiện với CZ; ngoại lệ term-level ring-4 CZ L=2 |
| E031 | g = cos φ·E + sin φ·O, sai số ≤ 1.1e-15 (mạch PennyLane thật) |
| E032 | F-009 sai số ≤ 4.8e-15; Conj T\* khớp 2280/2280 + 150/150 + 21; P2′ xác nhận K_{2,4}, K_{3,2}, ladder 2×3 |
| E040 | 70/70: topology khớp ≫ không khớp trong họ PQC (+0.08…+0.44); EBM cùng cặp ≥ PQC mọi family pairwise (+0.02…+0.07); parity3 PQC > EBM (confound bậc) |
| E041 | parity3 n=1000: hgb_matched 0.942 ≈ PQC 0.941; n=200: PQC 0.887 ≫ HGB/MLP ≈ 0.50–0.56 |
| E042 | Tuning PQC (L ∈ {1..4} × lr) +0.02…+0.08 ở n=200 nhưng PQC < EBM khớp ở chain/star/xor (0/5 seed thắng); ≈/< twin |
| E043 | 420 fit: twin ≥ PQC khớp 13/14 ô; parity3 n=200 twin 0.914 vs PQC 0.887 |
| E044 | 600/600 unit, 7500 dòng, 140 contrast: \|Δ\| PQC − FourierLink ≤ 0.052 (registry ghi 0.046 cho contrast chính), 0/60 có ý nghĩa; MAP ≈ MAP-shuffled; KAN-only tốt nhất 20/20 ô (+0.011…+0.060, TB +0.028); PQC − KAN-only âm 20/20 (−0.012…−0.068; CI90 loại 0 ở DS-08 n=200, DS-18 full, DS-19 n=200); Brier PQC < fourier_full 14/20, PQC > kan_only 16/20 |
| E045 | 210/210: quy tắc α 0/21 ô; PQC_learned < bar cổ điển tốt nhất 21/21 ô |
| E046 | parity3 twin_cone 0.629 vs PQC_learned 0.671 (n=400), 0.545 vs 0.547 (n=1600); khoảng cách thu hẹp từ +0.17 còn +0.04; HGB 0.678 ≥ PQC; oracle n=400 twin 0.929 vs EBM 0.511 |
| E047 | 240/240: Fourier wall chỉ ở product_k5 n=800 (twin đầy đủ ~3000 hệ số; twin 0.715 vs PQC 0.768) nhưng CP low-rank (R ≤ 4) ≥ PQC; 0 ô α; 0 ô PQC > mọi cổ điển |
| E050 | xem §5 README chính (bảng AUROC đầy đủ, Δ + CI90, lợi thế phụ, synthetic) |
| E900 | local a1 OK; Kaggle a1 lỗi import pennylane (jax) → a2 OK |
| E901 | Kaggle py3.13 ≡ local py3.11: AUROC trùng 1e-6, cùng best_epoch (5 fold) |

Ghi chú mâu thuẫn nhỏ: registry ghi \|Δ\| ≤ 0.046 cho E044, README/F-014 ghi ≤ 0.052 (0.052 tính trên mọi contrast PQC − FourierLink kể cả parity/MAP; 0.046 là contrast đầy đủ). Không ảnh hưởng kết luận.



Ngày tổng hợp: 2026-12-10. Trạng thái cập nhật theo `handoff/README_CHUYEN_GIAO.md` (§1–§14), `findings/FINDINGS_REGISTRY.md` (F-001..F-015), `experiments/EXPERIMENT_REGISTRY.md` (tới E050). Các file `ideas/*` và `ideas/RQ_REGISTRY.md` ghi ngày 2026-12-09 (P5 vòng 1, trước E041–E050) ⇒ cột "trạng thái hiện tại" dưới đây là cập nhật của phụ lục này, không phải nội dung gốc của registry. "(chưa rõ)" = không tìm thấy bằng chứng trong các file đã đọc.

Bối cảnh rút gọn: G2 = β (D-034). E040–E047: mọi lợi ích PQC nhiều qubit được twin cổ điển cùng cấu trúc tái tạo (F-011..F-013). E044: link 1 qubit ≈ FourierLink, KAN-only tốt nhất 20/20 ô (F-014). E050 (P8 vòng 1): LCAM (I-29) và AFLR (I-03 + E047, gần I-20/I-09) không qua sàng lọc — non-inferior (LCAM 3/4, AFLR 1/4) nhưng không lợi thế phụ; LR class-balanced mạnh nhất 3/4 dataset development (F-015, D-035). Khuyến nghị agent: chuyển γ, vòng 2 P8 chỉ khi có giả thuyết cụ thể (handoff §8).

Mã X-1..X-9 (PRIORITY_AND_DEPENDENCIES) là mã tạm: X-1 ≈ E042+E043 (+E046), X-2 = kiểm lý thuyết đối kháng (H-P04/H-P05, `theory/`), X-3 = E044, X-4 = E045 (nửa đầu n ∈ {100,400,1600}), X-7 = E047; X-5, X-6, X-8, X-9 chưa chạy.

---

## A. Toàn bộ ý tưởng I-01..I-53

Khối (IDEA_BANK): A (RQ\*-1q) I-01, I-08, I-11..I-14 · B (RQ\*-mq/T-INT) I-02, I-15..I-27 · C (phương pháp) I-03, I-04, I-09, I-28..I-32 · D (lý thuyết) I-05, I-33..I-36 · E (protocol, γ) I-06, I-10, I-37..I-39 · F (diễn giải/calibration) I-07, I-40, I-41 · G ⟂ divergent I-42..I-53 (I-50, I-53 bán-divergent). Score = V·F·G (NOVELTY_MATRIX §2), verdict novelty: K/PK/N/U.

| ID | Tên | Nội dung cốt lõi (cơ chế + cách kiểm) | RQ/H liên quan | Trạng thái hiện tại |
|---|---|---|---|---|
| I-01 | Dequantization ladder chuẩn | Thay PQC lần lượt bằng lớp hàm lồng nhau (PQC → FourierLink parity → FourierLink 14 → spline → linear → bỏ head); nấc đầu tiên mất AUROC > δ_R định vị tính chất cần. Score 45, PK. | RQ-01, RQ-12; H-P01, H-S01 | **Đã làm phần lớn**: E012 (C01/C02 ≈ C00, F-010) + E044 (PQC/FourierLink full/parity/MAP/KAN-only, 5 dataset; PQC ≈ FourierLink, KAN-only tốt nhất 20/20, F-014). Chưa có nấc spline/linear riêng (chưa rõ). |
| I-02 | Interaction-structured entanglement (seed) | CZ theo đồ thị tương tác ước lượng của target; L chọn để graph ball phủ hyperedge. Cơ chế = inductive bias cấu trúc như GA2M. Score 12. | RQ-03; H-S05 | **Đã làm** E040 (khớp ≫ không khớp +0.08…+0.44 trong họ PQC) nhưng EBM cùng cặp ≥ PQC; **gộp** thành arm của I-15/I-22 (F-011). |
| I-03 | KAN main + residual interaction, ràng buộc ANOVA | f = Σ g_i(x_i) + r(x), r chiếu trực giao phần additive (purification); r = PQC hoặc twin. Score 27, PK. | RQ-08; H-P18 | **Đã thử dạng cổ điển** = AFLR (M-β2, I-03 + E047) trong E050: **không qua** sàng lọc (non-inferior 1/4, không lợi thế phụ; F-015, D-035). Bản r = PQC: không làm (không còn cơ sở α). |
| I-04 | PQC làm edge function KAN có điều khiển phổ | Thay B-spline bằng 1 qubit DR có scaling encoding. | RQ-11 | **Loại** (known: L-053/054/058/059; Prop-1). Phần prior gộp vào I-12. |
| I-05 | Cận bậc tương tác theo light-cone (Thm C / Prop P2) | Support mức feature = graph ball (generic, L > 1) + vật cản GF(2). Score 36, verdict N (lemma). | RQ-02; H-S04, H-P04 | **Proved (reviewed + người đọc thứ hai)**: Thm N/C/T/T\*, cone symplectic; E030 0/2280 vi phạm, E032; H-P04 600/600 cấu hình mới. Novelty Thm C: novel-as-far-as-searched (D-025); còn kiểm novelty mức Pauli-path (L-035, 2604.04292). |
| I-06 | Synthetic interaction benchmark | 13 family có ground truth ANOVA + adversarial; bổ sung family Fourier wall/obstruction. Score 30. | RQ-12, RQ-03 | **Đã xây** E021 (80/80 test, oracle recall 1.00); family Fourier wall (product/highrank/additive_k) dùng ở E047. Family "obstruction" (I-18): chưa. |
| I-07 | Diễn giải trung thực trên feature gốc khi có projection | Diễn giải qua hàm hợp/fANOVA trên input gốc + faithfulness (deletion/insertion, ROAR). Score 16. | RQ-05; H-S07 | **Chưa làm** (hạ ưu tiên; H-S07 chưa kiểm). |
| I-08 | Spectral-bias probing link re-uploading | Target 1-D tần số k\*; đo tốc độ học hệ số k\* cho PQC vs Fourier init ngẫu nhiên vs init khớp phổ. Score 20, PK→K. | RQ-16; H-S03, H-P24 | **Gộp vào I-12**; chưa kiểm trực tiếp (H-S03 chưa kiểm; O-001 chỉ là quan sát). |
| I-09 | Fourier-KAN cổ điển có cấu trúc tương tác học được | KAN additive Fourier + node nhân chỉ trên cạnh/hyperedge đồ thị học trong inner CV. Score 18, PK→K. | RQ-21, RQ-08; H-P18 | **Một phần được hiện thực trong LCAM** (M-β1 = I-29 + I-09) ở E050: không qua (F-015). Bản tham số hoá KAN: chưa làm. |
| I-10 | Re-evaluation protocol clinical tabular QML | Nested CV, AUROC chính, Nadeau–Bengio, Holm, TOST, B1–B12. Score 30. | RQ-12, RQ-06 | **Đã đóng băng** (`docs/PREREGISTRATION.md` v1.0 + A1–A4) và áp dụng E011–E050; là thành phần của I-37. |
| I-11 | FourierLink ràng buộc parity + control số bậc tự do | 4–5 arm cùng KAN: PQC, FourierLink 29 hệ số, cos φ·E + sin φ·O, không gian con ngẫu nhiên 14 chiều (Random14), Deg7; n-sweep. Score 64, N (control). | RQ-01, RQ-16; H-P01, H-P02 | **Đã làm phần chính** E044 (full/parity/MAP): 0/60 khác biệt; TOST ±0.02 không đạt (power) ⇒ H-P01 "không kết luận hình thức". Arm Random14/Deg7 (H-P02) **không chạy** vì không trigger. |
| I-12 | PQC như prior trên không gian hàm | Ước lượng Σ_k = Var[c_k] của link ngẫu nhiên; FourierLink MAP với penalty Σ c_k²/Σ_k; so PQC. Score 45, PK. | RQ-16; H-P03 | **Đã làm** (arm MAP + MAP-Σ xáo trộn trong E044): prior phổ không có tác dụng đo được; H-P03 chưa xác nhận (F-014). |
| I-13 | Khởi tạo khớp hàm (tách hình học tối ưu khỏi lớp hàm) | Init FourierLink bằng đúng hàm PQC ở init; đo hạng/phổ NTK K = JJᵀ theo epoch. Score 30, PK(U). | RQ-16, RQ-18 | **Chưa làm**. |
| I-14 | Head-swap trên latent KAN đóng băng | Train KQML, đóng băng KAN, thay head (PQC/Fourier/spline/LR trên z), fit lại head. Score 20, K. | RQ-01 | **Chưa làm** riêng (không thấy Exxx); RQ\*-1q đã đóng thực chất bằng E044 nên giá trị còn lại thấp. |
| I-15 | Reachable-support twin certification | Từ (G, L, encoding) tính reachable set R; twin = logistic trên tensor-product Fourier của các S ∈ R; về biểu diễn twin ⊇ PQC, chỉ còn câu hỏi thống kê. Score **125 (hạng 1)**, PK. | RQ-13, RQ-03; H-P09, H-P11 | **Đã làm** E043 (twin ≥ PQC 13/14 ô; parity3 n=200 0.914 vs 0.887), E046 (twin trên light cone, thu hẹp ngoại lệ parity3), E047 (CP). Kết quả trung tâm β/γ (CD-1, F-011..F-013). Còn: TOST δ_S hình thức, seed 10–19 (P9). |
| I-16 | Học đồ thị tương tác trong inner CV (không oracle), kể cả hyperedge | Estimator: FAST top-k, H-statistic, twin group-lasso, test 3-way trên phần dư; cùng G cho PQC và twin/EBM; đường cong chất lượng đồ thị → AUROC. Score 64, PK. | RQ-14; H-P12, H-P14 | **Đã làm với FAST** (E045): 0/21 ô α; hyperedge parity3 recall 0.07–0.13 ở n ≤ 400 (H-P14 hỗ trợ với FAST); H-P12 không hỗ trợ. Estimator khác (H, twin-L1, 3-way): **chưa thử**. |
| I-17 | Thiết kế đồ thị phủ hyperedge (ball-cover) | ILP nhỏ: G ít cạnh nhất sao cho mọi hyperedge ⊆ B_G(j, r), không vật cản GF(2), hạn chế support thừa. Score 24, N(U). | RQ-02, RQ-15 | **(chưa rõ)** — E047 dùng topology star với hyperedge oracle; không thấy ILP ball-cover riêng. |
| I-18 | Sửa topology theo audit (tránh zero GF(2)) | Target đặt trọng số vào term bị triệt tiêu (vd. ring-4 CZ L=2) vs topology sửa cùng ball; tiên đoán trần AUROC. Score 45, N. | RQ-19; H-P06 | **Chưa làm** (H-P06 chưa kiểm; đề xuất handoff §11.3). |
| I-19 | Phân rã thất bại all-to-all: phương sai vs tối ưu hoá vs vật cản | Twin all-pairs (phương sai), CPhase(γ) init từ nghiệm khớp + đo gradient (tối ưu hoá), audit B7 (vật cản). Score 64, PK(U). | RQ-18; H-P07, H-P08 | **Chưa làm** (X-5 không chạy; CD-4 chưa làm). E040 chỉ ghi all2all −0.08…−0.25 so với khớp. |
| I-20 | Twin low-rank (CP/TT) theo đồ thị | Twin = Σ_j w_j ∏ φ_jq(x_q), rank R / TT; so PQC cùng G cùng số tham số. Score 48, PK. | RQ-17; H-P16 | **Đã làm** E047: CP R ≤ 4 ≥ PQC (vd. product_k5 n=800 cp_r2 0.805 vs 0.768) — đóng Fourier wall (F-013). Insight thành AFLR (E050, không qua). Đo rank tensor PQC đã train: (chưa rõ). |
| I-21 | Bản đồ regime "Fourier wall" | Target tích trên hyperedge k ∈ {2..5}, d = 8–10, quét n; PQC vs twin đầy đủ vs low-rank vs HGB/MLP. Score 75 (hạng 3), PK. | RQ-15, RQ-04; H-P15 | **Đã làm** E047 (X-7): wall chỉ ở product_k5 n=800 (PQC > twin đầy đủ) nhưng CP ≥ PQC; 0 ô PQC > mọi cổ điển (F-013). H-P15 hỗ trợ một phần (sai ở highrank). |
| I-22 | n-sweep, ngân sách tuning bằng nhau (test chính H-S05) | n ∈ {50..1600}, seed 0–9, PQC {learned, oracle, mismatched, all2all} vs twin/EBM/HGB. Score 75 (hạng 3), K. | RQ-03, RQ-14; H-P13 | **Đã làm nửa đầu** E045 (n ∈ {100, 400, 1600}, 7 family, 10 seed): PQC < bar cổ điển 21/21 (F-012). Nửa còn lại (n 50/200/800): không chạy (quy tắc cắt). |
| I-23 | Entanglement mạch đã train sau kiểm soát support (B12) | Đo OSEE/entropy bipartition; hồi quy Δ(PQC − twin) theo entanglement; can thiệp CPhase. Score 20, PK. | RQ-17; H-P17 | **Chưa làm** (H-P17 chưa kiểm). |
| I-24 | Entangler ở encoding vs variational | Ablation vị trí CZ; CZ trước readout giao hoán với Z ⇒ vô dụng (L-037 Lemma 2). | RQ-02 | **Gộp** vào I-33 (unit test audit); known (L-037, L-038). |
| I-25 | fANOVA của PQC all2all làm detector tương tác | Fit PQC all2all, xếp hạng cặp theo TII. | RQ-03 | **Loại** — âm ở E040 (AP 0.10–0.73 vs ebm_auto 1.0 ở n=1000). |
| I-26 | Đồ thị interventional vs conditional khi feature tương quan | So topology từ đồ thị interventional (ground truth) vs conditional ước lượng vs theo tương quan input; quét ρ. Score 16, PK. | RQ-14 | **Chưa làm**. |
| I-27 | Ngân sách qubit < số feature | KAN nén d → m vs chọn theo main effect vs chọn theo đồ thị, trên `irrelevant_heavy`. Score 36, PK(U). | RQ\*-mq | **Chưa làm** (mất động cơ sau G2 = β). |
| I-28 | Separable KAN–PQC (KAN 1 biến → qubit) | ψ_i(x_i) làm góc encoding qubit i, entangler theo G; giữ support theo feature. Score 27, N(U). | RQ\*-mq; H-P18 | **Không đưa vào P8 vòng 1**: "không còn cơ sở α (G2)" (P8_METHOD_PORTFOLIO §2). |
| I-29 | Light-cone additive model (LCAM) | f = Σ_j h_j(x_{B(j)}); hiện thực E050: logistic trên main Fourier + cặp FAST (train-only) + tam giác của đồ thị (light cone r=1). Score 36, PK(U). | RQ-21; H-P18 | **Đã làm** E050 (M-β1): **không qua** — non-inferior 3/4 (Δ −0.010…−0.000), không lợi thế Brier/ECE sau Holm; EBM hơn có ý nghĩa ở chain/star/xor n ≥ 400; parity3 n=1600 0.548 (HGB 0.939) (F-015, D-035). Vòng 2 khả dĩ: LCAM-bag, LCAM bậc 3, LCAM không class-balanced (chưa chạy). |
| I-30 | Heredity (strong hierarchy) cho tương tác | Chỉ cho cạnh (i, j) khi i, j có main effect; adversarial: xor/parity3 phải thất bại. Score 20, K. | RQ-14 | **Gộp** vào I-16; chưa làm riêng. |
| I-31 | Đối chứng cổ điển cùng bậc ≥ 3 | Bộ control: JOINT/HGB giới hạn feature hyperedge, KA-unit, KAN mult. node, Fourier twin. Score 30, K (công cụ). | RQ-13; H-P11 | **Gộp** vào I-15/I-37; đã dùng trong E041 (hgb_matched ≈ PQC parity3 n=1000) và E043. |
| I-32 | Structure first, circuit second | Topology học trước vs all2all vs pruning CPhase L1: epochs, số đánh giá mạch, ‖∇‖ init. Score 36, PK(U). | RQ-18; H-P08 | **Chưa làm** (phụ thuộc I-19/X-5, chưa chạy). |
| I-33 | Reachable-term audit thành công cụ + design rule (B7) | Input (G, L, readout, encoding) → reachable set, term bị cản, số đặc trưng twin; twin tự động. Score 48, PK. | RQ-02, RQ-12; H-P04 | **Một phần**: code trong `theory/scripts`, dùng để dựng twin trên light cone (E046) và LCAM; công cụ đóng gói: (chưa rõ). Ứng viên thành phần γ (handoff §11.2 e). |
| I-34 | Hạng Jacobian (θ → hệ số Fourier) vs chiều twin | Hạng generic của J(θ) cho mạch nhiều qubit so với số tần số khả đạt; tổng quát F-009. Score 64, PK(U). | RQ-04, RQ-15 | **Chưa làm** (CD-3 phần đếm bậc tự do còn mở; handoff §11.3). |
| I-35 | Tìm phản ví dụ có hướng cho Conj T\* | Tìm đối kháng (đối xứng frame, N(0) chẵn, CNOT) term khả đạt theo parity nhưng ≡ 0. Score 60. | RQ-02; H-P05 | **Đã làm** (X-2): 1073/1073 khớp; Conj T\* nay **proved dưới A1–A6** (Thm T\*). |
| I-36 | Cận generalization qua trần biên độ hệ số vs ridge twin | Cận Rademacher ℓ1 hệ số dưới ràng buộc biên độ PQC vs twin. Score 8, U. | RQ-13 | **Chưa làm** (hạ ưu tiên; handoff §11.3 vẫn liệt kê). |
| I-37 | Certify before claim (checklist + phần mềm) | Gói ladder + audit + twin tự động + đối chứng cùng bậc + thống kê + FP-rate. Score 60. | RQ-12 | **Chưa đóng gói**; là xương sống đề xuất paper γ (handoff §10.9, §11.2). |
| I-38 | Meta-audit literature Quantum-KAN lâm sàng | Bảng paper × {qubit thực thi, entanglement, surrogate, baseline tuned, nested CV, chọn trên test, loại dòng}; chỉ đọc. Score 30. | RQ-20 | **Chưa làm**. |
| I-39 | Bảng inflation ILPD literature | Tổng hợp AUROC báo cáo vs protocol. Novelty H. | RQ-06 | **Gộp** vào I-38 (L-086/L-087 đã làm phần lớn). |
| I-40 | Ổn định interaction recovery qua fold/seed | Jaccard top-k cặp giữa fold/seed cho PQC/EBM/twin. Score 20. | RQ-08 | **Chưa làm**; được đề xuất làm phần ablation P9 nếu có phương pháp qua sàng lọc (handoff §11.1). |
| I-41 | Calibration dưới class weighting 13:1 + focal | Reliability, ECE/Brier theo epoch C00 vs C03. Score 5. | RQ-09; H-S08 | **Hạ ưu tiên**, chưa đo riêng (H-S08 "một phần": weighting gần như không hoạt động F-006). |
| I-42 ⟂ | Mô phỏng tỉ lệ "advantage" dương tính giả | Cặp mô hình đã biết tương đương (C00 vs C01; PQC vs twin), mô phỏng protocol thông dụng (1 split, chọn trên test, k cấu hình); đếm FP. Score **100 (hạng 2)**, PK. | RQ-24; H-P22 | **Chưa làm** (X-6 không chạy); ứng viên mạnh cho γ (CD-7, handoff §11.2 f). |
| I-43 ⟂ | Inflation do loại "ca khó" theo test set | Mô phỏng loại k ca dễ sai trước split; ΔAUROC theo k, prevalence. Score 45. | RQ-25; H-P23 | **Mô tả trên ILPD có** (drop18: KQML +0.031/+0.041, LR +0.013; E011–E013); mô phỏng **chưa chạy** (D-030: ưu tiên thấp, chỉ synthetic). |
| I-44 ⟂ | Hồ sơ cấu trúc target lâm sàng | Tỉ phần phương sai logit theo bậc, đơn điệu, phổ shape function; đặt dataset thật lên bản đồ cấu trúc. Score 64. | RQ-22; H-P19 | **Chưa đo trực tiếp**; gián tiếp hỗ trợ mạnh hơn sau E050 (E020, E044 KAN-only, E050 LR mạnh nhất 3/4). |
| I-45 ⟂ | Trần nhãn ILPD | Đồng thuận đa mô hình, learning curve ngoại suy, mô hình label-noise. Score 45, U. | RQ-23; H-P20 | **Chưa làm**. |
| I-46 ⟂ | Ràng buộc đơn điệu lâm sàng cho KAN/additive | KAN additive với dấu đơn điệu khai báo trước; so EBM, LR. Score 8, K. | RQ-22 | **Chưa làm** (hạ ưu tiên; chỉ làm nếu I-44 mạnh). |
| I-47 ⟂ | Chuyển giao cấu trúc qua cohort | Synthetic shift có kiểm soát; thật chỉ khi có cohort chia sẻ biến. Score 9, U. | — | **Parked** (thiếu cặp cohort uy tín chia sẻ biến). |
| I-48 ⟂ | Decision curve / net benefit | DCA cho mô hình confirmatory (báo cáo phụ). Score 10, K. | RQ-10 | **Chuyển thành thành phần báo cáo P11**; chưa làm (P11 chưa tới). |
| I-49 ⟂ | Kế toán chi phí tính toán PQC vs twin | CPU-giờ, số đánh giá mạch, shots ước lượng. Score 10, K. | RQ-10 | **Thành phần báo cáo** (metric 7 PREREG); `fit_seconds` đã log; bảng tổng hợp: (chưa rõ). |
| I-50 ⟂ | Analog GNN của Thm C | Chứng minh message-passing cổ điển r vòng có ANOVA support = B_G(j, r) ⇒ Thm C không đặc thù lượng tử. Score 24, U (gần chắc folklore). | RQ-02 | **Giữ như remark** CD-6; chưa làm, cần tìm literature GNN `[UNVERIFIED]` (handoff §11.3). |
| I-51 ⟂ | TabPFN như prior small-n | Thêm TabPFN làm baseline B3 + fANOVA của nó. Score 12, K. | RQ-10 | **Chưa làm** (thành phần baseline nếu license/CPU cho phép; handoff §11.4: chỉ để định vị). |
| I-52 ⟂ | Phân rã phương sai kết quả theo nguồn | Random-effects decomposition seed/fold/split/siêu tham số. Score 5, K. | RQ-24; H-P22 | **Gộp** vào I-42; chưa làm. |
| I-53 ⟂ | Synthetic twin của dataset lâm sàng | Hiệu chỉnh generator theo hồ sơ cấu trúc (I-44) chỉ từ train/exploratory; kiểm xếp hạng mô hình synthetic ↔ thật. Score 48, PK(U). | RQ-22; H-P21 | **Chưa làm** (phụ thuộc I-44). |

### A.1 Ý tưởng/direction bị LOẠI, GỘP, HẠ ƯU TIÊN (NOVELTY_MATRIX §4)
| Idea | Quyết định | Lý do |
|---|---|---|
| I-04 | Loại | Known (L-053 DARUAN, L-054, L-058, L-059); Prop-1 ⇒ edge = trig poly 1 biến; phần prior gộp I-12. |
| I-25 | Loại | Âm ở E040 (AP 0.10–0.73 vs ebm_auto 1.0, n=1000); giữ làm dòng kết quả âm trong I-37. |
| I-24 | Gộp → I-33 | L-037 Lemma 2 + L-038 đã có; tiên đoán chính xác ⇒ unit test. |
| I-39 | Gộp → I-38 | L-086/L-087 đã làm phần lớn. |
| I-52 | Gộp → I-42 | Thành phần phân tích. |
| I-31 | Gộp → I-15/I-37 | Công cụ; yêu cầu PREREG §3.3. |
| I-30 | Gộp → I-16 | Kinh điển; chỉ là một estimator đồ thị. |
| I-02 | Gộp thành arm I-15/I-22 | Sau F-011 không còn là phương pháp α độc lập. |
| I-08 | Gộp → I-12 (CD-5) | Cùng thí nghiệm; novelty M–H. |
| I-41 | Hạ ưu tiên | Không liên quan G2; H-S08 exploratory. |
| I-07 | Hạ ưu tiên | ILPD là case study; PF-05 chưa có script gốc. |
| I-36 | Hạ ưu tiên | Rủi ro cận lỏng vô nghĩa. |
| I-46 | Hạ ưu tiên | Monotone GAM kinh điển; chỉ làm nếu I-44 mạnh. |
| I-47 | Parked | Không có cặp cohort uy tín chia sẻ biến. |
| I-48, I-49, I-51 | Thành phần báo cáo/baseline P11 | Không phải câu hỏi nghiên cứu. |
| I-50 | Giữ như remark trong CD-6 | Gần chắc folklore GNN. |
| Không vào bank | Loại ngay | (a) tăng qubit/độ sâu để tăng AUROC (hypothesis nông); (b) quantum kernel trên ILPD (ngoài trục; L-074 đã âm); (c) phần cứng lượng tử (D-011); (d) dùng DS-15 làm ca có tương tác (dataset bị loại); (e) data augmentation/generative QML (ngoài phạm vi); (f) biến thể đổi tên của I-15 (twin RFF, spline) → arm I-15/I-20. |
| P8 vòng 1 (P8_METHOD_PORTFOLIO §2) | Không đưa vào | I-28 / M-α\* (không còn cơ sở α); KAN-only feature gốc (biến thể baseline); CP bậc ≥ 3 trong AFLR (dữ liệu thật thiếu tín hiệu cặp). |
| Sau E050 (handoff §11.5) | Không nên làm | Thêm keep18 (D-024); dataset không uy tín (D-028); PQC phần cứng (D-011); tìm α tiếp trên synthetic bậc 2–5 với surrogate đã có (F-011..F-013); arm H-P02. |

### A.2 Thứ tự ưu tiên, dependency, ước tính CPU-h (PRIORITY_AND_DEPENDENCIES)
Priority matrix (H → Tier, CPU-h, Risk) — kèm trạng thái hiện tại:

| H | Tier | CPU-h | Risk | Hiện tại |
|---|---|---|---|---|
| H-P09 twin bậc 2 | P1 | ~15 | L | hỗ trợ (E040/E043/E045) |
| H-P11 parity3 | P1 | ~1 | L | hỗ trợ (E041/E043) |
| H-P07 all2all = phương sai | P1 | ~3 | M | chưa kiểm trực tiếp |
| H-P04 Thm C ngoài lưới | P1 | ~3 | L | xác nhận 600/600 |
| H-P05 Conj T\* | P1 | ~5 | L | proved dưới A1–A6 |
| H-P01 link 1q mọi n | P1 | ~30 | M | không kết luận hình thức (E044) |
| H-P03 prior khớp phổ | P1 | ~10 | M | chưa xác nhận |
| H-P13 n-sweep không oracle | P2 | ~66–76 | M | hỗ trợ (0/21, E045) |
| H-P12 giá oracle | P2 | trong H-P13 | M | không hỗ trợ |
| H-P14 học hyperedge | P2 | ~3 | L | hỗ trợ với FAST |
| H-P08 all2all = tối ưu hoá | P2 | ~6 | M | chưa kiểm |
| H-P22 FP-rate ⟂ | P2 | ~5–15 | L | chưa kiểm |
| H-P23 inflation ⟂ | P2 | ~4 | L | hỗ trợ mô tả ILPD; mô phỏng chưa chạy |
| H-P15 Fourier wall | P3 | ~17 | M–H | hỗ trợ một phần (E047) |
| H-P16 low-rank twin | P3 | ~6 | M | hỗ trợ (CP ≥ PQC) |
| H-P17 entanglement | P3 | ~3 | M | chưa kiểm |
| H-P24 ngân sách tần số | P3 | ~10 | M | chưa kiểm |
| H-P19 cấu trúc target ⟂ | P3 | ~3 | M | hỗ trợ gián tiếp (mạnh hơn sau E050) |
| H-P20 trần nhãn ILPD ⟂ | P3 | ~4 | L | chưa kiểm |
| H-P06 zero khi học | P3 | ~2 | M | chưa kiểm |
| H-P02 số bậc tự do | P4 (có điều kiện) | ~20 | M | không kích hoạt |
| H-P21 synthetic twin dataset | P4 | ~8 | M–H | chưa kiểm |
| H-P10 α tồn tại | tại G2 | 0 | — | không hỗ trợ (0 ô) |
| H-P18 kiến trúc hybrid | P4 (P8) | ~10 | M | không hỗ trợ dạng "có lợi ích" (E050) |

Dependency (rút gọn mermaid): H-P04 → H-P05 → H-P06; H-P04 (audit B7) → H-P09, H-P13, H-P15; E041 → H-P11; H-P09 → H-P13 → H-P12; H-P11 → H-P14 → H-P13; H-P09 → H-P07 ⟷ H-P08 (cạnh tranh); H-P15 ⟷ H-P16 (cạnh tranh); H-P15 → H-P17; H-P09 → H-P24; H-P09, H-P11 → H-P15; H-P01 → H-P02 (nếu bác bỏ ở n nhỏ), H-P01 → H-P03, H-P02 ⟷ H-P03; H-P19 → H-P21; H-P01, H-P09 → H-P22 (cặp mô hình tương đương); {H-P09, H-P11, H-P13, H-P15, H-P16, H-P17} → H-P10 → G2 → H-P18 (α/β) hoặc báo cáo γ (CD-1 + CD-7 + CD-8). Đường găng tới G2: E041 → H-P04 → H-P09/H-P11 → H-P13 → H-P15/H-P16 → H-P10 → G2 (đã đi hết: G2 = β).

Kế hoạch iteration (CPU-h ước): P7.1 X-1, X-2, X-3 ~60–70 · P7.2 X-4 (~66–76), X-5 (~6), X-6 (~10–20) ~85–100 · P7.3 X-7 (~23), X-8 (~7), X-9 (~10) ~40–45 · tổng tới G2 ~185–215 CPU-h (~35% của ~600 CPU-h Stage II). Quy tắc cắt: nếu X-1 xác nhận H-P09 và H-P11 mạnh, X-4 chạy nửa đầu trước (đã áp dụng: E045 chỉ n ∈ {100, 400, 1600}); X-7 vẫn chạy (5 seed trước) dù X-1/X-4 âm.

Ước tính CPU-h theo ý tưởng (IDEA_BANK): I-01 ~20–30; I-08 < 2; I-11 ~25–35; I-12 < 10; I-13 < 3; I-14 < 3; I-15 ~3–6 (+~5 PQC seed 5–9); I-18 < 3; I-19 ~8–12; I-20 ~5–10; I-21 ~40–80; I-22 ~70–200; I-23 < 2; I-26 ~5; I-27 ~5–10; I-03 ~10–20; I-28 ~10–20; I-29 ~5–10; I-30 < 3; I-32 ~8; I-35 < 5; I-07 ~3; I-42 ~5–10; I-43 < 3; I-44 ~3–5; I-45 < 3; I-53 ~10. Tham chiếu: PQC 8–10 qubit L=2 ≈ 20 s/fit (n=200), ≈ 90 s (n=1000); EBM 5–60 s; tuyến tính < 1 s.

### A.3 Ghi chú [Scratch] có số liệu (ideas/scratch/, không phải experiment đăng ký)
- `parity3_fourier_twin.py` (+ `_output.txt`): twin Fourier tensor **chỉ trên 3 feature của hyperedge thật**, K ∈ {1, 2}, C chọn trên val split E040, seed 0–4. AUROC test: n=200 K=1 0.914 (0.890–0.931), K=2 0.914 (0.898–0.924); n=1000 K=1 0.945 (0.942–0.948), K=2 0.946 (0.944–0.948). Số đặc trưng 26 (K=1) / 124 (K=2). So pqc_matched E040: 0.887 / 0.941.
- `parity3_fourier_twin_full.py` (+ `_full_output.txt`): twin công bằng hơn (main Fourier trên mọi feature + tensor hyperedge), K=1: n=200 per-seed [0.9041, 0.9113, 0.8862, 0.8876, 0.8629] TB 0.890; n=1000 [0.9398, 0.9437, 0.9385, 0.9367, 0.9355] TB 0.939. Δ so với pqc_matched: n=200 [+0.004, +0.025, +0.025, +0.016, −0.051] (TB +0.004, 4/5 dương); n=1000 [−0.005, +0.004, −0.002, −0.005, −0.004] (TB −0.002).
- Diễn giải: 5 seed exploratory, oracle support, không kiểm định; về sau được thay bằng E043 (seed 0–9: twin 0.914 vs PQC 0.887 ở n=200) — nhất quán.

---

## B. Toàn bộ Research Questions

Nguồn trạng thái registry: `ideas/RQ_REGISTRY.md` (2026-12-09); seed: `research_questions/RESEARCH_QUESTIONS.md` (RQ\*, RQ-01..RQ-12 đều `seed`).

| ID | Câu hỏi (rút gọn) | Trạng thái trong registry | Trạng thái cập nhật (F-014/F-015, E041–E050) |
|---|---|---|---|
| RQ\* | Module lượng tử có đóng góp inductive bias (nhất là tương tác) mà thành phần cổ điển cùng ngân sách không tái tạo được? | seed → tách (D-020) | **Trả lời âm ở mọi nấc kiểm soát** (F-010..F-014); G2 = β (D-034); P8 vòng 1 không ứng viên qua (D-035) ⇒ γ đang được khuyến nghị. |
| RQ\*-1q | Link 1 qubit của KQML đóng góp gì ngoài trig-poly bậc 14 ràng buộc parity? | nearly closed | **Đóng về thực chất, chưa đóng hình thức** (E044: 0/60 khác biệt, KAN-only tốt nhất 20/20; TOST ±0.02 không đạt do NB bảo thủ — cần ≥ 50 outer fold hoặc margin rộng hơn). |
| RQ\*-mq | (i) Tập ANOVA term khả đạt của PQC nhiều qubit theo G; (ii) G theo đồ thị target có lợi gì so với twin cùng support/bậc? | partially answered, prior âm (parity3 chờ E041) | (i) **proved** Thm N/C/T/T\* (reviewed); (ii) **âm**: F-011 (oracle, bậc 2–3), F-012 (không oracle, 0/21), F-013 (Fourier wall đóng bởi CP). |
| RQ-01 | Link PQC sau KAN khác gì KAN + FourierLink cùng bậc ngoài tham số hoá? | nearly closed | **Đóng thực chất** (E044, F-014); prior/spectral bias không có tác dụng đo được. |
| RQ-02 | m qubit + encoding + đồ thị + độ sâu quyết định tập ANOVA term khả đạt thế nào? | partially answered (proof viết, chưa review) | **Answered (proved, reviewed + người đọc thứ hai)**; H-P04 600/600, T\* dưới A1–A6; còn kiểm novelty Pauli-path. |
| RQ-03 | Topology khớp có cải thiện sample efficiency/recovery so với tuỳ ý **và** so với surrogate cùng cấu trúc? | partially answered (âm bậc 2) | **Answered âm** ở bậc 2, 3, k ≤ 5, oracle và không oracle (E040–E047); dạng yếu (trong họ PQC) đúng. |
| RQ-04 | Chi phí dequantize tăng theo m, re-upload, support; có regime surrogate kém hiệu quả mẫu? | open → tách RQ-15 | Phần thực nghiệm trả lời qua E047 (wall có ở product_k5 n=800 nhưng CP đóng); phần đếm bậc tự do (I-34) **chưa làm**. |
| RQ-05 | Diễn giải trên feature gốc khi input PCA/FA/LDA + x·cos x có trung thực? | open (ưu tiên thấp) | Không đổi — chưa làm (H-S07 chưa kiểm). |
| RQ-06 | Bao nhiêu hiệu năng báo cáo ILPD/QML-liver đến từ protocol? | closed cho KQML; literature partially | Không đổi (F-002, F-003, F-007, F-010). Meta-audit literature (I-38) chưa làm. |
| RQ-07 | Tín hiệu tương tác thật trong dữ liệu gan có tồn tại/ổn định? | partially answered (âm) → reframed RQ-22 | Củng cố âm: E044 (KAN-only/additive mạnh), E050 (LR mạnh nhất 3/4 development; mô hình tương tác không hơn) (F-015). |
| RQ-08 | Tách KAN main + residual interaction có cải thiện identifiability? | open | Một phần: AFLR (phân rã ANOVA cổ điển) không hơn LR/EBM ở E050; H-P18 "không hỗ trợ dạng có lợi ích". Identifiability/recovery so với KAN 2 tầng tự do: (chưa rõ)/chưa làm. |
| RQ-09 | Class weighting + focal ở n nhỏ ảnh hưởng calibration/ngưỡng? | open (exploratory, thấp) | Không đổi cho KQML (F-006 weighting gần như không hoạt động). Bài học E050: LR class-balanced hiệu chuẩn kém (ECE DS-17 0.143, DS-08 0.215). |
| RQ-10 | Kiến trúc nào trên Pareto (AUROC, interpretability, params/qubits)? | parked đến P11 | Không đổi (P11 chưa tới; confirmatory khoá). |
| RQ-11 | PQC làm edge KAN có inductive bias khác Fourier-KAN? | reframed → gộp RQ-16 | Không đổi (I-04 bị loại). |
| RQ-12 | Biến khung (ladder + twin + audit + thống kê) thành giao thức chuẩn? | partially answered (protocol đóng băng) | Nền cho paper γ ("certify before claim", I-37); chưa đóng gói phần mềm/checklist. |
| RQ-13 | Twin cổ điển trên support khả đạt có tái tạo toàn bộ lợi ích PQC khớp ở mọi bậc? | open (+ scratch parity3) | **Answered "có" ở mức thăm dò**: E043 twin ≥ PQC 13/14; E046 twin trên light cone; E047 CP ≥ PQC (F-011..F-013). Còn TOST δ_S hình thức, seed 10–19. |
| RQ-14 | Đồ thị (cặp, hyperedge) học được trong inner CV ở n nhỏ? Sai số lan truyền thế nào? | open | E045: FAST, hyperedge recall 0.07–0.13 (n ≤ 400); lỗi đồ thị hại mọi mô hình như nhau; "giá oracle" của twin ≥ PQC ở phần lớn ô (H-P12 không hỗ trợ). Estimator khác: chưa. |
| RQ-15 | Có regime Fourier wall mà PQC hiệu quả mẫu hơn twin? | open | **Answered**: wall thật (product_k5 n=800) nhưng CP low-rank đóng; 0 ô PQC > mọi cổ điển (F-013). |
| RQ-16 | Tham số hoá PQC có tạo prior khác Fourier cùng support, tái tạo được bằng regularization cổ điển? | open | E044: MAP prior khớp phổ ≈ MAP-Σ xáo trộn ⇒ prior không có tác dụng đo được; H-P03 chưa xác nhận; H-P02 không kích hoạt; động lực/init (I-13) chưa làm. |
| RQ-17 | PQC đã train có tensor hệ số hạng thấp; twin CP/TT có khép mọi khoảng cách? | open | E047: CP R ≤ 4 ≥ PQC (H-P16 hỗ trợ mạnh hơn dự kiến). Đo rank tensor PQC đã train/entanglement (H-P17): chưa. |
| RQ-18 | Vì sao all2all kém khớp: phương sai, tối ưu hoá hay vật cản? | open | **Chưa làm** (H-P07/H-P08; CD-4). |
| RQ-19 | Zero lý thuyết (Prop P2/Thm T) có quan trọng khi học? | open | **Chưa làm** (H-P06; đề xuất handoff §11.3). |
| RQ-20 | Bao nhiêu claim QK lâm sàng đủ control B1–B12? | open | Chưa làm (I-38). |
| RQ-21 | Light-cone additive model cổ điển có cạnh tranh GA2M/PQC? | open | **E050: LCAM không qua** — non-inferior 3/4 nhưng không hơn; EBM > LCAM trên synthetic n ≥ 400 ở chain/star/xor (F-015). Mở cho vòng 2 (LCAM-bag/bậc 3) nếu có lý do khoa học. |
| RQ-22 | Target lâm sàng có cấu trúc gì (additive, đơn điệu, tần số thấp)? | open | Bằng chứng gián tiếp mạnh hơn (E020, E044, E050: gần cộng tính); đo hồ sơ trực tiếp (I-44, X-8) chưa làm. |
| RQ-23 | Trần AUROC ILPD ~0.75–0.77 do nhãn hay mô hình? | open | Chưa làm (H-P20). E050: DS-01 LR 0.767, EBM 0.762 — vẫn trong trần. |
| RQ-24 | Tỉ lệ dương tính giả "advantage lượng tử" dưới protocol thông dụng? | open | Chưa làm (H-P22, X-6); ứng viên γ. |
| RQ-25 | Loại ca khó theo lỗi test thổi phồng metric bao nhiêu? | open | Hỗ trợ mô tả trên ILPD (E011–E013); mô phỏng chưa chạy (D-030: ưu tiên thấp, chỉ synthetic). |

Ưu tiên RQ gốc (RQ_REGISTRY §3): 1) RQ-13; 2) RQ-14 + RQ-03; 3) RQ-15 + RQ-17; 4) RQ-01 + RQ-16; 5) RQ-02 + RQ-19; 6) RQ-24, RQ-22; 7) RQ-18, RQ-21, RQ-12/RQ-20, RQ-08, RQ-23, RQ-25; thấp RQ-05, RQ-09, RQ-10, RQ-11. Mục 1–4 đã được trả lời (âm cho PQC); mục còn mở có giá trị nhất cho γ: RQ-24, RQ-22, RQ-19, RQ-18.

### B.1 Research gaps GAP-01..GAP-08 (`research_gaps/RESEARCH_GAPS.md` sơ bộ → `RESEARCH_GAP_MAP.md` sau P3)
| ID | Gap | Trạng thái sau P3 (gap map) | Cập nhật theo kết quả dự án |
|---|---|---|---|
| GAP-01 | Hybrid KAN–PQC không phân tích PQC đóng góp lớp hàm gì so với surrogate | Thu hẹp (L-053, L-058, L-059, L-039); còn: đóng góp cấu trúc tương tác trong hybrid, small-n | Được dự án lấp: F-009/F-010/F-014 (1 qubit), F-011..F-013 (nhiều qubit). |
| GAP-02 | Thiếu nguyên lý chọn topology theo cấu trúc tương tác | Còn mở dạng target-interaction (L-050/L-051 dùng tương quan input) | Đã kiểm: khớp ≫ không khớp trong họ PQC, nhưng twin cùng support ≥ PQC ⇒ nguyên lý là cấu trúc, không lượng tử. |
| GAP-03 | Claim "quantum captures higher-order interactions" ít kiểm bằng ground truth | Một phần đã có (L-038) | Synthetic suite E021 + E040–E047 với ground truth ANOVA cho hybrid. |
| GAP-04 | Đánh giá QML trên ILPD thiếu protocol thống nhất | Xác nhận (L-086, L-087, L-028f) | PREREG v1.0 + A1–A4; audit KQML (F-003, F-010). |
| GAP-05 | Diễn giải KAN trên input biến đổi thiếu faithfulness | Chưa tìm kiếm có hệ thống | Chưa làm (RQ-05, I-07). |
| GAP-06 | Identifiability interaction trong KAN nhiều tầng | Chưa tìm kiếm có hệ thống (L-084, L-083) | Chưa trả lời (RQ-08); AFLR không lợi ích (E050). |
| GAP-07 (mới) | Light-cone/support bound cho ANOVA term PQC nhiều lớp + chiều đủ | Partially known (L-037, L-004/L-031, L-046..L-048) | Lấp bằng Thm C/T/T\* (proved, reviewed); novelty Thm C "novel-as-far-as-searched" (D-025). |
| GAP-08 (mới) | Loại dòng theo lỗi test lan truyền giữa paper ILPD | Quan sát (L-028f, L-073) | F-007 (cao); gap map đề xuất keep-all là chính nhưng người dùng quyết drop18 là chính (D-010 → D-024), keep-all chỉ sensitivity. |

Đề xuất thay đổi trong gap map (đã xử lý): (1) thu hẹp RQ\* so với L-038, L-058/L-059 → D-020; (2) Conj-2 chuyển trọng tâm sang chiều "đủ" → Thm C; (3) xem lại D-010 → D-019/D-024.

---

## C. Thông tin hữu ích khác

### C.1 Tiêu chí và phạm vi novelty
- Novelty là **novel-as-far-as-searched** theo registry 99 mục (12 đọc toàn văn P3.3 + L-035/L-036/L-097); không có tìm kiếm mới ở P5; chưa đối chiếu ⇒ `[UNVERIFIED]`.
- Cụm literature dùng làm cột ma trận: QF1 (L-004, L-029, L-030, L-053) · DQ (L-006, L-007, L-039, L-040, L-041) · TN (L-043, L-059) · LC (L-033, L-035, L-036, L-037, L-098) · FW (L-038) · TOP (L-050, L-051, L-099) · CB (L-008, L-058, L-074, L-075, L-077) · SB (L-032, L-034, L-095) · IA (L-002, L-012, L-083, L-084) · INT (L-020, L-021, L-023, L-086, L-087).
- Ký hiệu: ● đã có · ◐ một phần · ○ không thấy · — không liên quan. Verdict K/PK/N/U.
- Verdict N chỉ có ở: I-05 (Thm C, P2), I-11 (control), I-17 (U), I-18, I-28 (U). Verdict K: I-04, I-14, I-22, I-24, I-25, I-30, I-31, I-39, I-41, I-46, I-48, I-49, I-51, I-52 (I-10 K/PK). U: I-36, I-07, I-45, I-47, I-50.
- Nhận xét đối kháng: **không ý tưởng nào N ở mức đóng góp chính một mình**; giá trị công bố nằm ở tổ hợp I-15 + I-21 + I-05/I-33 + I-42 (nhất quán F-008).
- Thang ranking: V (giá trị kể cả khi âm), F (khả thi), G (information gain cho G2), mỗi 1–5; Score = V·F·G (tối đa 125). Top: I-15 125, I-42 100, I-21/I-22 75, I-11/I-16/I-19/I-34/I-44 64, I-35/I-37 60.

### C.2 Candidate directions CD-1..CD-9 (NOVELTY_MATRIX §3 + handoff §14)
| CD | Hướng | Ý tưởng | RQ / H | Trạng thái (handoff §14) |
|---|---|---|---|---|
| CD-1 | Reachable-support twin certification | I-15, I-31, I-33, (I-20) | RQ-13, RQ-03; H-P09..H-P11 | Xong mức thăm dò (E043, E046, E047); kết quả trung tâm β/γ; còn TOST δ_S, seed 10–19 |
| CD-2 | Topology không oracle + n-sweep | I-16, I-22, I-30, I-02 | RQ-14, RQ-03; H-P12..H-P14 | Xong (E045): âm |
| CD-3 | Fourier wall + low-rank twin + đếm dof | I-21, I-20, I-34 | RQ-15, RQ-17, RQ-04; H-P15..H-P17 | Xong phần thực nghiệm (E047); I-34 chưa |
| CD-4 | Cơ chế "topology matters" | I-19, I-32, I-23, I-24 | RQ-18; H-P07, H-P08 | Chưa làm |
| CD-5 | Đóng RQ\*-1q có kiểm soát | I-11, I-12, I-13, I-14, I-01, I-08 | RQ-01, RQ-16; H-P01..H-P03 | Xong (E044): đóng thực chất, chưa hình thức |
| CD-6 | Lý thuyết support + vật cản | I-05, I-35, I-18, I-33, (I-50) | RQ-02, RQ-19; H-P04..H-P06 | Xong phần chính; còn novelty Pauli-path, I-36 (H-P06/I-18 chưa) |
| CD-7 ⟂ | Meta-science claim QML tabular | I-42, I-43, I-37, I-38, I-10, I-52 | RQ-24, RQ-25, RQ-20, RQ-12; H-P22, H-P23 | Chưa làm — ứng viên mạnh cho γ |
| CD-8 ⟂ | Cấu trúc target lâm sàng + trần nhãn + synthetic twin | I-44, I-45, I-53 | RQ-22, RQ-23; H-P19..H-P21 | Chưa làm (gián tiếp: E020, E044, E050) |
| CD-9 | Phương pháp có điều kiện sau G2 | I-29, I-28, I-03, I-09, I-27 | RQ-21, RQ-08; H-P18 | P8 vòng 1 = E050 (LCAM, AFLR): không qua (D-035) |

Ghi chú phân bổ gốc: CD-1, CD-2, CD-7 là "bảo hiểm" (công bố được ở mọi kịch bản); CD-3 là nơi duy nhất α còn khả dĩ (nay đã đóng); CD-9 chỉ sau G2.

### C.3 Rủi ro từng direction / ý tưởng then chốt (failure conditions + reviewer objections, IDEA_BANK)
- CD-1/I-15: số đặc trưng twin bùng nổ khi support/L lớn → chuyển I-20/I-21 (đã làm: CP). Phản biện "twin dùng thông tin mạch" → twin là control cơ chế, luôn báo cáo kèm EBM/HGB không thông tin mạch.
- CD-2/I-16, I-22: không phát hiện hyperedge ở n nhỏ (xảy ra: recall 0.07–0.13 với FAST); "chọn đồ thị bằng EBM rồi so EBM là vòng tròn" → nhiều estimator, G cố định trước khi fit. PQC không hội tụ ở n=50 (val 10 mẫu) → early-stop cố định.
- CD-3/I-21, I-20: PQC khó train ở k ≥ 4 (F-013 ghi "PQC học ít tương tác ở k ≥ 4 — có thể là tối ưu hoá"); twin low-rank non-convex cần nhiều init; phản biện "family thiết kế cho PQC thắng" → có adversarial (additive_k, highrank).
- CD-4/I-19: không can thiệp nào giải thích phần lớn khoảng cách; CPhase(γ) đổi lớp mô hình → báo cáo cả CZ cố định. I-32: 8–10 qubit quá nhỏ để thấy barren plateau; simulator-only (D-011).
- CD-5/I-11: CI ở n=50 quá rộng (đã xảy ra: TOST ±0.02 không đạt). I-12: Σ_k suy biến/phụ thuộc init.
- CD-6/I-05, I-35: reviewer tìm lỗi hoặc đã có trong companion L-036 `[UNVERIFIED]`; tìm kiếm không đầy đủ. I-36: cận lỏng vô nghĩa. I-50: gần chắc folklore → chỉ remark.
- CD-7/I-42: tỉ lệ FP thấp (< 10%) vẫn là kết quả; phản biện "protocol bù nhìn" → lấy protocol từ chính paper trong I-38. I-43: inflation phụ thuộc mô hình; vướng D-024 nếu dùng ILPD keep-all (PRIORITY §4.5) → chỉ synthetic. I-38: quá ít paper đủ thông tin; cần quy trình tìm kiếm khai báo trước.
- CD-8/I-44: quá ít dataset uy tín (hiện 4 development); fANOVA trên mô hình ước lượng ≠ hàm thật. I-53: hiệu chỉnh trên dữ liệu thật rồi so trên chính nó là vòng tròn → chỉ dùng thống kê mô tả train/exploratory, không áp dụng confirmatory trước G3. I-45: không phân biệt được hai giải thích → chỉ claim "tương thích với".
- CD-9/I-29, I-03, I-09: đã xảy ra đúng failure dự kiến — FAST chọn sai cạnh ở n nhỏ, dữ liệu y sinh tương tác yếu ⇒ ≈ additive/EBM; AFLR: group lasso + Adam không cho số 0 chính xác, overfit khi d lớn. Phản biện "chỉ là GA2M/JOINT trên neighborhood" → đóng góp chỉ là quy tắc chọn neighborhood từ lý thuyết.

### C.4 Các điểm cần quyết định / mâu thuẫn đã ghi trong PRIORITY_AND_DEPENDENCIES §4 (trạng thái)
1. Seed cho G2: dùng exploratory 0–9, seed 1000–1019 chỉ ở P11 (đã theo: G2 quyết trên seed exploratory).
2. Phân vùng dữ liệu PREREG v1.0 §2 còn DS-03/09/12/13/15 → cần addendum; nay đã chốt D-028/D-029 (development DS-08/17/18/19; confirmatory DS-04/14/16 + synthetic 1000–1019; sanity DS-02/10; dự trữ DS-20).
3. H-S06/RQ-07: diễn đạt "chỉ DS-15 có tín hiệu" → "không dataset nào đã giữ có tín hiệu".
4. Ngân sách tuning: PREREG 20 cấu hình vs Stage II 3 cấu hình (E044 dùng K = 6/arm theo A4; E050 dùng 20 cấu hình/mô hình).
5. H-P23 vs D-024 (ILPD keep-all) → D-030: chỉ synthetic, ưu tiên thấp.
6. Margin trong `RESEARCH_DECISION_GATES.md` §G2 (0.01, F1) khác PREREG (δ_R 0.02, ΔAP) — file gates chưa cập nhật (theo tài liệu 2026-12-09; hiện trạng: chưa rõ).
7–9. IDEA_BANK seed thay bằng bản đầy đủ; scratch parity3 chưa phải finding; E042/E043 phủ phần oracle của X-1.

### C.5 Ứng viên vòng 2 P8 / hướng tiếp (handoff §8, §11) gắn với ý tưởng
- Vòng 2 (tối đa một lần, khai báo trước ở `methods/P8_METHOD_PORTFOLIO.md` §7): LCAM-bag (tách "Fourier vs bin" khỏi bagging/boosting), LCAM bậc 3 (triangle bắt buộc từ FAST/H-statistic; so HGB 0.939 parity3), LCAM không class-balanced (tách lợi thế Brier). Baseline phải gồm EBM **và** LR không cân bằng lớp.
- γ: (a) audit KQML; (b) ladder 1 qubit 5 dataset (I-01/I-11/I-12); (c) twin certification (I-15/I-20/I-21); (d) Thm C/T/T\* (I-05/I-35); (e) công cụ (I-33, I-37); (f) tuỳ chọn I-42/I-43; (g) benchmark E050.
- Lý thuyết rẻ: I-34, I-36, I-18/H-P06, I-50; thực nghiệm phụ: I-19/H-P07-08, I-23/H-P17, I-16/H-P14 (estimator hyperedge tốt hơn FAST), I-46, I-48, I-51, I-45, đóng hình thức RQ\*-1q (10×5 repeats, chỉ n = full).

---

Nguồn đã đọc:
- `handoff/README_CHUYEN_GIAO.md`
- `findings/FINDINGS_REGISTRY.md`
- `experiments/EXPERIMENT_REGISTRY.md`
- `ideas/IDEA_BANK.md`
- `ideas/NOVELTY_MATRIX_AND_RANKING.md`
- `ideas/PRIORITY_AND_DEPENDENCIES.md`
- `ideas/RQ_REGISTRY.md`
- `ideas/scratch/parity3_fourier_twin.py`, `parity3_fourier_twin_output.txt`, `parity3_fourier_twin_full_output.txt`
- `research_questions/RESEARCH_QUESTIONS.md`
- `research_gaps/RESEARCH_GAPS.md`, `research_gaps/RESEARCH_GAP_MAP.md`
- `methods/P8_METHOD_PORTFOLIO.md` (§2, đối chiếu ánh xạ LCAM/AFLR ↔ I-xx)
- `hypotheses/HYPOTHESES_P5_ROUND1.md` (grep ánh xạ H-P ↔ I-xx)
- `RESEARCH_STATE.md` (grep tham chiếu RQ/I)


Bổ sung cho `handoff/README_CHUYEN_GIAO.md` §1 (Thm N/C/T/T\*, F-009), §2, §11.3, §13. Chỉ ghi chi tiết **chưa có** trong handoff. Mọi nội dung lấy từ file trong repo; nhãn `[UNVERIFIED]` giữ như nguồn. Ký hiệu: SR = người đọc thứ hai (`theory/review/SECOND_READER_2026-12-09.md`), RV = review đối kháng (`theory/review/REVIEW_2026-12-09.md`), NCT = `literature/NOVELTY_CHECK_THEORY_2026-12-09.md`.

---

## D. Lý thuyết

### D.0 Thiết lập chung (dùng cho Thm N … Thm T\*)
m qubit, đồ thị G, quan sát Z₀ (SR/RV mở rộng: chuỗi Pauli bất kỳ). Thứ tự thời gian (E030): [W₀]; với l = 1..L: S_l(x) = ⊗_q RX(x_q) → W_l = ⊗_q Rot(θ_{l,q}) → E_l (CZ hoặc CNOT theo thứ tự cạnh; SR: Clifford 2-qubit bất kỳ); [readout R = ⊗Rot]. f_θ(x) = ⟨0|U†Z₀U|0⟩. ANOVA: f = Σ_S f_S, f_S = Σ_{T⊆S}(−1)^{|S∖T|}E[f|x_T]; với độ đo đều trên [0,2π)^m: f_S = Σ_{supp ω = S} c_ω e^{iω·x}, Var f_S = Σ|c_ω|². Mỗi feature đúng một qubit (pre-layer tách theo feature) — **không áp dụng cho KQML bản chạy** (KAN trộn feature; DEEP_READ_SYNTHESIS C4).

Giả định A1–A6 (SR §2.1), cần cho Thm T\*: **A1** W_l đầy đủ ngay sau *mỗi* lớp encoding, entangler là Clifford 2-qubit; **A2** mỗi slot Rot có tham số riêng, không chia sẻ, ảnh tham số hoá = SU(2) (RZ·RY·RZ); **A3** độ đo tham số tuyệt đối liên tục (không áp dụng cho khởi tạo nguyên tử θ = 0, góc Clifford, tham số buộc); **A4** ANOVA theo độ đo **đều** trên [0,2π)^m; **A5** có W₀, nếu không thì coarse path phải kèm điều kiện cuối b₁ ∈ {I,Z}^m; **A6** x_q vào đúng qua RX(x_q) trên qubit q, một lần mỗi lớp.

Bổ đề nền (CONJ2 §2, proved, reviewed): **L1** cổng 1-qubit giữ support; cổng 2-qubit trên {a,b} mở support tối đa thêm {a,b}, không đổi nếu không chạm. **L2** lớp CZ: E†OE = E_A†OE_A, supp ⊆ N[A], không phụ thuộc thứ tự; O chéo ⇒ E†OE = O. **L3** f không phụ thuộc x_j + độ đo tích ⇒ f_S = 0 ∀S ∋ j. **L4** c_ω(θ) giải tích thực (đa thức nửa góc) ⇒ một witness đủ cho "≠ 0 với hầu hết θ" (kỹ thuật L-037 Cor.1/App. D.6).

### D.1 Bảng mệnh đề

| ID | Phát biểu (ngắn) | Giả định | Trạng thái cuối | Bằng chứng (file, số mạch) | Điểm yếu reviewer nêu | Novelty (NCT) |
|---|---|---|---|---|---|---|
| **Prop-1** | Mạch 1 qubit, r cổng RX(z) xen unitary trainable, đo Z ⇒ g(z) = c₀ + Σ_{k≤r}(a_k cos kz + b_k sin kz); KQML (r = 14) = KAN + link lượng giác bậc ≤ 14; dequantize bằng ≤ 29 hệ số | 1 qubit, encoding Pauli | THEORY_NOTES ghi "numerically supported", nhưng là hệ quả trực tiếp L-004 (F-001 [kiểm chứng]) | E001: \|c_k\|, k > 14 ≤ 1.3e−16 (5 bộ θ) | — | **known** (L-004, L-030, L-053 Thm 2.2(a), L-029) |
| **F9.1** | g = cos φ·E(z) + sin φ·O(z), φ = φ₁+φ₂; E = ⟨V†ZV⟩, O = ⟨V†YV⟩ chỉ phụ thuộc 13 góc RY | thứ tự cổng PennyLane 0.42.3: 14×RX(z) xen 13×RY(w), rồi RX(φ₁)RX(φ₂) (`QAOAEmbedding(1 wire, 13 layers, local_field='Y')` + `BasicEntanglerLayers(2×1, RX)`) | **proved (reviewed)** | `theory/scripts/f009_parity_check.py` (1.1e−16); RV `r_f009.py` trên **QNode PennyLane thật** 4 bộ θ, N = 64 (7.5e−16) | — | known (L-035 Fig.2: hai RX cùng trục gộp) |
| **F9.2** | E chẵn, O lẻ (X̄ chẵn) | RY, X, Z thực; RX(t)* = RX(−t) | **proved (reviewed)** | check (3): 0 chính xác trên 20×16 điểm | — | known (L-030 Lemma 1/Prop 2, cơ chế khối thực; L-036 luật phản xạ) |
| **F9.3** | E = Σ_{k≤14} a_k cos kz, O = Σ b_k sin kz; X̄² + O² + E² ≡ 1 ⇒ \|g\| ≤ 1; (E,O)(w) = (E,O)(−w) | như trên | **proved (reviewed)** | checks (3′),(4),(5) ≤ 4.8e−15; RV Bloch 5.2e−15 | — | known |
| Hệ quả đếm | (w,φ) ∈ T¹³×T → ℝ²⁹: ảnh chiều ≤ 14 ⇒ **độ đo 0** trong 𝒯₁₄; (E,O) chiều ≤ 13; trả lời **phủ định** câu hỏi mở của Prop-1 | ánh xạ C¹ (Sard dạng dễ) | **proved (reviewed)**; RV: thêm affine readout vẫn ≤ 16 < 29 | — | Nhận xét "KAN dịch/giãn z ⇒ cận chiều +2" **chưa kiểm** | audit |
| **F9.4** | dim ảnh = 14 chính xác (13 cho (E,O)) | ánh xạ giải tích + định lý hạng | **proved, computer-assisted (số hữu tỉ chính xác)** | ban đầu mpmath 60 chữ số (`f009_rank_mp.py`, draw 2: σ_min 3e−13); RV `r_f009.py` (c): Jacobian chính xác trên ℚ tại điểm góc Pythagore, hạng 14/13 ở **6/6** điểm | Không nói "14 tham số học được": phổ kỳ dị giảm 1.5 → 1e−4…1e−13 (ill-conditioned) | audit (không claim) |
| Quan sát F9 | Nhiều hướng trong 14 chiều gần như không đổi hệ số ⇒ "số tham số hiệu dụng" < 14 | — | numerically supported, **chưa định lượng** | `f009_rank_mp.log` | — | khớp L-058 (implicit regularization) |
| **Conj-2** (gốc) | f_S ≠ 0 ⇒ S ⊆ backward light-cone(j; G, depth) | 1 feature/qubit | **thay thế** bởi Thm N/C/T/T\* | E030: 0/2280 vi phạm; algebraic cone giải thích đúng 2270/2280 (10 ngoại lệ ring-4) | Graph/order cone không đúng: 48/228 cấu hình có zero cấu trúc | chiều cần: known (F-008, L-037, L-031) |
| **Thm N** | (i) C_l ⊆ A′_l (algebraic cone, commutation-aware); (ii) f chỉ phụ thuộc x_F, F = ∪A′_l; (iii) f_S ≡ 0 khi S ⊄ F, **mọi θ, mọi độ đo tích**; (iv) deg_{x_q} f ≤ #{l : q ∈ A′_l} | thiết lập D.0 (CZ/CNOT) | **proved (reviewed)** | RV A+B: 500/500 mạch, 0 term ngoài cone | "support" hiểu là hợp theo x (chi tiết nhỏ) | **known** (folklore; L-037 Lemma 2 + App. E.5; L-035 Fig.2; L-098 p.9; L-033 p.10) |
| **Cor N1** | CZ: F = B_G(0,r), r = L (có readout) / L−1 (không); deg_{x_q} f ≤ r − d(0,q) + 1; thứ tự CZ vô nghĩa; lớp CZ ngay trước đo Z không readout lãng phí 1 bán kính | CZ | **proved (reviewed)** | RV 240/240 CZ; cận bậc per-layer CNOT 260/260 | Cận bậc **không chặt**: bằng ở 1016/1316 cặp (77%); cận chặt = max n_q của coarse path | known (L-037 1 vòng) |
| **Thm C** | CZ, mọi G, L ≥ 1, có/không readout, có/không W₀: với hầu hết θ, {q : f phụ thuộc x_q} = **đúng** B_G(0,r) (τ_q > 0 ⇔ q ∈ ball) | CZ; không cần độ đo đều; SR: đúng cả họ **RY-only** (witness chỉ dùng I và RY(π/2)) | **proved (reviewed + SR)** | witness Clifford transport dọc đường ngắn nhất cảm sinh; CONJ2 168 cặp (sai số 5.6e−16); RV 240/240; SR **600/600** (ER/cây/lưới/torus, m ≤ 10, L ≤ 4, 2672 cặp chứng nhận chính xác mod p), RY-only 100/100 | Thm C rộng hơn T\*; RX-only 40/40 và tied 40/40 không lệch — **chưa giải thích, không claim** | **novel-as-far-as-searched** (L-037 App. F tự nhận không làm L > 1) |
| **Prop S** | CNOT: cone tuần tự (order-aware, của E030) là cận trên hợp lệ nhưng **không chặt**; cone symplectic (theo bit x/z) chặt hơn | CNOT hướng hỗn hợp | **proved** (phản ví dụ m = 3, L = 1, CNOT(2,1) rồi CNOT(0,1): feature thật {0,1}, cone tuần tự {0,1,2}) | CONJ2: cone tuần tự sai 12/150; may-cone 188/200 vs tuần tự 171/200; RV: tuần tự đúng 215/260, symplectic **260/260**; SR CNOT: ball sai 23/60, tuần tự 46/60, symplectic 60/60 | Chỉ nên là remark | **partially known** (ngầm trong Pauli propagation: L-098, L-035 Alg.1, L-036) |
| **Tính chặt cone symplectic** | Cone symplectic = tập feature chính xác generic | T\* (A1–A6); SR: **không cần W₀** ở mức feature | **proved (SR)** (CONJ2 ghi conjecture — đã lỗi thời) | SR 1073/1073; không W₀ 451/451 | — | partially known |
| **Lem P** (path-parity) | Pauli path γ mang Y/Z trên q ở n_q lớp encoding ⇒ h_{γ,q} chỉ có tần số ≡ n_q (mod 2), \|ω_q\| ≤ n_q; ANOVA dạng tích ⇒ γ góp vào f_S chỉ khi n_q ≥ 1 ∀q∈S, n_q chẵn ∀q∉S | **độ đo đều [0,2π)** (bản chất, không phải quy ước) | **proved (reviewed) với giả định tường minh** | — | RV fix 1: phải đưa "độ đo đều" vào phát biểu; dưới U[0,π]/U[−1,1] các zero cấu trúc thành khác 0 (`r_measure.log`: ring-4 {2} 8.8e−33 → 5.1e−4 / 3.8e−3; K₂,₄ {1} 2.8e−7/7.9e−7; ladder 2×3 1e−8…4e−6) | **known** (L-035 Eq.(12) p.5; L-036 Methods p.7) — đổi tên "path-parity constraint (known)" |
| **Thm T** (chiều cần mức term) | Không có coarse path với a_q = 1 ∀q∈S và p_q = 0 ∀q∉S ⇒ f_S ≡ 0 ∀θ; cận bậc \|ω_q\| ≤ max_γ n_q(γ); BFS trên ≤ 4^m·4^m trạng thái | độ đo đều; SR: đúng với **mọi** cổng 1-qubit (tied, hạn chế, cố định, bỏ slot) | **proved (reviewed + SR)** | 0 vi phạm / 1470 cấu hình SR (chứng nhận mod p); RV A–E, X1, X2 mọi mạch | RV fix 2: câu "W₀ và ⟨0\|·\|0⟩ không ràng buộc thêm" **sai khi bỏ W₀** (phản ví dụ m = 2, L = 1, CZ, readout, không W₀: dự đoán {1} ≠ 0, thực tế ≡ 0) | **partially known** (hệ quả 1 dòng của bound per-variable L-036 p.7); chỉ trình bày như reformulation ANOVA |
| **Thm T\*** (Conj T\* cũ) | θ ngoài tập đóng độ đo 0, **mọi S (kể cả ∅)**: f_S ≢ 0 ⇔ ∃ coarse path n_q ≥ 1 ∀q∈S, n_q chẵn ∀q∉S; và max{\|ω_q\| : c_ω ≠ 0} = max n_q | **A1–A6** | **proved with stated assumptions (SR)**; chứng minh 6 bước (khai triển path, đơn ánh path ↦ nhãn slot, độc lập tuyến tính qua Schur/Peter–Weyl spin-1, witness "toàn cos" [cos^n]^∧(n) = 2^{−n}, analyticity) | CONJ2: 2280/2280 E030 + 150/150 ngoài lưới + 15 chọn tay + 6 đồ thị §7; RV 220/220 Clifford trộn; SR IN **1073/1073** (B1–B6: đồ thị kiểu P2, đối xứng, CNOT, Clifford trộn, quan sát X/Y, suy biến; m ≤ 8, L ≤ 4) | Ngoài giả định **sai thật**: OUT 276/397 (O2 buộc theo lớp 43/44, O3 Rot toàn cục 42/43, O4 RY-only 22/41, O5 RX-only 11/47, O6 RZ·RY 38/41, O7 bỏ 30% slot 24/46, O8 H cố định 15/45, **O9 kiểu KQML 40/49**); RV X2 RY-only 70/80. Không kiểm IsingZZ(w) có tham số (QAOAEmbedding thật) | **partially known (thực nghiệm)**: L-036 path bound "exact in 203/204" (1 biến); ngoại lệ reflection rule c₀ ≡ 0 của L-036 là rủi ro NCT nêu — SR chứng minh cả S = ∅ dưới A1–A6 (xem mâu thuẫn M6) |
| Hệ quả T\* (iii) | Cận bậc max n_q **đạt được** generic | A1–A6 | proved (SR 1073/1073) | | | |
| **Prop P2** | L = 2, CZ, readout, d(0,q) = 2, M = N(0)∩N(q): main {q} ≢ 0 chỉ khi ∃T ⊆ N[0]: (a) \|T∩M\| lẻ, (b) ∀v ∈ N[0]∖T: \|N(v)∩T\| chẵn; vô nghiệm ⇒ f_{q} ≡ 0 ∀θ | độ đo đều | chiều triệt tiêu **proved (reviewed)** (đúng cả không W₀); chiều "⇔" **proved khi có W₀** (SR 102/102), **refuted khi không W₀** (709/1378 cặp; phản ví dụ nhỏ nhất: sao 4 qubit tâm 3, cạnh 0–3,1–3,2–3, q = 1: có W₀ rel. var 2.3e−3, không W₀ 3.0e−33) | CONJ2 "401/401" và Cor "183/183" **chỉ là đối chiếu giữa hai tiêu chuẩn tổ hợp**, không phải mô phỏng (RV); mô phỏng thật: RV D vét cạn đồ thị ≤ 6 đỉnh: 1376/1378 (2 lệch = artefact ngưỡng 1e−22, term thật ~1e−15…1e−7); 130 main effect triệt tiêu cấu trúc | **novel-as-far-as-searched** (GF(2) của L-036 là đối xứng frame time-reversal/reflection — cơ chế khác; [Scratch] ring-4 không có đối xứng f(Dx+πv) = ±f(x)) |
| **Cor P2′** | N(0) độc lập ⇒ (vô nghiệm ⇔ N(0) ⊆ N(q) và \|N(0)\| chẵn) ⇒ main effect q ≡ 0; giải thích ngoại lệ ring-4 E030 (cơ chế chẵn lẻ tần số, không phải triệt tiêu biên độ hai đường) | như P2 | proved; "⇔" proved có W₀ (SR 72/72; RV 609/611 lệch do ngưỡng) | Dự đoán mới xác nhận bằng ANOVA chính xác: K₂,₄ {1} ≡ 0; K₃,₂ {1},{2},{1,2} ≡ 0; ring-4 + pendant {2} ≡ 0; ladder 2×3 {4},{2,4},{1,2,4} ≡ 0; phản dự đoán (≠ 0): K₂,₃, diamond, ring-5, ring-6 | như P2 | novel-as-far-as-searched |
| **§7.3** "vật cản chỉ ở biên cone" | Zero cấu trúc chỉ xuất hiện ở term chứa feature tại d = r; tăng L thêm 1 thì biến mất | — | **conjecture** (numerically supported) | RV E: 0 zero hoàn toàn trong cone (257/257/317 đồ thị); SR: 0/1190 zero trong ball (189 cấu hình CZ); ring-4 L=3, K₂,₃ L=3: 15/15, 31/31 term | Là mệnh đề tổ hợp thuần tuý về coarse path — chứng minh/bác bỏ được không cần mô phỏng | — |
| §7.4 (quan sát) | Term bị cấm không chỉ main effect; 16/150 mạch ngẫu nhiên có ≥ 1 term trong cone triệt tiêu cấu trúc | — | numerically supported | CONJ2 | — | — |
| **Th3** | So bậc tự do PQC (số tham số) với kích thước tập tần số → khi nào hệ số bị ràng buộc mạnh (regularization ngầm) | — | **kế hoạch** (chưa làm; liên quan I-34) | — | — | — |
| **Th4** | Tăng trưởng tập tần số theo m, số lần re-upload; hệ quả chi phí surrogate ở n nhỏ | — | **kế hoạch** | — | — | — |

Ghi chú bằng chứng số: RV dùng simulator viết lại từ đầu (`rlib.py`, sai số vs ma trận dense ≤ 6e−16), ~2640 mạch, ngưỡng "khác 0" rel. var > 1e−22; thời gian chạy r_conj2 ≈ 41 phút thực. SR dùng **số học chính xác mod p** (p ≡ 1 mod 1260, ≈ 2³⁰; Rot nguyên Gauss), ≈ 3 CPU-giờ; ngưỡng 1e−22 trùng quyết định chính xác ở 1470/1470 cấu hình (zero lớn nhất 2.5e−29, nonzero nhỏ nhất 3.0e−17 IN); RV cảnh báo ngưỡng mong manh ở m = 6–7 đồ thị dày (khoảng cách max-zero/min-nonzero chỉ 9.6e−23/1.2e−22). SR bỏ một nửa cấu hình nặng nhất (m = 7 L = 2, m = 6 L = 3) theo chẵn lẻ cid vì ngân sách (quyết định trước khi xem kết quả).

### D.2 Cách dùng trong paper (RV §4, SR §4, NCT wording)
- **F-009**: trình bày là *phép kiểm toán* trên cơ chế đã biết (L-030, L-004, L-035 Fig.2), trích `theory/review/r_f009.py` cho F9.4; tránh "we prove a new expressivity limitation". Hệ quả thực nghiệm: FourierLink bậc 14 (C01) **bao trùm chặt** link lượng tử — dequantization là bao hàm, không phải tương đương; baseline B1 nên có họ cha {cos φ·E + sin φ·O : E chẵn, O lẻ} (30 tham số).
- **Thm N + Cor N1**: nêu là light-cone chuẩn [L-037, L-098], chỉ thêm bán kính r = L / L−1 cho L lớp.
- **Thm C**: contribution chính — wording NCT: "we show that it is attained: for almost every parameter vector, the model depends on every feature in B_G(0,r), for any number of re-uploading layers… we are not aware of a multi-layer version". Tránh "first characterization of the Fourier support of re-uploading circuits" (L-035 đã có thuật toán phổ chính xác, chi phí mũ).
- **Thm T\***: SR §4 đã soạn Theorem (exact generic ANOVA support) + Remark (necessity of assumptions) + Corollary (GF(2) criterion, **có W₀**) + Corollary (feature level). Bắt buộc kèm "(độ đo đều)", "(có W₀)", "Rot SU(2) đầy đủ độc lập". Tránh "we introduce a Pauli-path parity lemma", "new selection rule" (L-036 dùng đúng thuật ngữ).
- **Prop P2/Cor P2′**: ví dụ minh hoạ/contribution thứ hai; trích L-035 p.8 ("missing frequencies cannot be explained by the heuristics") làm động cơ.
- **Không claim**: §7.3; mọi zero cấu trúc cho dữ liệu thật (ILPD) hay KQML như chạy (KAN trộn feature, RY-only, encoding không đều; O9 lệch 9/49); "khác 0" chỉ là đại số (term trong cone có thể ~1e−13…1e−22 — "generic ≠ học được", H-S03); thứ tự ưu tiên so với Pauli-propagation (Nemkov et al. — nay là L-098 verified; Angrisani, Rudolph et al. chưa đọc).
- Dùng thuật ngữ L-097 Cor. IV.1: "≢ 0 như hàm của θ" ≠ "biến thiên theo θ".
- Ứng dụng thiết kế đã dùng: reachable-term audit (B7) bắt buộc trước train trong PREREGISTRATION; twin trên light cone B_G(q,L) (E046).

### D.3 Câu hỏi lý thuyết mở (đầy đủ)
1. §7.3 vật cản chỉ ở biên cone — chứng minh tổ hợp trên coarse path.
2. Mở rộng T\* ra ngoài A1–A6: tham số buộc theo qubit (O1 41/41 không lệch — chưa giải thích); Thm C với RX-only và tied (không lệch — chưa giải thích); cổng 2-qubit có tham số (IsingZZ(w) của QAOAEmbedding); bố cục kiểu KQML.
3. Hòa giải T\* (gồm S = ∅) với ngoại lệ reflection rule c₀ ≡ 0 của L-036 (1/204): kiểm mạch đó có thoả A1–A6 không.
4. Chạy path bound per-variable của L-036 trên mạch E030 để xác nhận suy luận "zero của Thm T ⊆ zero của bound L-036" (NCT §5, chưa làm).
5. Mở rộng sang quan sát Σ_j Z_j, encoding lặp (cùng feature trên nhiều qubit), độ đo không đều (dạng phát biểu nào còn đúng dưới phân phối dữ liệu — r_measure cho thấy zero biến mất).
6. F-009: (a) cận chiều khi KAN dịch/giãn z (+2, chưa kiểm trên model đã train); (b) định lượng "số tham số hiệu dụng" từ phổ kỳ dị (có thể đo bằng two-copy/covariance của L-097).
7. I-34: hạng Jacobian θ → hệ số Fourier vs chiều twin cho PQC m qubit; tổng quát hoá "độ đo 0" của F-009 (≈ Th3).
8. I-36: cận generalization qua trần biên độ hệ số (L-036) vs ridge norm của twin (giải thích twin ≥ PQC).
9. H-P06/I-18: zero cấu trúc GF(2) có ảnh hưởng tới học không.
10. I-50: định lý support tương tự cho message-passing cổ điển trên đồ thị.
11. Th4: tăng trưởng tập tần số theo (m, re-upload) và chi phí surrogate.
12. Novelty còn mở: companion paper L-036 ("Quantum models pay for non-linearity in data encodings", Research Square 2026, `[UNVERIFIED]`), citing works của L-036/L-037/L-038, Strobl et al. (Fourier fingerprints), Angrisani/Rudolph (Pauli propagation) — chưa đọc; SR: "tôi không kiểm tài liệu nào cho mệnh đề T\* đã có sẵn `[UNVERIFIED]`".

### D.4 Mâu thuẫn / trạng thái lỗi thời giữa các file (ưu tiên trạng thái mới nhất: SR > RV > CONJ2)
- **M1** `CONJ2_MULTILAYER.md` §0 vẫn ghi Conj T\*, tính chặt cone symplectic, chiều ngược P2 là "conjecture"; đã được SR nâng thành proved (A1–A6), còn P2 "⇔" chỉ đúng khi có W₀. Bảng §0 cũng thiếu "(độ đo đều)", "(có W₀)" mà RV yêu cầu.
- **M2** `PROOF_F009_parity.md` ghi F9.4 "computer-assisted mpmath, chưa interval-verified" (3 draw); RV đã chứng nhận bằng số hữu tỉ chính xác ở 6/6 điểm (THEORY_NOTES đã cập nhật).
- **M3** RV §3 hệ quả (i) phát biểu P2 "⇔" trong thiết lập cho phép bỏ W₀ — SR bác bỏ (709/1378). Handoff §1 ghi đúng "P2/P2′ '⇔' khi có W₀".
- **M4** CONJ2 gọi "401/401", "183/183" là bằng chứng số — RV: chỉ là đối chiếu tổ hợp.
- **M5** NCT §3 ghi tính chặt cone symplectic "vẫn là conjecture" và Conj T\* "partially known" — viết trước SR; SR đã chứng minh.
- **M6** NCT khuyên phát biểu T\* cho S ≠ ∅ vì ngoại lệ reflection c₀ ≡ 0 của L-036; SR chứng minh T\* **kể cả S = ∅** dưới A1–A6. Không mâu thuẫn logic nếu mạch ngoại lệ của L-036 vi phạm A1–A6, nhưng chưa kiểm (D.3 mục 3).
- **M7** THEORY_NOTES đầu file gắn Prop-1 nhãn "numerically supported"; handoff F-001 và NOVELTY_CHECK coi là kiểm chứng/known.
- **M8** RV/SR gắn Nemkov et al. `[UNVERIFIED]`, trong khi registry đã có L-098 verified (nhãn trong RV/SR chỉ còn đúng cho câu hỏi ưu tiên).

---

## E. Literature

### E.1 Deep reads (file trong `literature/deep_reads/` + đọc toàn văn khác)

| ID | Tham chiếu | Mức đọc | Điều rút ra cho dự án |
|---|---|---|---|
| L-004 | Schuld, Sweke, Meyer, PRA 103, 032430 (2021) | full | f = Σ c_ω e^{iωx}, Ω = hiệu trị riêng; cần ≥ 2K+1 bậc tự do; đa biến: Ω là tích Descartes. ⇒ Prop-1 known; §IV.A: so sánh hybrid phải cho head cổ điển **cùng latent** (B2); phổ tần số ≠ support ANOVA (L-004 không xử lý tính reachable) |
| L-008 | Bowles, Ahmed, Schuld, arXiv:2403.07059 (2024) | full (thân bài) | Classical out-of-the-box thắng có hệ thống; bỏ entanglement **giảm** DataReuploading và QBM nhưng **không** ảnh hưởng DressedQuantumCircuit (≈ MLP, gần KQML nhất); trainable rescaling/embedding thiết yếu. ⇒ đo đóng góp bằng thay thế không xâm lấn (B2, B6) |
| L-030 | Yu, Yao, Li, Wang, NeurIPS 2022 | full | Lemma 1/Prop 2: chỉ RY trainable ⇒ hệ số thực ⇒ hàm chẵn (encoding RZ); §4: "QNN serves as an activation function"; 1 qubit 40 lớp fit hàm 2 biến thất bại. ⇒ cơ chế F9.2; nhưng đổi cơ sở X↔Z biến \|0⟩→\|+⟩, Z→X nên **không chuyển thẳng** (đính chính C1) |
| L-031 | Casas & Cervera-Lierta, PRA 107, 062612 (2023) | full | Không entangling ⇒ tích chuỗi Fourier 1 chiều (chiều cần); Line 38.53% vs Parallel 95.63% fit 2D. ⇒ chiều cần Conj-2 known; separable ansatz làm control (B6) |
| L-035 | Wiedmann, Periyasamy, Scherer, arXiv:2411.03450 / IEEE QCE 2025 | full | Eq.(12) p.5 = **Lem P** (mức nút); Algorithm 1 phổ chính xác (Clifford+Pauli, chi phí mũ); light cone chỉ là heuristic; p.8 tần số mất "cannot be explained by the heuristics". ⇒ Lem P known; không chồng Thm C; động cơ P2 |
| L-036 | Sulimov & Lehmann, arXiv:2611.01314 (2026) | full (thân bài + Methods p.1–9; phần cứng lướt) — không có file deep read riêng, tóm tắt trong NCT | Pauli-path support bound per-variable có parity (p.7) ⇒ bao Lem P/Thm T; path bound "exact in 203/204"; GF(2) frame checker cho đối xứng time-reversal/reflection (6,120 cấu hình; 50 ca CZ/Hadamard không giải thích); trần biên độ hệ số (I-36) |
| L-037 | Oh, Im, Kim, Park et al., arXiv:2609.35489 (2026) | full | Lemma 2 (entangler giao hoán trước readout vô tác dụng), Cor.1/App. D.6 genericity 1 vòng, App. E.5 support ⊆ {n}∪N(n), iSWAP-star c ≡ 0 vs √iSWAP; App. F không làm L > 1; placement ablation đếm hệ số bằng DFT không cần train (App. B.3, "No Align" mất 103/225 cặp); 6/8 template không thắng constant (PDEBench). ⇒ Thm N known, Thm C là mở rộng L > 1; B7 audit; placement quan trọng ngang topology |
| L-038 | Mancilla & Tagliani, "The Fourier Wall", arXiv:2607.15815 (2026) | full | ANOVA + interaction order ≥ 3 + twin GAM/GA2M/JOINT; sparse pocket JOINT 0.968 vs QNN 0.758 (bar thiếu JOINT dừng 0.721); dense Heisenberg substrate DMQ 0.994 vs bar 0.699 (Δ +0.295) nhưng DMC cổ điển 0.993; entangler encoding +0.136 vs variational −0.004; PCA phá cả QNN lẫn HGB. Claim (a) "per-qubit encoding ⇒ additive" **sai** tổng quát (C5). ⇒ B4, B5, B10, B11; F-013 Fourier wall |
| L-039 | Knitter et al. (IonQ), arXiv:2610.00841 (2026) | full | NFS học tần số trong [−L,L]^d ≈ QNN ≈ RFF (15 dataset); không kiểm định, không khớp tham số; bottleneck = giảm chiều. ⇒ B5 (surrogate giới hạn support) |
| L-050 | Kurt, arXiv:2606.21570 (2026) | full | CAQFM: controlled gate theo tương quan/MI input, Breast Cancer ≈ 0.93–0.95 vs ZZ 0.85; **không** baseline cổ điển, τ không nêu thủ tục. ⇒ arm "đồ thị tương quan input" (B6); chọn ngưỡng trong inner CV |
| L-051 | Kurt, Front. Quantum Sci. Technol. 5:1991584 (2026) | full (HTML) | Không map nào thắng nhất quán; heart AUC SVM-RBF 0.903 ≥ CRY-P 0.900; EEG khác biệt không qua Holm. ⇒ prior âm cho topology theo dữ liệu trên tabular y sinh |
| L-053 | Jiang, Huang, Chen, Goan (DARUAN/QKAN), arXiv:2509.14026 | full (thân bài + App. C) | Thm 2.2(a) = Prop-1; (b) trọng số → ≤ 3^r − 1 tần số; Prop 2.3 accessibility generic (1 qubit); QKAN thắng FourierKAN (không regularize) 10/10 phương trình, giải thích = coupling hệ số như implicit regularizer. ⇒ H-S01 là replication; B1 phải tune L2 |
| L-058 | Wakaura, Mulyawan, Suksmono, arXiv:2503.21336 v4 | full | 4 qubit VQKAN không thắng; ở N = 10 thắng nhưng KRR (LOOCV) bắt kịp; N = 100: 9.5 vs KRR 3.2 ⇒ "implicit regularisation… not an expressivity advantage"; pre-registered, Holm. ⇒ B3 (KRR), B8 (n-sweep), B9 |
| L-059 | Wakaura, Research Square rs-10200068/v2 (chưa bình duyệt) | full | QKAN tái tạo bằng TN bond dimension thấp ở độ chính xác đạt được (χ_need/χ_max 0.29→0.14) nhưng tăng gần mũ ở ε cố định; readout toàn cục ⇒ barren plateau; RBF trên toạ độ discrete-log đạt 0.97–1.00. ⇒ B12 (OSEE/χ sau train), B10 |
| L-097 | Campbell, Del Debbio, Wallden, "Circuit Harmonic Matrices", arXiv:2604.04292 (v2 10-2026) | full (targeted) | Đặc trưng zero-variance hệ số (Cor. IV.1), QNTK, cận affine-span (Cor. V.1); 1 input, L = 1 ⇒ **không chồng** Thm N/C/T; cảnh báo App. F.5 (tần số trung gian triệt tiêu ⇒ coarse path chỉ là siêu tập) |
| L-098 | Nemkov, Kiktenko, Fedorov, PRA 108, 032406 (2023) | full (targeted §I–II, p.9) | Thuật toán Pauli-path Clifford+Pauli; reverse light cone theo đồ thị (QAOA) — cận trên, không genericity |
| L-033 | Mhiri et al., Quantum 9, 1847 (2025) | abstract + targeted §3.2–3.3 | Backward causal light cone (brickwise 2-design, 1 lớp encoding) — cận trên |
| L-028f | Donaire et al., EAAI 164:113240 (2026) | full (PDF OA) | Nguồn 18 dòng (E.6) |
| L-073 | KQML-Liver, arXiv:2611.15241 (2026) | full | Đối tượng audit |

### E.2 Baseline bắt buộc B1–B12 (nguồn DEEP_READ_SYNTHESIS §3; khoá trong `docs/PREREGISTRATION.md` §5 — "thiếu một baseline bắt buộc ⇒ claim tương ứng không được nêu")

| ID | Định nghĩa | Nguồn lit. | Đã dùng ở đâu |
|---|---|---|---|
| B1 | FourierLink bậc 14 tune L2/spectral decay trong inner CV; FourierLink ràng buộc chẵn/lẻ + 1 góc trộn; PQCSim | L-053 App. C, L-058 | C01 (E011–E013), E044 (full/parity/MAP/MAP-shuffled) |
| B2 | KAN đơn, KAN + spline head, cùng latent → head cổ điển | L-004 §IV.A, L-008, L-030 | C02 bỏ PQC (E011/E012); KAN-only E044 (thắng 20/20), E050 |
| B3 | KRR/RBF-SVM, LR, HGB/LightGBM, TabPFN | L-058, L-008, L-039 | E013 (9 mô hình nested CV), E050 (LR/EBM/HGB); TabPFN chỉ ở I-51 (chưa chạy) |
| B4 | GAM, GA2M/EBM giới hạn trên tập cặp entangler, JOINT trên tập light-cone | L-038 | E040 (EBM cùng cặp), E041 (HGB giới hạn feature, MLP — bậc ≥ 3) |
| B5 | Fourier surrogate trên support reachable; RFF; NFS-lite | L-038, L-039, L-037 App. B.3 | E043 (B5-lite), E046 (twin trên light cone), E047 (twin đầy đủ + CP low-rank) |
| B6 | PQC separable; topology ngẫu nhiên cùng cạnh; all-to-all; topology tương quan input; ablation entangler encoding vs variational; Expose/Align | L-008, L-031, L-037, L-038, L-050/051 | E040 (khớp/không khớp/none/all-to-all) |
| B7 | Reachable-term audit (DFT tham số ngẫu nhiên) trước train | L-037 App. B.3 | E030; bắt buộc trong PREREGISTRATION |
| B8 | Quét n | L-058 Fig.4 | E044 (n ∈ {50,100,200,full}), E045–E047 (n 100…1600) |
| B9 | Pre-registration, seed ghép cặp, Holm, paired bootstrap CI vs bar tốt nhất | L-058, L-038 | PREREGISTRATION v1.0 (D-027), toàn bộ Stage II |
| B10 | Biểu diễn phase vs raw/PCA cho mọi mô hình | L-038, L-059 | khoá trong PREREGISTRATION khi so encoding |
| B11 | Sàng lọc Tier-1 interaction trước khi chạy lượng tử | L-038 §8 | E020 (15 biến thể dataset; ILPD ΔEBM pair −0.002) |
| B12 | Entanglement của mạch đã train (OSEE/χ) | L-059 | **chưa chạy** (H-P17/I-23, handoff §11.4) |

### E.3 Kết luận novelty (NOVELTY_CHECK P3.4 + NCT)
- **Đã bị literature phủ**: Prop-1a/1b (L-004, L-030, L-053); Prop-1c / F-009 cơ chế (L-030, L-035, L-036) → audit; Thm N/Cor N1 (L-037, L-098, L-033, L-035); Lem P (L-035 Eq.12, L-036); Thm T (partially, reformulation L-036); Prop S (partially, ngầm Pauli propagation); Conj T\* (partially, thực nghiệm L-036 203/204); RQ\*-1q (L-004 + L-030 §4 + L-053 + L-058) → **đã trả lời**; "topology từ dữ liệu" ở mức ý tưởng chung (L-050, L-051, L-052, L-037 cho đồ thị phần cứng; L-099 SVD hệ số); khung ANOVA để định vị QML trên tabular (L-038); "lợi ích = implicit regularization" (L-053, L-058); dequantization QKAN (L-059).
- **Novel-as-far-as-searched**: **Thm C** (genericity mức feature, L > 1, đồ thị bất kỳ, witness Clifford transport); **Prop P2/Cor P2′** (đặc trưng đồ thị GF(2) cho triệt tiêu cấu trúc mức term); chứng minh T\* (SR — chưa kiểm literature về ưu tiên); dạng cụ thể "đồ thị **tương tác target** (ước lượng trong train fold) → entangler graph + đối chứng surrogate cùng tập tương tác"; phân tích interaction contribution của PQC **bên trong hybrid KAN** trên clinical tabular small-n có đối chứng dequantization (GAP-01).
- Giới hạn tìm kiếm: không có Google Scholar/Semantic Scholar; arXiv cụm ngoặc kép recall thấp (nhiều truy vấn total = 0); NCT: 46 truy vấn arXiv + 2 id_list, OpenAlex 9, Crossref 5+1 (log `search_raw/querylog.tsv`, tag `NOVELTY-THEORY`).

### E.4 ILPD literature / inflation (ILPD_LITERATURE.md)

| ID | Protocol | Số chính |
|---|---|---|
| L-086 Ugwumba & Ndeekor 2026 (preprint) | nested CV 3×5, mọi bước fit trong fold, dedup 13 | **LR AUC 0.754 (0.717–0.790)**, SVM 0.741; single split SVM 0.806 (inflation); AUC nữ 0.629 vs nam 0.785 |
| L-087 Idrees 2026 PLoS ONE | 10×10 CV, SMOTE trong vs trước CV | inflation SMOTE-leak nhỏ nhưng "still relevant" với ILPD; LR hầu như không ảnh hưởng |
| L-028f Donaire 2026 (full) | split 75/25, loại 18 ca khỏi test | Acc 84 / Pr 81 / Rec 94 / F1 87 / Spec 73 / AUC 91 |
| L-073 KQML | single split 80/20, drop-18 trước split | Acc 0.8198, Rec 1.000, F1 0.8901; audit: AUC 0.700 vs LR 0.815 cùng split |
| L-028b Amin 2023 | không rõ vị trí tiền xử lý | acc 88.10%, AUC 88.20% |
| L-088 Mohamed 2024 | 10-fold, balancing/FS không rõ vị trí | acc 94.01%, AUC 94.25% |
| L-089 Rani 2025 | SMOTE-ENN + RFE | acc 93.2%, Brier 0.032 |
| L-028e Safriandono 2024 | QFE + SMOTE-Tomek | XGB acc 81%; LR-QFE recall "up to 99%" |
| L-074 Raubitzek 2023 | — | ILPD VQC acc 74% (thứ cấp qua Donaire) |
| L-090 / L-028d / L-028c | (thứ cấp qua Donaire) | QKNN 72.64%; V-NWFKNN 78/90/82/86 (TL-RUS 88/95/90/93); Stacking 90/90/90/90 |
| L-091 Ganie 2024 | **không phải ILPD** (30,691 mẫu) | acc 98.80% — không so được |

Quy luật [Interp]: số ≥ 0.88 đều single split / vị trí resampling không rõ / loại ca khó; nghiên cứu leakage-free cho 0.74–0.76 (khớp trần dự án F-004). KQML Table 1: dòng Safriandono LR-QFE (0.74/0.75/0.99/0.85) **trùng khớp cả 4 chỉ số** với số gốc ⇒ nhiều khả năng chép lại, không phải tái lập "leakage-free"; các dòng khác lệch số gốc (1/7 dòng chứng minh được).

### E.5 Landscape Quantum-KAN (QUANTUM_KAN_LANDSCAPE.md)
- **(A) activation 1 qubit DR** (Fourier activation, không entanglement): L-073 KQML, L-053 DARUAN (tự nhận "quantum-inspired"), L-054 QuIRK ("classically tractable"), L-064 QKAN-LSTM, L-065 HQKAN ECG, họ FWP (2605.06734, 2607.27945, 2606.27821 — chỉ title), L-067.
- **(B) block-encoding/QSP** (fault-tolerant, ngoài phạm vi): L-055 Ivashkov (npj QI 2026), L-061 Daskin, L-066 WQSP, L-060 (amplitude Chebyshev, "no quantum advantage claimed").
- **(C) variational mô phỏng lớp KAN**: L-056 VQKAN, L-057 EVQKAN (classical KAN chính xác hơn; 4110 cổng 2-qubit; rút kết quả cũ do label leak), L-058, L-059, L-062 QuKAN (QCBM).
- **(D) pipeline lai**: L-063 KACQ-DCNN (4 qubit 1 layer, heart disease, AUC 0.9477, không đối chứng dequantization; entanglement `[UNVERIFIED]`), L-070 H-QKAN (CNN vẫn tốt nhất), L-071, L-069, L-072, L-068 QCPIKAN.
- **Vấn đề chung**: chỉ Wakaura (L-058/059/060) và DARUAN (vs FourierKAN) có đối chứng surrogate cùng ngân sách; **không** bài nào phân tích cấu trúc tương tác (ANOVA) của phần lượng tử trong hybrid KAN, không bài clinical tabular nào có đối chứng dequantization. Contrarian: L-008, L-038, L-039, L-058, L-059, L-057, L-051, L-074, L-075, L-076, L-077, L-003 (MLP ≥ KAN cùng FLOPs), L-080, L-081 (focal loss gần như không giúp KAN — liên quan cấu hình KQML), L-010. Ngược chiều (protocol yếu): L-078 (3 seeds), L-063.

### E.6 Q-07 / 18 dòng (Q07_18ROWS.md) — chi tiết ngoài handoff F-007
- Donaire et al. **không khuyến nghị** loại dòng: họ loại 18 bản ghi **khỏi test set của chính họ** vì bị mô hình của họ phân loại sai cả 10 lần chạy (p.6 §4.2 bước 4; Table 8 p.12 "for reproducibility reasons"; Appendix p.13). Tiêu chí phụ thuộc kết quả test, không phải chất lượng dữ liệu. Xếp hạng "Q1" của EAAI `[UNVERIFIED]`.
- Đối chiếu (`literature/scripts/match_donaire_table8.py`, chỉ đọc `data/raw/`): 18 bản ghi Table 8 khớp 20 dòng CSV (R06 → 33/34, R10 → 105/106 là bản trùng sẵn có của ILPD). `DROP_IDX_18` = 16/18 bản ghi + bản sao thứ 2 của 2 cặp trùng; **R05 (CSV 69) và R13 (CSV 41), cả hai healthy, KHÔNG bị KQML loại**; không có dòng KQML loại nằm ngoài Table 8. Nhãn: 3 sick + 15 healthy. Logic khớp của notebook cell 11 vẫn khớp được 69 và 41 ⇒ danh sách hard-code bỏ sót không do lỗi khớp (nguyên nhân không xác định).
- KQML loại **trước split** (cell 11 → split cell 13), Donaire loại **khỏi test**.
- Ref. 7 của KQML: tiêu đề/vol. 135/Art. 109327/DOI 10.1016/j.engappai.2025.109327 — DOI **không tồn tại** (doi.org/Crossref 404); đúng là vol. 164, 113240, DOI 10.1016/j.engappai.2025.113240.
- Mâu thuẫn nội tại Donaire: 432 + 146 = 578 bản ghi với 191 ca âm, trong khi ILPD chỉ 167 ca âm (sau loại phải còn 552); "equal number" nhưng test 80/66; Gender trong Table 8 mã 0 = Male (ngược §4.2 "0 for Female").
- Đề xuất đã có: keep-all (dedup) làm phân tích chính, drop-18 chỉ sensitivity (D-024: không làm thêm).

### E.7 L-xxx quan trọng khác (ngoài handoff §13)
| ID | Vai trò trong lập luận |
|---|---|
| L-008 | Benchmark contrarian; DressedQuantumCircuit ≈ MLP ⇒ đo đóng góp bằng thay thế không xâm lấn |
| L-010 | Tree-based > DL trên tabular (bar HGB) |
| L-011 | TabPFN — cận trên small-n (I-51, chỉ định vị) |
| L-012, L-013 | GA2M/EBM — twin cùng cặp (B4, F-011) |
| L-015 | H-statistic — ước lượng đồ thị tương tác target |
| L-016, L-085, L-084 | Functional ANOVA (Hooker), Sobol′, purification — định nghĩa f_S |
| L-019 | ENS class-balanced loss (F-006 bug batch-mean; KQML trích sai trang) |
| L-020, L-021 | Leakage; bias khi chọn mô hình bằng CV ⇒ nested CV |
| L-022 | TRIPOD+AI — chuẩn báo cáo |
| L-023 | Nadeau–Bengio corrected t-test (bảo thủ ở n nhỏ, handoff §12) |
| L-029 | 1 qubit universal approximant (Prop-1) |
| L-031 | Không entangling ⇒ hàm tách (chiều cần Conj-2) |
| L-032, L-034, L-095 | Spectral bias / tần số cao triệt tiêu (H-S03) |
| L-033 | Backward causal light cone (Thm N known) |
| L-039 | NFS ≈ QNN (B5) |
| L-040, L-043, L-006, L-007 | Dequantization RFF/TN/surrogate (nền twin certification) |
| L-047 | QAOA — trích dẫn kinh điển light-cone (chi tiết thân bài `[UNVERIFIED]`) |
| L-048 | Light-cone ⇒ băng thông Fourier hữu hạn (theo tham số) |
| L-063 | KACQ-DCNN — đối thủ clinical-tabular gần nhất, thiếu dequantization |
| L-073 | Công trình gốc KQML-Liver |
| L-074, L-075, L-076, L-077 | QML không thắng baseline tuned (L-074 có ILPD) |
| L-081 | Focal loss không giúp KAN mất cân bằng (cấu hình KQML) |
| L-083 | Boosting với unit KA có ANOVA chính xác (bậc 3–6) — liên quan phương pháp P8 |
| L-086, L-087 | ILPD leakage-free AUC 0.754 / inflation SMOTE (trần F-004) |
| L-094 | QNN tự chọn tần số (trainable frequency) |
| L-097 | CHM — loại trừ chồng lấn novelty |
| L-028a–f | Baseline Table 1 KQML (E.4) |

### E.8 Thống kê verify citation (LITERATURE_REGISTRY.md)
- Seed P3.1: 33 mục kiểm (L-001..L-027 + L-028a..f): **verified 30, mismatch-corrected 3** (L-002 thiếu bản PRX; L-010 tiêu đề "typical"/track D&B `[UNVERIFIED]`; L-028f DOI/tiêu đề/volume sai trong chính paper KQML), **not found 0**.
- Mục B (L-029..L-099): 71 mục, **tất cả verified** metadata (arXiv/Crossref/OpenAlex); không mismatch/not found. Tổng registry: 99 mục (+6 mục con).
- Citation **không tồn tại**: DOI 10.1016/j.engappai.2025.109327 (ref. 7 KQML). Sai lệch nhỏ khác trong paper KQML: ref. 12 ILPD (tác giả/năm khác DataCite 10.24432/C5D02C), L-019 trang 9268–9277 vs Crossref 9260–9269.
- Còn `[UNVERIFIED]` về nội dung: L-024 ("BUPA target misuse"), L-047 (chi tiết light-cone), L-084 (venue AISTATS 2020), L-010 (track D&B), Q1 của EAAI, L-063 entanglement, companion L-036, L-059 ref. [2] (Shin et al. χ ≤ M_t), số mũ chi phí DMC của L-038.

---

Nguồn đã đọc: `handoff/README_CHUYEN_GIAO.md` (§0–2, §11.3–11.5, §12–13); `theory/THEORY_NOTES.md`; `theory/PROOF_F009_parity.md`; `theory/CONJ2_MULTILAYER.md`; `theory/review/REVIEW_2026-12-09.md`; `theory/review/SECOND_READER_2026-12-09.md` (+ danh sách `theory/review/second_reader/`); log `theory/review/r_conj2.log` (cuối), `r_f009.log`, `r_measure.log`, `r_tstar_ext.log`, `r_conj2.time`; `literature/NOVELTY_CHECK_THEORY_2026-12-09.md`; `literature/DEEP_READ_SYNTHESIS.md`; `literature/NOVELTY_CHECK.md`; `literature/Q07_18ROWS.md`; `literature/ILPD_LITERATURE.md`; `literature/QUANTUM_KAN_LANDSCAPE.md`; `literature/LITERATURE_REGISTRY.md`; 14 file `literature/deep_reads/*.md` (các mục câu hỏi, định lý/kết quả, implication); `docs/PREREGISTRATION.md` §5; `experiments/EXPERIMENT_REGISTRY.md` (bảng). Không mở: `theory/scripts/*.log` chi tiết, `theory/review/second_reader/*.log`, JSON kết quả.


> Bổ sung cho `handoff/README_CHUYEN_GIAO.md` (không lặp các bảng E0xx/F-xxx/H-xxx đã có ở đó). Mọi số liệu lấy nguyên văn từ file trong repo (liệt kê ở cuối). Mục ghi **"cập nhật bởi phụ lục"** là suy ra từ findings/decision mới hơn tài liệu gốc, không phải nội dung gốc của file đó. Ngày: 2026-12-10.

---

## F. Audit & báo cáo

### F.1 Các vấn đề audit PF-01..PF-09 (`reports/PRELIMINARY_AUDIT.md`, 2026-12-09)
Mức: 🔴 nghiêm trọng · 🟠 quan trọng · 🟡 nhỏ. Cột "Trạng thái hiện tại" = cập nhật bởi phụ lục theo F-xxx / E0xx / D-xxx.

| ID | Mức | Mô tả | Số liệu chính | Trạng thái hiện tại |
|---|---|---|---|---|
| PF-01 | 🔴 | Mạch thực thi **1 qubit**, 0 cổng 2-qubit, không ZZ/CNOT (cell 22: `n_qubits=1`, QAOAEmbedding 13 lớp, BasicEntanglerLayers 2 lớp; KAN `width=[15,16,8,1]` → latent vô hướng). Paper (Eq. 5, Fig. 4, §3.3) mô tả m qubit, J_ij Z_iZ_j, "2–3 qubits" | E001: 16 RX + 13 RY, 0 cổng 2-qubit, 14 cổng mã hoá dữ liệu | Kiểm chứng (F-001). Chạy đúng mô tả paper (C08/C09 2–3 qubit ZZ+CNOT) cũng ≈ C00 (D-013, BV §3) |
| PF-02 | 🔴 | Tầng lượng tử ≡ đa thức lượng giác 1 biến bậc ≤ 14 ⇒ KQML = KAN → link tuần hoàn 1-D → logistic; tái tạo cổ điển bằng ≤ 29 hệ số Fourier | Năng lượng phổ ở tần số > 14 ≈ 1e-16; hệ số ngẫu nhiên giảm 0.32, 0.20, 0.16 … 1e-5 (k=13) → O-001/H-S03 | Kiểm chứng (F-001) và làm chặt hơn: thực chất ~14 bậc tự do (họ con parity cos φ·E + sin φ·O, F-009/E031); trích dẫn Schuld et al. 2021 → Prop-1 "đã biết" (F-008) |
| PF-03 | 🔴 | 18 dòng bị loại thủ công (cell 11 `drop_idx`), không ghi tiêu chí, paper không nêu | 15/18 âm (83.3% vs 28.6%); LR OOF sai 10/15 ca âm bị loại vs 13.2% ca âm còn lại; xác suất nhãn đúng 0.506 vs 0.614; LR CV AUC 0.750 → 0.763; sau lọc + dedup 554 (403/151) | Giải thích (F-007/Q-07): nguồn là Donaire et al. 2026 loại khỏi **test set** của họ theo lỗi phân loại; KQML áp dụng 16/18 trước split. Quyết định D-010 → **D-024: drop18 là cấu hình chính**, keep-all một sensitivity ở kết quả cuối. drop18 nâng AUROC mọi mô hình (LR +0.013 … C00 last +0.041) |
| PF-04 | 🔴 | Hiệu năng gốc < LR trên cùng test split | Gốc TP81/FN0/TN10/FP20: spec 0.333, bal.acc 0.667, AUROC 0.700, MCC 0.517; LR (balanced) AUC 0.815, bal.acc 0.754 (acc 0.703); majority acc 0.730; CI95: acc [0.738, 0.880], spec [0.19, 0.51], AUC ≈ [0.60, 0.80]; n_test 111 (30 âm) | Kiểm chứng (F-003) và xác nhận dưới CV 5×5 (F-010, BV §2) |
| PF-05 | 🟠 | Input KAN = 15 thành phần PCA(7)+FA(7)+LDA(1), không có feature gốc; importance theo TB, A/G… (Table 2/Fig. 5) cần back-projection qua PCA/FA/LDA và x·cos x (không đơn ánh) — không có code | — | **Mở**: code diễn giải gốc không có trong repo/notebook (Init report §4); P1.2 chưa làm; I-07 hạ ưu tiên (T2). C05 (raw features) không khác C00 (+0.014 [−0.038, +0.065]) |
| PF-06 | 🟠 | Siêu tham số/epoch có dấu hiệu chỉnh theo test: early stopping bị comment; epochs 200/223; psi 0.5/0.502; val loss min ~epoch 18 rồi tăng; val 222 mẫu (40%) không dùng chọn mô hình; train 221 | gamma 4.5, alpha 0.3 không ghi nguồn | Kiểm chứng một phần (F-005: val loss min epoch 18, huấn luyện tới 223). C00 `last` 0.623 vs `best_val` 0.708 AUROC |
| PF-07 | 🟠 | Một split/seed; baseline "reproduced" trong Table 1 không có code; so sánh ở ngưỡng 0.5 | — | Xử lý bằng E013 (9 baseline nested, BV §2); code baseline gốc vẫn không có |
| PF-08 | 🟡 | (a) class weight {0:1.858, 1:0.142} (13:1) + Focal α=0.3 nhưng mô hình vẫn thiên lớp dương; (b) x·cos x không đơn điệu; (c) paper nói Hadamard init, QAOAEmbedding không có; (d) dataset + LICENSE Apache-2.0 bị xoá khỏi HEAD gốc | — | (a) giải thích bởi PF-09; (b) C06 bỏ x·cos x: +0.004 [−0.052, +0.060] (không kết luận); (d) khôi phục từ history + sha256 (Init report) |
| PF-09 | 🟠 | (bổ sung P2.1) ENS weighting gần như không hoạt động: `reduction="mean"` mặc định ⇒ loss scalar, nhân trọng số trung bình batch; với Adam ≈ chỉ đổi tỉ lệ bước; cân bằng lớp thực tế chỉ từ Focal α | — | Kiểm chứng cơ chế (F-006) + hiệu ứng: C03 (bỏ weighting) +0.001 [−0.004, +0.006], tương đương ±0.05 |

Lý do reviewer Q1 sẽ từ chối bản gốc (audit §5, 7 điểm): quantum không cần thiết/không như mô tả; hiệu năng ≤ LR (AUC 0.70); loại dữ liệu không báo cáo; một split, không CI/test; diễn giải feature gốc không có cơ sở; một dataset; không ablation.

### F.2 Baseline Verification (`reports/BASELINE_VERIFICATION_REPORT.md`, P2.5; bảng tự sinh `reports/p2/`)
Protocol: RepeatedStratifiedKFold 5×5, `random_state=2026`; preprocessing trong train fold; KQML inner train/val 50/50, báo cáo `last` (epoch cố định như paper) và `best_val`; baseline nested CV; CI 95% Nadeau–Bengio (1/25 + 1/4); Holm trong họ; TOST ±0.05 (margin **đặt trong lúc phân tích P2, không khoá trước** — BV §5; margin khoá sau này là δ_R 0.02). Nhánh chính drop18 (554), sensitivity keep18 (570, chỉ C00/C01/C02).

**AUROC baseline (drop18 / keep18):** SVM-RBF 0.775 [0.728, 0.822] / 0.754; EBM 0.768 / 0.748; LR 0.764 [0.726, 0.803] / 0.751; CatBoost 0.758 / 0.732; RF 0.755 / 0.731; LightGBM 0.745 / 0.720; XGBoost 0.744 / 0.718; MLP 0.614 / 0.598; Majority 0.500. Không baseline nào khác LR có ý nghĩa.

**Cấu hình KQML C00–C10 (drop18, AUROC [CI95], `reports/p2/tables.md`; Δ vs C00 cùng state [CI90], `paired_same_state_vs_C00.md`):**

| Config | Thay đổi | best_val | Δ best_val (TOST ±0.05) | last | Δ last |
|---|---|---|---|---|---|
| C00 | bản gốc | 0.708 [0.652, 0.765] | — | 0.623 [0.554, 0.692] | — |
| C01 | PQC → Fourier link bậc 14 | 0.694 | −0.014 [−0.041, +0.012] ✓ (keep18 −0.002 ✓) | 0.613 | −0.010 |
| C02 | bỏ PQC (KAN + linear head) | 0.707 | −0.002 [−0.032, +0.029] ✓ (keep18 +0.009 ✓) | 0.686 | **+0.062** [+0.014, +0.110], p 0.036, p_Holm 0.36 (keep18 +0.066, p_Holm 0.10) |
| C03 | bỏ class weighting | 0.709 | +0.001 [−0.004, +0.006] ✓ | 0.620 | −0.003 ✓ |
| C04 | per-sample weights | 0.698 | −0.011 [−0.055, +0.034] | 0.621 | −0.002 |
| C05 | raw features | 0.722 | +0.014 [−0.038, +0.065] | 0.609 | −0.014 |
| C06 | bỏ x·cos x | 0.713 | +0.004 [−0.052, +0.060] | 0.626 | +0.003 |
| C07 | KAN → MLP backbone | 0.677 | −0.031 [−0.065, +0.003] | 0.637 | +0.014 |
| C08 | PQC 2 qubit ZZ+CNOT | 0.702 | −0.007 [−0.035, +0.022] ✓ | 0.607 | −0.017 |
| C09 | PQC 3 qubit ZZ+CNOT | 0.704 | −0.004 [−0.039, +0.031] ✓ | 0.627 | +0.004 |
| C10 | val 20% | 0.708 | −0.000 [−0.047, +0.046] ✓ | 0.608 | −0.015 |

So với LR (Holm): C00 `last` −0.141 (drop18, p_Holm 0.011), −0.169 (keep18, p_Holm < 0.001); C00 `best_val` −0.056 (p 0.032, p_Holm 0.39) / −0.074 (keep18, p_Holm 0.06). Ngưỡng 0.5, C00 last drop18: Acc 0.680, Rec 0.810, Spec 0.335 vs majority Acc 0.727, Rec 1.000 ⇒ accuracy/recall không phân biệt KQML với bộ phân loại hằng. Tái lập E010: TP81/FN0/TN10/FP20; Kaggle py3.13 ≡ local py3.11 tới 1e-6 (E901).

### F.3 G1 — Foundation Gate (`reports/G1_GATE_REVIEW.md`, D-027, 2026-12-09)
| ID | Tiêu chí | Bằng chứng | Kết quả |
|---|---|---|---|
| F1 | Reproduction | E010 khớp confusion matrix; sai lệch giải thích bởi F-007, F-003, F-010 | ✅ |
| F2 | Baseline + CI | BV report (ILPD) + E020 (14 dataset, NB CI) | ✅ |
| F3 | Protocol frozen | PREREGISTRATION v1.0, sha256 trong D-027 (+ D-026: ≥ 4 dataset đạt audit, ≥ 2 liver) | ✅ |
| F4 | Synthetic suite | 13 family, 80/80 unit test; E021 oracle recall 1.00 (chứng minh pipeline đúng, không chứng minh learnability) | ✅ |
| N1 | Novelty | RQ\* "partially known với khoảng trống rõ" (F-008); Thm C/Prop P2 novel-as-far-as-searched (D-025) | ✅ có điều kiện (claim lý thuyết chỉ dùng sau review) |
| U1 | Q-01 | D-010 → D-024 | ✅ |
Trigger: **T2 kích hoạt** (E020: không dataset y sinh có tín hiệu tương tác rõ) ⇒ T-INT chủ yếu synthetic, liver là case study; **T1 không kích hoạt**. Quyết định Continue → Stage II. Skeptic ghi: E020 đã thấy AUROC baseline trên 3 dataset confirmatory lúc đó; δ_R 0.02 khoá trước khi chạy phương pháp mới.

### F.4 G2 — Mechanism/Scenario Gate (`reports/G2_GATE_REVIEW.md`, D-034, 2026-12-10)
- **α — không đạt**: (i) không family/n nào PQC khớp vượt surrogate tốt nhất cùng cấu trúc và bậc (oracle E043 twin ≥ PQC 13/14; không oracle E045 0/21; bậc cao E047 CP ≥ PQC); sample-efficiency ≤ 1/1.5: không ô nào; (ii) không áp dụng; (iii) E044 PQC kém KAN-only 20/20 ô.
- **β — đạt có điều kiện**: mọi lợi ích PQC thấy được (khớp ≫ không khớp; parity3 PQC > EBM; product_k5 PQC > twin đầy đủ) được surrogate cùng cấu trúc tái tạo hoặc vượt. Điều kiện/khác chữ: TOST δ_S chưa kiểm từng ô; ô parity3 learned n=400 PQC 0.671 vs twin_cone 0.629 (Δ +0.042; contrast PQC − max(twin_learned, EBM) +0.166, p_Holm 0.40), HGB 0.678 ≥ PQC; dữ liệu thật TOST ±0.02 không đạt vì power. Insight: twin certification (CD-1), lý thuyết reachable-term (Thm T/T\*/C), audit KQML (F-007, F-009, F-010, F-014).
- **γ — không chọn**: twin Fourier vượt EBM khi tương tác bậc ≥ 3 (parity3 oracle n=400 twin 0.929 vs EBM 0.511; learned twin_cone 0.629 vs EBM 0.505).
- Hệ quả P8: bỏ M-α1/M-α2; giữ M-β1, M-β2; baseline bắt buộc EBM/GA2M, HGB, LR, KAN-only. Điều kiện xét lại (D-034): cuối P8 không ứng viên ngang EBM/HGB với lợi thế phụ ⇒ γ. **Trạng thái (cập nhật bởi phụ lục)**: điều kiện này đã xảy ra ở vòng 1 (E050/F-015/D-035); vòng 2 hay γ chưa quyết (D-036 chưa ghi).

### F.5 Project Initialization (`reports/PROJECT_INITIALIZATION_REPORT.md`)
Repo gốc `nhatlong113/KQML-Liver` @ `c49b57f15581905b861d783fbd653cd25b57d366`; khôi phục từ history: ILPD csv (`c49b57f^`), `1-82-80.ipynb` (`2e0a1d5^`), LICENSE Apache-2.0 (`c901576^`). sha256: ILPD `087742ae…05bac3`; `kqml-liver.ipynb` `f6c88f2d…bc7542`; `1-82-80_from_git_history.ipynb` `e511a77b…be483`; PDF paper `d1701f6b…48a`; LICENSE `c71d239d…0ab4`; Master Prompt PDF `d45f74c4…2d4` (bản gốc lúc P0). Môi trường gốc Python 3.10.22 (Kaggle); dựng lại 3.11.18, torch 2.9.1+cpu, pykan 0.2.8, pennylane 0.42.3, sklearn 1.7.1, numpy 2.2.6; máy 4 CPU / 15 GB / không GPU. Blocker: không quyền push `main` (Q-02, vẫn mở).

### F.6 Compute
- `reports/compute_utilization.md` (tự sinh, **cũ**: 2026-12-09T12:23Z, chỉ giai đoạn P2): kaggle/nhatlong 39 run (36 OK, 3 fail "code"), 38 unit, 1.63 unit-h, queue 39 s; local 20 run (18 OK, 2 "lost"), 18 unit, 0.94 unit-h; span 0.81 h, 56 unit, 68.8 unit/h; E011_C00_resume 1, E012_2branch 10, E012_1branch 40 done.
- **Tính lại bởi phụ lục** (chỉ đọc `experiments/job_registry.jsonl`, 2913 sự kiện, 2026-12-09T11:34Z → 2026-12-10T05:17Z; số run = run đã collect; unit-h = tổng wall-time unit, chưa nhân lõi): kaggle 748 run (746 OK, 2 fail "code"), 2468 unit, **≈124.2 unit-h**, 16 alias tài khoản (D-023); local 21 run, 21 unit, ≈1.1 h. Sự kiện khác: 78 submit_failed, 59 reset, 14 job_cancelled, 4 lost, 4 collect_failed. Theo experiment (run / unit / unit-h): E012_1branch 40/40/2.2; E012_2branch 10/10/0.3; E012_keep18 12/12/0.6; E040 70/70/2.4; E041 70/70/0.1; E042 40/40/2.5; E044_A 48/240/20.4; E044_B 72/360/43.6; E045 210/210/9.3; E047 80/240/10.7; E050_real 25/125/11.1; E050_syn 70/1050/22.0; smoke/E901 nhỏ. E000/E001/E010/E013/E020/E021/E030–E032/E043/E046 không có trong registry (chạy local ngoài orchestrator; E020 ≈ 1.2 CPU-h theo README E020).

---

## G. Dataset đầy đủ

Nguồn: `datasets/DATASET_AUDIT_REPORT.md` (P4.1), `datasets/REPUTABLE_DATASET_REVIEW.md`, `datasets/DATASET_REGISTRY.md`, `datasets/PARTITION_PROPOSAL.md` (**đã bị thay thế**), PREREGISTRATION A1/A2, `datasets/loaders.py`.

### G.1 Quy ước loader (`datasets/loaders.py` docstring)
Đọc thẳng raw (zip/ARFF/CSV) trong `data/raw/` hoặc `data/external/<DS>/`, kiểm sha256 với `SHA256SUMS` mỗi lần đọc; X chỉ float64, NaN = missing, **không impute trong loader**; y ∈ {0,1}, 1 = bệnh/biến cố; nhị phân → {0,1}; nominal → 0..k-1 + `meta["nominal_levels"]`; ordinal giữ số; loại cột id/thời gian theo dõi/nguồn nhãn (`meta["excluded_columns"]`); dedup trùng chính xác feature+nhãn trừ dataset < 3 biến liên tục độ phân giải cao (Haberman) và dataset có id bệnh nhân duy nhất (DS-16/17/20); nhãn định nghĩa a priori. `DESCRIPTIVE_ONLY = {"DS-16", "DS-20"}`. Self-test `python -m datasets.loaders --selftest` (OK DS-01..DS-20); `--export` → `data/processed/` (gitignored). Quy tắc mốc survival mới (review §1): mặc định 5 năm; nếu > 20% kiểm duyệt trước mốc → số năm nguyên lớn nhất có ≤ 20% bị loại (DS-04/DS-14 dùng quy tắc cũ ≤ 15% với mốc tròn).

### G.2 Bảng DS-01..DS-20
Vùng theo **A2/D-029 (khoá)**. n, d sau làm sạch; dương (%).

| ID | Dataset / nguồn (citation) | n | d | Dương | Nhãn | Vùng | Vấn đề audit / lý do |
|---|---|---|---|---|---|---|---|
| DS-01 | ILPD, UCI 225 (doi 10.24432/C5D02C; Ramana et al. 2011 IJDMS 3(2)); CC BY 4.0 | 554 (drop18) / 570 (keep18) | 10 (9 cont/1 bin) | 403 (72.7%) / 406 (71.2%) | Selector "labeled by the experts" (416/167 gốc) | **exploratory** (drop18) | Tiêu chí chẩn đoán không công bố; A/G 4 missing (MCAR, Fisher p 0.30); TB–DB Spearman 0.96; tuổi > 89 mã 90; không patient ID; 13 dòng trùng; 18 dòng loại (PF-03/F-007); file repo trùng 100% zip UCI |
| DS-01-keep18 | như trên | 570 | 10 | 71.2% | như trên | sensitivity (chỉ kết quả cuối) | — |
| DS-02 | HCV data, UCI 571 (doi 10.24432/C5D612; Hoffmann et al. 2018 J Lab Precis Med 3:58) | 608 | 12 | 75 (12.3%) | Hepatitis/Fibrosis/Cirrhosis (24/21/30) vs blood donor (533); loại 7 suspect donor | **sanity** | Case–control (spectrum bias); ALP missing 18 ô **100% ở bệnh nhân** (Fisher p 6e-18, MNAR) ⇒ không missing-indicator; AST AUROC 0.947; ceiling |
| DS-03 | Hepatitis, UCI 46 (doi 10.24432/C5Q59J; Gong/Cestnik 1988) | 155 | 19 (6/13) | 32 (20.6%) | DIE vs LIVE | **loại (D-028)** | Nguồn lâm sàng "unknown"; khung thời gian tử vong không định nghĩa; 167 ô missing, 48% dòng (PROTIME 43%); LIVER_BIG/FIRM missing liên hệ nhãn p ≈ 0.03–0.05 |
| DS-04 | Cirrhosis/Mayo PBC RCT, UCI 878 (doi 10.24432/C5R02G; Dickson et al. 1989 Hepatology 10:1-7, doi 10.1002/hep.1840100102) | 269 | 17 (10/5/2) | 75 (27.9%) | Tử vong ≤ 4 năm; loại 43 kiểm duyệt/ghép gan trước mốc; chỉ 312 BN RCT | **confirmatory (khoá)** | Leakage loại: N_Days, Status, ID; missing Chol 27, Trig 29, Copper 2, Platelets 4 (p ≥ 0.48); 106 BN ngoài RCT bị loại (thiếu 9 biến); dữ liệu 1974–84; mốc: 3 năm 59/240/13, **4 năm 75/194/43 (13.8%)**, 5 năm 85/159/68 (21.8%). Đã bị E020 "nhìn" baseline |
| DS-05 | BUPA Liver Disorders, UCI 60 (doi 10.24432/C54G67; Forsyth 1990) | 341 | 5 | 173 (50.7%) | drinks ≥ 3 (median split); **không** dùng `selector` | **loại (D-028)** | Nhãn = mức uống rượu, không phải bệnh gan; 4 cặp trùng (UCI note) loại; tín hiệu yếu (gammagt 0.65) |
| DS-06 | NHANES NAFLD | — | — | — | cần xây nhãn | **hoãn** | elastography/index + điều kiện CDC; chưa làm |
| DS-07 | Chronic Kidney Disease, UCI 336 (doi 10.24432/C5G020) | 400 | 24 (11/10/3) | 250 (62.5%) | ckd vs notckd | **loại (D-028)** | 1012 ô missing, 242/400 dòng; missingness ckd ≫ notckd (rbc 57% vs 6%); AUROC #missing/dòng 0.82; hemo 0.967, pcv 0.952 (ceiling); pot 47, sod 4.5 phi sinh lý; zip chỉ có .rar → dùng `uci_data.csv` |
| DS-08 | Heart Disease Cleveland, UCI 45 (doi 10.24432/C52P4X; Detrano et al. 1989 Am J Cardiol 64:304-310) | 303 | 13 (5/3/2/3) | 139 (45.9%) | num > 0 | **development** | Missing ca 4, thal 2; không trùng/leakage; `cleveland.data` 76 thuộc tính bị hỏng → dùng processed |
| DS-09 | Pima, OpenML 37 (licence "Public"; Smith et al. 1988) | 768 | 8 | 268 (34.9%) | tested_positive (WHO) | **loại (D-028)** | 0 phi sinh lý → NaN: insu 374 (49%), skin 227 (30%); plas chồng lấn định nghĩa nhãn `[UNVERIFIED]`; license NIDDK `[UNVERIFIED]`; không còn trên UCI |
| DS-10 | WDBC, UCI 17 (doi 10.24432/C5DW2B; Street et al. 1993 — DOI SPIE `[UNVERIFIED]` lần review) | 569 | 30 | 212 (37.3%) | malignant | **sanity** | 17 cặp |ρ| > 0.95; 5 feature AUROC > 0.95 (ceiling, không leakage) |
| DS-11 | Haberman, OpenML 43 / UCI 43 (doi 10.24432/C5XK51) | 306 | 3 | 81 (26.5%) | chết ≤ 5 năm sau mổ | **loại (D-028)** | d=3 (đồ chơi); 17 dòng trùng giữ lại; bài gốc 1976 chưa xác minh |
| DS-12 | Vertebral Column 2C, OpenML 1524 / UCI 212 (doi 10.24432/C5K89B) | 310 | 6 | 210 (67.7%) | abnormal | **loại (D-028)** | Đẳng thức pelvic_incidence = pelvic_tilt + sacral_slope (sai số 1e-6); nhãn suy từ số lượng (1 = Abnormal) |
| DS-13 | Thoracic Surgery, OpenML 4329 / UCI 277 (doi 10.24432/C5Z60N; Zięba et al. 2014) | 470 | 16 | 70 (14.9%) | tử vong ≤ 1 năm | **loại (D-028)** (trước đó confirmatory theo v1.0) | PRE5 > PRE4 ở 22 dòng (phi sinh lý), PRE5 max 86.3; PRE19/PRE32/PRE25 gần hằng |
| DS-14 | Heart Failure Clinical Records, UCI 519 (doi 10.24432/C5Z89R; Ahmad et al. 2017 PLoS ONE 12:e0181001; Chicco & Jurman 2020 BMC MIDM 20:16) | 290 | 11 (6/5) | 54 (18.6%) | tử vong ≤ 60 ngày; loại 9 kiểm duyệt | **confirmatory (khoá)** | `time` leakage (median 44.5 vs 172 ngày) đã loại; platelets 263358.03 × 25 (impute ở nguồn? `[UNVERIFIED]`); 90 ngày loại 15.05% → chọn 60. Đã bị E020 "nhìn" baseline |
| DS-15 | Diabetic Retinopathy Debrecen, UCI 329 (doi 10.24432/C5XP4P; Antal & Hajdu 2014) | 1146 | 19 (16/3) | 606 (52.9%) | DR grade 1–3 | **loại (D-028)** (trước đó exploratory) | Feature là output thuật toán ảnh (12 cặp |ρ| > 0.95); 5 trùng loại; nhiều ảnh/BN `[UNVERIFIED]` |
| DS-16 | GBSG2, CRAN `survival` 3.8-13 `gbsg` = `TH.data` 1.1-5 `GBSG2` (Schumacher et al. 1994 JCO 12:2086-2093, doi 10.1200/JCO.1994.12.10.2086) | 555 | 8 | 224 (40.4%) | RFS ≤ 3 năm (5 năm loại 40.8% → 3 năm loại 19.1%) | **confirmatory (khoá, chỉ thống kê mô tả, chưa từng fit mô hình)** | Loại pid, rfstime, status; không missing/trùng; ceiling **không kiểm** (bảo vệ) |
| DS-17 | Colon (NCCTG/Intergroup 0035), CRAN `survival` `colon` (Moertel et al. 1990 NEJM 322:352-358, doi 10.1056/NEJM199002083220602) | 915 | 11 | 478 (52.2%) | RFS ≤ 5 năm; loại 14 (1.5%) | **development** | 2 bản ghi/BN → gộp; `node4` mâu thuẫn `nodes>4` ở 12 BN (giữ cả hai); nodes missing 18, differ 23; 13 dòng trùng X+y giữ (id khác); max AUROC đơn biến 0.650 |
| DS-18 | FLChain Olmsted, CRAN `survival` `flchain` (Dispenzieri et al. 2012 Mayo Clin Proc 87:517-523, doi 10.1016/j.mayocp.2012.03.009) | 7679 | 7 | 935 (12.2%) | tử vong ≤ 5 năm; loại 195 (2.5%) | **development** (train subsample phân tầng min(n_outer_train, 2000), seed 2026+fold_id — A2) | Loại `chapter` (nguyên nhân tử vong, leakage), `flc.grp`, futime/death; creatinine missing 17% (AUROC #missing 0.555); 3 người futime=0; max AUROC đơn biến 0.795 (age) |
| DS-19 | Heart Disease Hungarian, UCI 45 (cùng zip DS-08; Detrano 1989) | 293 | 10 | 106 (36.2%) | num > 0 | **development** | slope/ca/thal missing 65/99/90% → loại (quy tắc > 50%); chol missing 22; 1 trùng loại; max AUROC 0.792 (cp) |
| DS-20 | Rotterdam, CRAN `survival` `rotterdam` (Foekens et al. 2000 Cancer Res 60:636-643, PMID 10676647) | 2837 | 10 | 1266 (44.6%) | RFS ≤ 5 năm, định nghĩa bảo thủ; loại 145 (4.9%) | **dự trữ** (không bao giờ development; chỉ transport post-hoc sau G3) | Cùng bài toán GBSG2; hormon/chemo không ngẫu nhiên; 6 dòng trùng feature giữ; chỉ thống kê mô tả |
| DS-SYN | Synthetic suite (§H.6) | — | — | — | — | exploratory seed 0–9; confirmatory seed 1000–1019 | — |

License: UCI = CC BY 4.0 (trích trang UCI 2026-12-09); OpenML = `Public`; CRAN `survival` LGPL ≥ 2, `TH.data` GPL-3. Tarball CRAN kiểm md5 (survival `f6593695…`, TH.data `399d57a6…`), không lưu trong repo.

### G.3 Ứng viên bị loại / không thu thập / hoãn
| Ứng viên | Lý do (tiêu chí R1–R5, P) |
|---|---|
| BUPA với `selector` làm nhãn | selector là biến chia train/test (metadata UCI; L-024) |
| Parkinsons (UCI 174 / OpenML 1488) | 195 bản ghi / 31 người → rò rỉ danh tính nếu CV theo dòng |
| Breast-w (OpenML 15); Heart-statlog (53); hepatitis (55); ILPD (1480) | trùng/chồng lấn DS-10, DS-08, DS-03, DS-01 |
| Cirrhosis 106 BN ngoài RCT; HCV 7 "suspect donor" | thiếu 9 biến; nhãn mơ hồ |
| WHAS500 | R2 ❌ (tập con sách, license không rõ, nguồn chỉ qua web.archive); R4 ❌ `los`, `dstat` leakage; n=500, d=14, tử vong 43% |
| ACTG 320 (Hammer et al. 1997 NEJM) | P ❌: dương 96/1151 = 8.3% (< 10%); tử vong 2.3% |
| Diabetes 130-US (Strack et al. 2014; UCI 296) | R4 ❌ nhiều encounter/BN, weight missing ~97%; n=101 766, > 40 feature |
| HCC Survival Coimbra (Santos et al. 2015; UCI 423) | P ❌ n=165, d=49; ~10% ô missing |
| NAFLD Olmsted (`nafld1`) | ⏸ hoãn: baseline chỉ age/male/weight/height/bmi; xét nghiệm dọc ở `nafld2` |
| PhysioNet/CinC 2012 | ⏸ reserve: chuỗi 48 h cần quy tắc trích feature khai báo trước |
| SUPPORT2 (Knaus et al. 1995; UCI 880) | ⏸ reserve development: license `[UNVERIFIED]`; nhiều cột hậu nghiệm phải loại; n=9105 |
| GLOW500 (`aplore3`) | ⏸ reserve: `fracscore` tổng hợp; tập con sách |
| BURN1000 | ❌ age + TBSA gần quyết định (ceiling), d=6 |
| MYOPIA | ❌ R1 (bài gốc `[UNVERIFIED]`) |
| indo_rct (`medicaldata`) | ❌ R5 chưa thấy trong tài liệu phương pháp |
| mgus2; nwtco | ❌ P: d=5; d≈4 |
| Heart Disease Switzerland / VA Long Beach | ❌ Swiss chol = 0 ở 123/123, dương 93.5%; VA missing ~28%, dương 74.5% |
| DS-OML (OpenML-CC18 subset tabular không y sinh) | ◐ chưa lấy |

### G.4 Lịch sử phân vùng (để tránh nhầm)
1. `PARTITION_PROPOSAL.md` (P4.3, sha256 `440636fa…`) → D-026 / PREREG v1.0 §2: exploratory = synthetic + DS-01 + DS-15; development = DS-03, DS-08, DS-12, DS-09; confirmatory = DS-04, DS-14, DS-13 + synthetic mới; sanity = DS-02, DS-07, DS-10. **Đã bị thay thế.**
2. A1 (D-028): loại 8 dataset (DS-03, 05, 07, 09, 11, 12, 13, 15).
3. **A2 (D-029, hiện hành)**: exploratory = synthetic 0–9 + DS-01 drop18; development = DS-08, DS-17, DS-18, DS-19; confirmatory = DS-04, DS-14, DS-16 + synthetic 1000–1019; sanity = DS-02, DS-10; dự trữ = DS-20.
Bảo vệ confirmatory (proposal §3, phần lớn đi vào PREREG): không chạm trước G3; seed outer-CV confirmatory mới; guard `KQML_ALLOW_CONFIRMATORY=1` mới chỉ là **đề xuất, chưa cài**. Contamination còn lại: E020 đã chạy LR/EBM/HGB trên DS-04, DS-14 (công bố, PREREG §0).

### G.5 Kết quả E020 — sàng lọc tương tác theo dataset (`experiments/E020_interaction_screening/README.md`)
Protocol: 5×3 repeated stratified (giảm từ 5×5 chỉ vì thời gian, trước khi xem kết quả; DS-07/DS-10 5×1), seed 2026; impute median/mode trong fold, **không** missing-indicator; EBM_main (interactions=0, outer_bags 8) vs EBM_pair (10 cặp), LR (C=1), HGB_add (no_interactions) vs HGB_full; NB corrected t; SESOI 0.01. Verdict khai báo trước: ceiling (EBM_main ≥ 0.97); interaction evidence (CI dưới > 0 cho cả EBM và HGB); weak/partial (một trong hai); additive-consistent; inconclusive.

| Dataset | AUROC EBM_main / EBM_pair / LR | ΔEBM pair−main [CI95] | ΔHGB full−add [CI95] | post-hoc EBM_pair−LR | Verdict |
|---|---|---|---|---|---|
| DS-15 | 0.769 / 0.801 / 0.804 | +0.0325 [+0.0146, +0.0503] | +0.0541 [+0.0303, +0.0779] | −0.0025 | interaction evidence (nghi artifact cộng tuyến ma_a0k, ρ 0.96–0.998; H² ≤ 0.02) |
| DS-14 | 0.715 / 0.724 / 0.697 | +0.0092 [−0.0113, +0.0297] | −0.0055 | +0.0272 | inconclusive |
| DS-11 | 0.682 / 0.687 / 0.690 | +0.0051 [−0.0251, +0.0352] | +0.0286 | −0.0028 | inconclusive |
| DS-12 | 0.917 / 0.922 / 0.933 | +0.0050 [−0.0076, +0.0176] | +0.0385 | −0.0110 | inconclusive |
| DS-10 | 0.995 / 0.996 / 0.995 | +0.0007 | +0.0041 | +0.0008 | ceiling |
| DS-04 | 0.912 / 0.912 / 0.909 | +0.0001 [−0.0183, +0.0185] | +0.0059 | +0.0033 | inconclusive |
| DS-07 | 1.000 / 1.000 / 1.000 | −0.0003 | −0.0004 | −0.0004 | ceiling |
| DS-09 | 0.842 / 0.841 / 0.836 | −0.0009 [−0.0085, +0.0066] | +0.0114 | +0.0050 | inconclusive |
| DS-02 | 0.990 / 0.989 / 0.972 | −0.0011 | +0.0017 | +0.0168 | ceiling |
| DS-05 | 0.637 / 0.635 / 0.662 | −0.0018 [−0.0141, +0.0106] | +0.0783 [+0.0220, +0.1346] | −0.0266 | weak/partial (HGB only; thực chất HGB_add underfit 0.548) |
| DS-01 | 0.772 / 0.770 / 0.774 | −0.0022 [−0.0110, +0.0066] | +0.0083 | −0.0046 | inconclusive (EBM CI trên < 0.01) |
| DS-01-keep18 | 0.745 / 0.739 / 0.756 | −0.0056 [−0.0162, +0.0050] | +0.0080 | −0.0167 | inconclusive |
| DS-03 | 0.871 / 0.864 / 0.858 | −0.0064 [−0.0364, +0.0236] | +0.0037 | +0.0063 | inconclusive |
| DS-08 | 0.911 / 0.902 / 0.905 | −0.0090 [−0.0177, −0.0002] | −0.0078 | −0.0031 | inconclusive |
| DS-13 | 0.665 / 0.642 / 0.689 | −0.0229 [−0.0782, +0.0325] | +0.0155 | −0.0468 | inconclusive |

Kết luận E020: không dataset nào có mô hình chứa tương tác vượt LR có ý nghĩa; HGB_add < LR ở 14/15 dataset (contrast HGB bị phóng đại); pair share full-fit cao ở DS-03/DS-14 (0.44–0.45) là overfit. ⇒ H-S06 hỗ trợ sơ bộ; T2. Sau D-028 chỉ còn DS-01, DS-04, DS-08, DS-14 trong bằng chứng E020; DS-15 bị loại nên không còn "case tương tác". E020 **không** chạy DS-16..DS-20; mức cộng tính của DS-17/18/19 được thấy gián tiếp ở E050 (LR class-balanced mạnh nhất 3/4, F-015).

---

## H. Protocol & chiến lược

### H.1 Pre-registration (`docs/PREREGISTRATION.md` v1.0 + A1–A4)
- **Khoá**: primary metric, phân vùng, protocol, thống kê, margin, baseline, tiêu chí G2/G3, quy tắc báo cáo. **Không khoá**: kiến trúc phương pháp mới và danh sách ứng viên P8 (addendum tại G3). Thay đổi chỉ qua addendum có ngày, trước khi nhìn dữ liệu bị ảnh hưởng.
- **Hypotheses pre-register**: H-S01 (PQC 1q ≡ FourierLink bậc 14, TOST δ_R; confirmatory Stage III); H-S02 (chỉ báo cáo, không kiểm thêm — D-024); H-S04 (lý thuyết; 1 counterexample |term| > 1e-12 ⇒ bác bỏ); **H-S05 primary Stage II** (PQC topology khớp vượt surrogate cùng cấu trúc; prior khai báo **âm**); H-S06 (mô tả); H-S03/S07/S08 exploratory.
- **Resampling**: outer `RepeatedStratifiedKFold(5,5,2026)` ghép cặp (sanity DS-07/DS-10: 5×1); inner `StratifiedKFold(5, shuffle, 2026+outer_fold_id)` cho mọi lựa chọn; ngân sách tuning bằng nhau, mặc định 20 cấu hình random search. Preprocessing: impute median/mode + indicator nếu thiếu > 5%, one-hot, standardize; góc PQC min-max về [−π, π] fit trên train, clip. Synthetic: train = n mẫu đầu, val 20% cho early stopping, test 5000 mẫu mới (`data_seed = 100000 + seed`), không CV.
- **Metrics**: primary **AUROC**; secondary theo thứ tự (1) Brier, (2) log-loss, (3) balanced acc tại ngưỡng tối đa trên inner-val, (4) ECE 15 bin equal-mass, (5) interaction recovery AP + recall@|E| trên thang logit (`fanova_mc`, n_mc ≥ 500) vs `gt.edges_superset`, (6) sample-efficiency (synthetic n ∈ {50,…,1600}; thật n ∈ {50, 100, 200, full}, 3 subsample seed/fold — B8), (7) chi phí.
- **T-INT**: topology khớp từ oracle `gt.edges_*` hoặc đồ thị học trong inner CV (báo cáo riêng); không khớp = cùng số cạnh ngẫu nhiên; reachable-term audit (B7) bắt buộc; đối chứng cùng **bậc** (GBM/JOINT cho hyperedge); recovery trên input gốc.
- **Thống kê**: NB corrected t (var × (1/J + n_test/n_train), df J−1), CI95 + CI90 (TOST); qua dataset Wilcoxon (không claim khi < 6 dataset); synthetic: seed là đơn vị, paired t + bootstrap 10 000; ≥ 10 seed cho claim, 20 seed confirmatory.
- **Margin**: δ_S = **0.01** (synthetic; α SESOI, β TOST); δ_R = **0.02** (thực; nới từ 0.01 vì CI ≈ ±0.02–0.05 ở n 150–800); ΔAP TOST **0.05**, SESOI α **0.10**; sample-efficiency ≤ 1/1.5. Margin ±0.05 của P2 = thăm dò.
- **Holm**: mỗi hypothesis × vùng dữ liệu = một họ; contrast vs bar tốt nhất mỗi lớp baseline (B9); báo cáo p thô + p_Holm.
- **Baseline bắt buộc B1–B12**: B1 FourierLink bậc 14 (tune L2) + bản ràng buộc parity; B2 cùng latent KAN → head cổ điển; B3 LR, KRR/RBF-SVM, HGB, EBM; B4 GA2M/EBM giới hạn trên cặp entangler + JOINT/GBM cho hyperedge; B5 Fourier surrogate trên support reachable, RFF cùng tham số; B6 PQC separable, topology ngẫu nhiên cùng số cạnh, all-to-all, theo tương quan input; B7 reachable-term audit; B8 n-sweep; B9 seed ghép cặp + Holm + bootstrap vs bar tốt nhất; B10 cùng representation khi so encoding; B11 sàng lọc tương tác trước khi chạy lượng tử trên dữ liệu thật; B12 entanglement của mạch đã train (mô tả). Thiếu baseline ⇒ không nêu claim.
- **Seed**: outer 2026; inner 2026 + fold; synthetic exploratory 0–9 (A3: dùng cho G2; 5–9 là replication held-out của E040), confirmatory **1000–1019**; DS-18 subsample seed 2026 + fold_id.
- **Gate khoá §6**: α/β/γ như F.4; G3: kiến trúc, siêu tham số, ngân sách, danh sách so sánh confirmatory ghi addendum trước khi mở confirmatory; Screening P8: loại ứng viên thua baseline mạnh nhất > δ_R trên ≥ 2/3 dataset development mà không có lợi thế phụ.
- **Addendum**:
  | ID | Ngày / Decision | Nội dung | sha256 file sau addendum |
  |---|---|---|---|
  | v1.0 | 2026-12-09 / D-027 | bản gốc | `66a10cfe9dc526a866ac98be0f4e82d8ffe8181f37ff414a9233a2f67c85674a` |
  | A1 | 2026-12-09 / D-028 (người dùng) | chỉ dataset uy tín; loại DS-03/05/07/09/11/12/13/15; phân vùng tạm | không ghi riêng trong Decision Log |
  | A2 | 2026-12-09 / D-029 | phân vùng cuối (G.4); DS-16 là vùng confirmatory pre-register riêng; DS-20 dự trữ; DS-18 subsample 2000 | `218ee6b3b7938d655e78adea6adcd5751b5dfec9a053390a4b7ad00bcf7e2004` |
  | A3 | 2026-12-09 / D-030 | seed G2 = 0–9 (1000–1019 khoá tới G3); tuning Stage II thăm dò ≥ 3 cấu hình bằng nhau (development/confirmatory giữ 20) | `969bcbba1c62ee6768e12a893511455f31ad30a2de8814b018fb0534a59e3fe9` |
  | A4 | 2026-12-09 / D-032 | E044: 6 cấu hình/arm (PQC 6 head_lr; Fourier head_lr {1e−3,1e−2,1e−1} × λ {1e−2, 1}), dải hiệu chỉnh trên inner-val repeat 0/fold 0; Holm theo vùng; NB với n_train = n subsample (bảo thủ) chính; `fourier_parity` chỉ đo tham số hoá; arm H-P02 chỉ khi trigger | `9eb67526e9c6f22c1b99ab14ebe23fbf07fc066be1f9f1a23b7ef0af242fed49` (**= sha256 hiện tại của file**, kiểm bởi phụ lục) |
  Addendum dự kiến A5 tại G3 (kiến trúc khoá + so sánh confirmatory).

### H.2 Chiến lược A–E, S, S′ và trigger
| ID | Tên / triết lý | Điểm uniform (24 tiêu chí) | Dirichlet V3.1 / V3.2 | Vai trò cuối |
|---|---|---|---|---|
| A | Method-driven (IQ-KAN: KAN main + PQC residual, topology từ đồ thị) | 2.63 | 0.1% / 0.03% | loại làm chủ đạo; giữ cho Stage III |
| B | Discovery-driven (cơ chế, lớp hàm, spectral bias) | 3.50 | 38.5% / 22.1% | lõi Stage II |
| C | Hybrid adaptive (portfolio 7 track) | 3.42 | 20.4% / 17.4% | chỉ cơ chế phân bổ |
| D | Evidence/falsification-first (tái lập, protocol, benchmark) | 3.42 | 35.6% / **59.1%** | Stage I bắt buộc |
| E | Theory-first (spectral/functional, light-cone) | 3.21 | 5.4% / 1.3% | track T-THEORY |
| S | Evidence-gated Discovery-to-Method: D → (B+E, phân bổ C) → A; 4 Stage, cây α/β/γ; tracks T-MECH 40% / T-INT 40% / T-THEORY 20% | 4.21* (thiên vị cấu trúc) | — | duyệt D-009 |
| S′ | S + parallel portfolio (orchestrator, thăm dò Stage II sớm, multi-fidelity, ≤ 3 agent, ngân sách slot ≥ 70/≤ 15/≤ 15%) | 4.31 (29 tiêu chí) | 99.8% (tầm thường theo cấu trúc) | **hiện hành** (D-014) |
Trigger (`RESEARCH_STRATEGY_SELECTION.md` §4) — trạng thái cập nhật bởi phụ lục:
| Trigger | Điều kiện | Trạng thái |
|---|---|---|
| T1 | Sau P3, câu hỏi lõi đã được trả lời đủ → mở lại so sánh | **Không kích hoạt** (G1, N1 đạt; F-008 chỉ thu hẹp RQ\*) |
| T2 | Tại G1, < 2 dataset y sinh có tín hiệu tương tác → hạ T-INT, liver là case study | **Kích hoạt** (G1, E020) |
| T3 | Tại G2 kịch bản theo tiêu chí; nếu γ → rút gọn Stage III, sang P11 | G2 = β ⇒ không rút gọn; **có thể kích hoạt** nếu D-036 chọn γ |
| T4 | Người dùng đổi mục tiêu/ngân sách hoặc quyết định PF-03 | Người dùng đã quyết PF-03 (D-010/D-024) và dataset uy tín (D-028) — xử lý bằng addendum, không mở lại so sánh chiến lược |
| T5 (V3.2) | < 2 tài khoản Kaggle dùng được kéo dài | **Không** (16 tài khoản, D-023) |

### H.3 Risk register R-01..R-16 (`docs/RESEARCH_RISK_REGISTER.md`; trạng thái = cập nhật bởi phụ lục)
| ID | Rủi ro (P×I) | Giảm thiểu (gốc) | Trạng thái hiện tại |
|---|---|---|---|
| R-01 | 18 dòng không tiêu chí (H×H) | hỏi Q-01, chạy 2 nhánh, mặc định dữ liệu đầy đủ | **Đã xảy ra → xử lý**: nguồn tìm ra (F-007); người dùng chọn drop18 chính (D-024, khác giảm thiểu gốc), keep-all sensitivity cuối |
| R-02 | Không tái lập (M×M) | pinned env, seed | **Đóng**: E010 khớp bit-level (F-005), E901 chéo backend |
| R-03 | Novelty (H×H) | P3.4, định vị giao điểm | **Hiện hữu một phần**: Prop-1 đã biết, Conj-2/RQ\* đã biết một phần (F-008); novelty Pauli-path của Thm T/T\* còn phải kiểm |
| R-04 | Quantum không lợi ích (H×M) | cây α/β/γ | **Đã xảy ra**: G2 = β; P8 vòng 1 không ứng viên (F-011..F-015) |
| R-05 | Dữ liệu ít tương tác (M×H) | dataset giàu tương tác; tabular tổng quát | **Đã xảy ra**: T2; development gần cộng tính (F-015); chưa thêm dataset giàu tương tác (DS-06 hoãn) |
| R-06 | Synthetic thiên vị (M×H) | adversarial tasks, thiết kế trước | Kiểm soát: 13 family gồm control cộng tính; kết quả âm cho PQC; vẫn là family tự thiết kế (G2 Skeptic) |
| R-07 | Overfit/test reuse (M×H) | nested CV, confirmatory khoá | Kiểm soát: confirmatory chưa chạm; contamination E020 trên DS-04/DS-14 đã công bố |
| R-08 | Chi phí simulator (M×M) | m ≤ 10–12 | Chưa thành vấn đề (đã chạy E040–E047); không còn nhánh α |
| R-09 | Chứng minh sai (M×H) | kiểm số, review | Kiểm soát: review adversarial (D-031) + người đọc thứ hai (D-033); chiều ngược P2 refuted khi không có W₀; giả định "uniform measure", "with W₀" phải nêu |
| R-10 | Citation sai (M×H) | `[UNVERIFIED]` | Còn mở: một số `[UNVERIFIED]` (WDBC DOI, Pima license, SUPPORT2 license…); paper KQML trích DOI không tồn tại (F-007) |
| R-11 | Xung đột paper ACIVS (M×M) | Q-05, disclosure | Mở (P13.4) |
| R-12 | Phân tán track (M×H) | RQ\* cố định, ≤ 3 track | Kiểm soát: G2 đã quyết |
| R-13 | Mất tri thức khi đổi agent (M×M) | KB trong repo | Kiểm soát: `handoff/README_CHUYEN_GIAO.md` |
| R-14 | Container thu hồi (M×M) | commit/push | Kiểm soát |
| R-15 | Venue biomedical cần external validation (M×M) | chọn venue phù hợp | Mở; tăng liên quan nếu γ |
| R-16 | License dữ liệu (L×M) | kiểm license, chỉ manifest | Phần lớn xác minh (UCI CC BY 4.0, CRAN GPL/LGPL); dataset license chưa rõ đã bị loại/hoãn |

### H.4 Master Plan v0.2 (`docs/RESEARCH_MASTER_PLAN.md`) — Phase, completion, gate, trạng thái
Contribution theo kịch bản: α phương pháp interaction-structured hybrid KAN–PQC; β lý thuyết dequantization + phương pháp quantum-inspired cổ điển; γ benchmark + protocol + negative results + insight. Trạng thái lấy từ `RESEARCH_STATE.md` (§5 của Master Plan **cũ**, dừng ở G1).
| Phase | Nội dung | Completion criteria | Gate | Trạng thái |
|---|---|---|---|---|
| P0 | Init (repo, env, KB) | env cài được + import OK + checksum | — | ✅ (P0.4.2 lockfile chưa) |
| P1 | Deep audit (8 output, P1.1–P1.5) | mỗi PF verified/unverified; Opportunity Map ≥ 10 RQ | input G1 | ◐ sơ bộ (P1.2/PF-05, P1.3, P1.4 `reviewers/R0` chưa đầy đủ) |
| P2 | Reproduction & re-baseline (P2.1–P2.5) | bảng gốc vs tái lập; sensitivity; baseline CI | F1, F2 | ✅ (E010–E013; lưới P2.2 thu gọn theo D-024) |
| P3 | Literature & novelty (P3.1–P3.6) | ≥ 40 công trình; ≥ 10 đọc toàn văn; novelty verdict | N1 | ✅ phần lõi (12 deep reads) |
| P4 | Datasets, protocol, synthetic (P4.1–P4.6) | ≥ 4 dataset (≥ 2 liver); generator kiểm thử; protocol hash | F3, F4 | ✅ |
| G1 | Foundation | F1–F4, N1, U1 | — | ✅ (D-027) |
| P5 | Q → Idea → Hypothesis | ≥ 15 RQ; 50–100 ý tưởng → ≤ 10 direction; ≥ 20 hypothesis, ≥ 6 cấp cơ chế | — | ✅ vòng 1 (25 RQ, 53 ý tưởng, 9 CD, 24 H-P) |
| P6 | Mechanism probing & theory (T-MECH, T-INT, T-THEORY) | mỗi hypothesis ưu tiên có ≥ 1 thí nghiệm phân biệt; proposition có trạng thái + novelty | — | ✅ |
| P7 | Iterative discovery (≤ 3 thí nghiệm/iteration) | đạt tiêu chí G2 hoặc hết ngân sách Stage II | — | ✅ (E040–E047) |
| G2 | Scenario α/β/γ | PREREG §6 | — | ✅ β (D-034) |
| P8 | Method design & screening | ≤ 3 phương pháp qua screening + ablation sơ bộ | — | vòng 1 ✅: 0 qua (D-035); vòng 2 / γ ⏸ |
| P9 | Mechanistic understanding của phương pháp | mechanism report, verified claims | — | ⏸ |
| P10 | Consolidation & protocol lock | final method, code sạch, tests, confirmatory protocol hash | — | ⏸ |
| G3 | Method lock | spec + code + config hash + protocol + kế hoạch báo cáo âm | — | ⏸ (confirmatory khoá) |
| P11 | Confirmatory benchmark | kết quả + thống kê + ablation + robustness + reproducibility package | — | ⏸ (γ có thể vào thẳng từ G2) |
| P12 | Claims & adversarial review (P12.1–P12.3) | claim–evidence matrix; reviewer reports; không weakness critical | — | ⏸ |
| P13 | Paper & submission (P13.1–P13.5) | manuscript, journal selection, package | — | ⏸ |
| G4 | Submission readiness | checklist Quality Criteria §7 | — | ⏸ |

### H.5 Method registry (`methods/METHOD_REGISTRY.md` + `methods/P8_METHOD_PORTFOLIO.md`)
| ID | Phương pháp | Trạng thái (registry gốc → cập nhật bởi phụ lục) |
|---|---|---|
| M-orig | KQML-Liver: IterativeImputer → StandardScaler → PCA(7)‖FA(7)‖LDA(1) → x·cos x·0.502π → KAN[15,16,8,1] (grid 7, k 3) → PQC 1q (QAOAEmbedding 13 + BasicEntangler 2) → Linear → sigmoid; ENS (β 0.99, γ 4.5) × Focal (α 0.3, γ 1); Adam 1e-3, batch 32, 223 epoch | "chưa tái lập" → **đã tái lập chính xác** (E010, `src/kqml/`) |
| M-orig-deq | PQC → trig-poly link bậc 14 | "Idea only" → **đã chạy** (C01, E044 FourierLink full/parity/MAP): ≈ PQC |
| M-α1 | KAN main + PQC residual, entanglement theo đồ thị | **bỏ** (G2) |
| M-α2 | Quantum variational edge functions trong KAN | **bỏ** (G2) |
| M-β1 → LCAM | logit = b + Σ a_iᵀφ_K(u_i) + Σ_{g∈E_k∪T(E_k)} c_gᵀ⊗φ_K(u_j); E_k = k cặp FAST trên train, T = tam giác (light cone bán kính 1); logistic L2; 20 cấu hình k ∈ {0,2,4,8,12} × K ∈ {1,2} × C ∈ {0.003…1} | **không qua** vòng 1 (non-inferior 3/4, không lợi thế phụ) |
| M-β2 → AFLR | additive Fourier + Σ_{i<j} Σ_r (p_{ijr}ᵀφ_K(u_i))(q_{ijr}ᵀφ_K(u_j)), group lasso λ_g + L2 λ₂; Adam lr 0.03, ≤ 400 epoch, patience 30; 20 cấu hình K × R ∈ {1,2} × λ_g × λ₂ | **không qua** vòng 1 (non-inferior 1/4) |
| Ứng viên vòng 2 (chưa chạy, đề xuất) | LCAM-bag; LCAM bậc 3; LCAM không class-balanced | xem README_CHUYEN_GIAO §8 |
Quy tắc sàng lọc P8 (portfolio §5): loại nếu Δ < −0.02 (ước lượng điểm) trên ≥ 3/4 development và không lợi thế phụ; non-inferior nếu cận dưới CI90 > −0.02; lợi thế phụ (a) Brier/ECE15 CI95 loại 0 (Holm 16 phép), (b) synthetic AUROC hơn EBM ≥ 0.01, p_Holm < 0.05, (c) recovery AP AFLR > LCAM; qua = không loại + non-inferior ≥ 2/4 + lợi thế phụ; ≤ 3 phương pháp.

### H.6 Synthetic suite (`benchmarks/synthetic/`, spec đầy đủ `benchmarks/BENCHMARK_SPECIFICATION.md`)
Generator: f = Σ main + Σ pair + Σ triple với hàm cơ sở mean 0 / var 1 chính xác dưới U[−1,1] (pool linear, poly, low, smooth, high (cos kπx, k = 3..6), monotone, step, sign, abs, mixed); variance share chính xác; logistic link. `DEFAULT_SPEC`: n 1000, n_active 8, signal_scale 2.0, prevalence None, correlation none, noise 0, missing none, **permute=True** (hoán vị cột theo seed), n_ref 100 000. Task tái lập từ (family, seed, overrides); mẫu lồng tiền tố theo n. Ground truth trên link scale: `edges_superset`, `edges_pure`, `hyperedges`, `pair_strength`, `shares`. Metrics: `fanova_mc`, `h_statistic`, `mixed_partial_fd`, `ebm_pair_importance`, `edge_recovery`, `triple_recovery`, `share_error`. 80 unit test.

| # | Family | Định nghĩa / tham số chính | Kỳ vọng có lợi cho |
|---|---|---|---|
| 1 | additive_linear | 6 active + 2 irrelevant, main linear, share main 1.0, không tương tác | LR (Bayes-optimal) |
| 2 | additive_smooth | 8 + 2, main smooth, share 1.0; đo cạnh dương tính giả | EBM/GAM additive |
| 3 | pairwise_sparse_low | 6 + 4, 3 cặp rời, pair low-freq, share 0.4/0.6 | GA2M/EBM pairwise |
| 4 | pairwise_sparse_high | như 3, pair high-freq (k = 3..6) — spectral bias | Fourier/RFF/cây |
| 5 | chain | 8 + 2, chuỗi 7 cạnh, pair monotone, 0.4/0.6 | topology chain |
| 6 | star | 7 + 3, hub + 6 lá, pair monotone, 0.4/0.6 | topology hub |
| 7 | xor_pairwise | 4 + 4, 2 cặp XOR sign·sign, không main, signal_scale 3.0 | mọi mô hình có cặp |
| 8 | parity3 | 3 + 5, sign·sign·sign, chỉ bậc 3, signal_scale 3.0 | cây/MLP/mạch light-cone ≥ 3 (không pairwise-only) |
| 9 | dense_weak | 8 + 4, 28 cặp mỗi cặp ~1%, share 0.7/0.3 | additive (AUROC); low-rank dày (recovery) |
| 10 | correlated_pairwise | như 3 + tương quan 0.7 trong cặp, prevalence 0.5 | không rõ (identifiability) |
| 11 | irrelevant_heavy | 6 relevant (3 cặp) trong 40 feature, 30 irrelevant + 4 redundant (ρ 0.9) | mô hình thưa (L1, cây, EBM) |
| 12 | small_n_pairwise | n=100, 4 + 2, 2 cặp mạnh, share 0.3/0.7 | low-variance; inductive bias |
| 13 | mixed_messy | 7 + 3, 3 cặp + 1 bộ ba [0,1,6], share 0.5/0.35/0.15, prevalence 0.3, label flip 5%, MAR 10%, equicorr 0.2 | GBDT/EBM robust |
Lưu ý dùng: topology khớp phải dựng từ `gt.edges_*` hoặc đồ thị học trên train; GT interventional (xem `joint_diagnostics` cho correlated_pairwise); classifier phải đo trên logit. E045 (và E050, "7 family của E045") dùng 7 family: chain, star, xor_pairwise, parity3, pairwise_sparse_low, small_n_pairwise, mixed_messy (kiểm từ tên file `experiments/E045_learned_topology_nsweep/runs/`).

### H.7 Tiêu chí chất lượng Q1 (`docs/RESEARCH_QUALITY_CRITERIA.md`)
1. **Integrity**: không giả kết quả/citation/theorem/dataset; `[UNVERIFIED]`; báo cáo negative results; không dùng test/confirmatory để tối ưu; chia theo bệnh nhân khi nhiều bản ghi; preprocessing/feature selection trong train fold; không oversample trước split; kiểm missingness; nested CV; TRIPOD+AI khi claim lâm sàng; mọi thay đổi dữ liệu có tiêu chí viết trước (bài học PF-03).
2. **RQ**: quan trọng, gap thật, trả lời được, có giá trị bất kể chiều kết quả.
3. **Hypothesis**: cấp cơ chế, có giả thuyết cạnh tranh, tiêu chí định lượng trước khi chạy, nêu confounder.
4. **Evaluation**: predictive (AUROC primary, AUPRC, bal.acc, sens/spec, MCC, log-loss); reliability (Brier, ECE, reliability plot, selective risk); interpretability (faithfulness, stability, interaction recovery, reconstruction error); generalization (cross-dataset, worst-group, learning curve); efficiency (params, time, memory, qubits, depth, gates, circuit evals/shots); clinical chỉ khi claim lâm sàng. Primary khoá tại G1.
5. **Fair comparison**: cùng fold, không leakage, ngân sách tuning tương đương, ≥ 10 seed, CI95, effect size, chi phí; quantum vs classical cùng số tham số, cùng tập tần số, cùng budget.
6. **Statistics**: exploratory ≠ confirmatory; Holm; corrected resampled t; Wilcoxon + Holm qua dataset; TOST; power analysis thô trước confirmatory.
7. **Contribution & G4**: 17 câu hỏi (claim–evidence matrix); chạy lại từ fresh env; data availability; citation xác minh; limitations; overlap ACIVS; không weakness critical.
8. **Theory**: phân biệt proved / trực giác / conjecture / bằng chứng số; kiểm số, tìm counterexample, kiểm prior art.

---

### Mâu thuẫn / điểm lệch phát hiện khi viết phụ lục
1. `docs/RESEARCH_MASTER_PLAN.md` §5 dừng ở G1 (P2.5 "☐", P2.2–P2.4 "đang chạy") — mâu thuẫn `RESEARCH_STATE.md` (P2 ✅ … P8 vòng 1 ✅). Ưu tiên RESEARCH_STATE.
2. `methods/METHOD_REGISTRY.md` cũ: M-orig "chưa tái lập" (thực tế E010 khớp), M-orig-deq "Idea only" (đã chạy C01/E044), không có LCAM/AFLR, M-α1/α2 chưa ghi "bỏ".
3. `reports/compute_utilization.md` chỉ phản ánh P2 (2026-12-09T12:23Z); registry thực có 748 run Kaggle / 16 tài khoản / ≈124 unit-h.
4. `docs/RESEARCH_DECISION_GATES.md`: screening P8 ghi "≥ 2/3 **exploratory** datasets", α(iii) margin 0.01, β TOST 0.01 — PREREG §6/§4.3 (thắng) ghi **development**, δ_R 0.02.
5. PREREG §0 và §2 (v1.0) vẫn ghi DS-13 confirmatory, DS-15 exploratory, DS-03/09/12 development — đã bị A1/A2 thay thế nhưng văn bản §0/§2 không sửa (đúng quy tắc addendum, dễ gây nhầm).
6. `datasets/PARTITION_PROPOSAL.md` vẫn mang tiêu đề "ĐỀ XUẤT, CHƯA QUYẾT ĐỊNH" và phân vùng cũ; đã bị D-026 rồi A2 thay thế.
7. BV report §3 xếp C10 vào nhóm "CI rộng, chưa kết luận tương đương" nhưng bảng `paired_same_state_vs_C00.md` và BV §5 ghi C10 best_val đạt TOST ±0.05.
8. Q-05: `RESEARCH_STRATEGY_SELECTION.md` §5 định nghĩa Q-05 = quan hệ với paper ACIVS; DECISION_LOG D-013 dùng Q-05 = "chạy nhiều cấu hình mạch". Quan hệ ACIVS (R-11, P13.4) chưa có quyết định.
9. `docs/RESEARCH_STRATEGY_EVOLUTION.md` không có mục review tại G1/G2 dù quy tắc yêu cầu xem lại chiến lược ở mỗi gate.
10. `RESEARCH_STATE.md` "Phương pháp tốt nhất hiện tại" còn ghi SVM 0.775 "(drop18, partial)" và LR 0.750 — cũ so với BV report (E013 đã đủ).
11. DS-04/DS-14 dùng quy tắc mốc "≤ 15%, mốc tròn" (audit P4.1) còn DS-16..20 dùng "5 năm, ≤ 20%" (review) — hai quy tắc khác nhau, đều khai báo trước, nên nêu trong paper.
12. A1 không có sha256 riêng trong Decision Log (chỉ A2–A4 có).

Nguồn đã đọc: `handoff/README_CHUYEN_GIAO.md`; `findings/FINDINGS_REGISTRY.md`; `RESEARCH_STATE.md`; `docs/DECISION_LOG.md` (D-011..D-035); `reports/PRELIMINARY_AUDIT.md`; `reports/BASELINE_VERIFICATION_REPORT.md`; `reports/p2/tables.md`; `reports/p2/paired_same_state_vs_C00.md`; `reports/G1_GATE_REVIEW.md`; `reports/G2_GATE_REVIEW.md`; `reports/PROJECT_INITIALIZATION_REPORT.md`; `reports/compute_utilization.md`; `experiments/job_registry.jsonl` (tổng hợp chỉ đọc); `datasets/DATASET_AUDIT_REPORT.md`; `datasets/REPUTABLE_DATASET_REVIEW.md`; `datasets/PARTITION_PROPOSAL.md`; `datasets/DATASET_REGISTRY.md`; `datasets/loaders.py` (docstring, danh sách hàm, `DESCRIPTIVE_ONLY`); `experiments/E020_interaction_screening/README.md`; `docs/PREREGISTRATION.md` (+ sha256 hiện tại); `docs/RESEARCH_DECISION_GATES.md`; `docs/RESEARCH_STRATEGY_SELECTION.md`; `docs/RESEARCH_STRATEGY_COMPARISON.md`; `docs/RESEARCH_STRATEGY_EVOLUTION.md`; `docs/strategies/STRATEGY_{A,B,C,D,E,S_STAGED_SYNTHESIS,S_PRIME_PARALLEL}.md` (phần đầu/§3–§9 của S); `docs/RESEARCH_RISK_REGISTER.md`; `docs/RESEARCH_QUALITY_CRITERIA.md`; `docs/RESEARCH_MASTER_PLAN.md`; `methods/METHOD_REGISTRY.md`; `methods/P8_METHOD_PORTFOLIO.md` (§2–§5); `benchmarks/synthetic/README.md`; `benchmarks/synthetic/families.py`; `benchmarks/synthetic/generator.py` (`DEFAULT_SPEC`). Không đọc riêng từng `data/external/*/SOURCE.md` (thông tin nguồn lấy qua audit report/review/registry).

## M. Mâu thuẫn giữa các tài liệu (phát hiện khi rà soát 2026-12-10) và cách xử lý

| # | Mâu thuẫn | Xử lý |
|---|---|---|
| 1 | F-009 ghi "chứng minh giải tích chưa viết"; thực tế proved (F9.1–F9.3) + F9.4 proved computer-assisted (số hữu tỉ chính xác) | **đã sửa** (ghi cập nhật vào `findings/FINDINGS_REGISTRY.md`, `theory/PROOF_F009_parity.md`) |
| 2 | F-006 ghi "chờ E012 C03/C04"; E012 đã đo: C03 +0.001 [−0.004, +0.006] | **đã sửa** (FINDINGS_REGISTRY) |
| 3 | `theory/CONJ2_MULTILAYER.md` §0 vẫn ghi Conj T\*, tính chặt cone symplectic, chiều ngược P2 là conjecture, thiếu nhãn "độ đo đều"/"có W₀" | **đã thêm** khối cập nhật trạng thái phía trên §0 (bảng gốc giữ để truy vết) |
| 4 | Review §3 hệ quả (i) phát biểu P2 "⇔" kể cả khi bỏ W₀ — người đọc thứ hai bác bỏ (709/1378 cặp) | ghi trong CONJ2 + mục D; review giữ nguyên (lịch sử) |
| 5 | "401/401", "183/183" trong CONJ2 được gọi là bằng chứng số — thực chất là đối chiếu hai tiêu chuẩn tổ hợp | ghi trong khối cập nhật CONJ2 + mục D |
| 6 | `literature/NOVELTY_CHECK_THEORY_2026-12-09.md` viết trước người đọc thứ hai (khuyên chỉ phát biểu T\* cho S ≠ ∅ vì ngoại lệ reflection c₀ ≡ 0 của L-036) | để mở: câu hỏi lý thuyết mục D.3 (kiểm mạch ngoại lệ có vi phạm A1–A6 không) |
| 7 | THEORY_NOTES gắn Prop-1 "numerically supported" trong khi F-001/NOVELTY_CHECK coi là đã biết/kiểm chứng | ghi nhận; không đổi (Prop-1 là kết quả đã biết từ L-004, chứng minh chuẩn chưa viết lại) |
| 8 | Review / người đọc thứ hai gắn Nemkov et al. `[UNVERIFIED]` nhưng registry đã có L-098 verified | ghi nhận: `[UNVERIFIED]` chỉ còn áp dụng cho câu hỏi thứ tự ưu tiên (priority) |
| 9 | LITERATURE_REGISTRY: dòng thống kê "chưa đạt ≥ 10 deep read" mâu thuẫn với 12 deep read thực tế | **đã sửa** (ghi cập nhật) |
| 10 | Handoff §11.3 / RESEARCH_STATE ghi "kiểm novelty Pauli-path" như chưa làm; thực ra đã làm một phần | **đã sửa** (nêu phần còn mở) |
| 11 | E044: registry ghi \|Δ\| ≤ 0.046, F-014 ghi ≤ 0.052 | **đã sửa**: 0.046 với FourierLink đầy đủ; 0.052 tính cả parity/MAP |
| 12 | RQ_REGISTRY, IDEA_BANK, NOVELTY_MATRIX, PRIORITY (2026-12-09) lỗi thời: RQ-13..17 "open", RQ-02 "chưa review", I-35 "T\* chưa chứng minh", phân vùng dữ liệu cũ | **đã thêm** banner lỗi thời ở đầu mỗi file; trạng thái cập nhật ở mục A–C phụ lục này |
| 13 | Scratch parity3: RQ_REGISTRY gán "+0.028, 4/5 seed dương" cho twin 3 feature; IDEA_BANK gán "4/5" cho twin đầy đủ (khớp output: +0.004, +0.025, +0.025, +0.016, −0.051) | ghi nhận; con số 4/5 của twin 3 feature không kiểm được từ scratch — không dùng làm bằng chứng (scratch không phải thí nghiệm đăng ký) |
| 14 | I-29 (LCAM) trong IDEA_BANK rộng hơn bản đã chạy ở E050 (logistic Fourier + FAST + tam giác) | ghi nhận: "không qua" chỉ áp dụng cho hiện thực E050; biến thể h_j boosting/tensor là ứng viên vòng 2 |
| 15 | Handoff §3 tóm tắt E050 "EBM > cả hai trên synthetic n ≥ 400" rộng hơn chi tiết | **đã sửa** (chain/star/xor; parity3 chỉ HGB) |
| 16 | `RESEARCH_MASTER_PLAN.md` §5 dừng ở G1 (P2.5 "☐") | **đã sửa** (bảng 5.0 cập nhật; bảng v0.2 giữ làm lịch sử) |
| 17 | `methods/METHOD_REGISTRY.md` lỗi thời (M-orig "chưa tái lập", không có LCAM/AFLR) | **đã sửa** |
| 18 | `reports/compute_utilization.md` chỉ phản ánh P2 | **đã thêm** ghi chú tổng mới (748 run Kaggle, 2468 unit, ≈ 124 unit-giờ, 16 tài khoản; local 21 run) |
| 19 | `RESEARCH_DECISION_GATES.md` ghi screening P8 "≥ 2/3 exploratory", margin 0.01; PREREG (ưu tiên cao hơn) ghi development, δ_R 0.02 | **đã sửa** (ghi rõ quy tắc đã thay) |
| 20 | PREREG v1.0 §0/§2 vẫn ghi DS-13 confirmatory, DS-15 exploratory (đã thay bởi A1/A2) | **không sửa** (file đóng băng; addendum A1/A2 là văn bản có hiệu lực) — phiên sau nhớ đọc addendum |
| 21 | `datasets/PARTITION_PROPOSAL.md` nhãn "đề xuất", nội dung lỗi thời | **đã thêm** banner lỗi thời |
| 22 | BV report §3 xếp C10 vào nhóm "CI rộng" nhưng bảng paired và §5 ghi C10 đạt TOST ±0.05 | ghi nhận; số liệu đúng là C10 đạt TOST ±0.05 (bảng paired) |
| 23 | Q-05 hai nghĩa: quan hệ với paper ACIVS (Strategy Selection) vs chạy nhiều cấu hình mạch (D-013) | **mở**: quan hệ với paper ACIVS 2026 (overlap, disclosure) chưa có quyết định — cần hỏi người dùng trước P13 (R-11) |
| 24 | `RESEARCH_STRATEGY_EVOLUTION.md` thiếu mục review tại G1/G2 | **đã thêm** (review G1, G2, sau P8 vòng 1) |
| 25 | "Phương pháp tốt nhất hiện tại" trong RESEARCH_STATE ghi số cũ | **đã sửa** |
| 26 | Hai quy tắc chọn mốc survival: DS-04/DS-14 "≤ 15%" vs DS-16..20 "5 năm, ≤ 20%" | ghi nhận; cả hai đã khai báo trước trong A1/A2 — nêu trong paper |
| 27 | A1 không có sha256 riêng trong Decision Log | ghi nhận (sha256 hiện tại của PREREG = sau A4 `9eb67526…`, không đổi sau A4) |
| 28 | NOVELTY_CHECK.md §1–§2 có hai lỗi mô tả (đổi cơ sở; Lemma 2 của L-037) | đã đính chính trước đó trong DEEP_READ_SYNTHESIS C1–C2 |

## N. Giới hạn và lệch protocol của từng thí nghiệm (gom từ README từng thư mục — cần nêu khi viết paper)

| ID | Giới hạn / lệch |
|---|---|
| E000 | Baseline chưa tuning, chưa nested; "độ khó" OOF dựa trên một mô hình (LR) — đã kiểm lại ở P2 với nhiều mô hình |
| E001 | Kiểm với tham số ngẫu nhiên (không có checkpoint gốc); kết luận cấu trúc không phụ thuộc tham số |
| E014 (nhánh `main`) | Một dataset; ngưỡng Youden val; Spearman trên fold không độc lập (chỉ mô tả) |
| E020 | EBM outer_bags 8 (không phải 14), siêu tham số cố định (không tuning); 15 fold (DS-07/DS-10 chỉ 5); không permutation test; H² không có null; imputation không indicator (cố ý); "additive-consistent" ≠ chứng minh không có tương tác |
| E030 | Lưới nhỏ (m ≤ 5, L ≤ 3, Z₀, encoding RX, một kiểu Rot) — chỉ numerical support (sau đó được chứng minh ở theory/) |
| E040 | Một kiến trúc PQC (L = 2), không tune; 5 seed; n ∈ {200, 1000}; edges oracle; p không hiệu chỉnh; parity3 confound bậc (giải quyết ở E041/E043) |
| E041 | hgb_matched dùng oracle feature như pqc_matched; lợi thế PQC ở parity3 n=200 biến mất ở n=1000 |
| E043 | Oracle structure; u = (π/2)x cố định (twin không học thang encoding); 5 seed cho so sánh ghép cặp; p không hiệu chỉnh |
| E044 (13 điểm, README §8) | (1) K = 6 cấu hình ≠ PREREG §3.1 (20) → addendum A4; (2) chi phí vượt dự kiến (~101–125 CPU-h); (3) họ Holm: hypothesis × dataset (chính) vs hypothesis × vùng (PREREG §4.4) — cả hai báo cáo, **phải chọn một cho claim**; (4) NB với n_train = n subsample rất bảo thủ ở n ≤ 100 (quyết định nhiều ô "không kết luận"), sensitivity n_pool; (5) missing indicator (> 5%) thêm — khác E020 (DS-18 creatinine 17%, DS-19 chol 7.5%), giống nhau mọi arm; (6) arm parity = cùng lớp hàm với FourierLink đầy đủ về tập hợp → contrast parity − full chỉ đo tham số hoá; (7) prior MAP từ phân phối init U[0,2π], không phải sau train; (8) kan_only 1 cấu hình (bất lợi cho nó ⇒ kết luận bảo thủ); (9) n = 50: inner-val ~10 dòng (DS-18 ~1 ca dương/fold) → chọn cấu hình nhiễu; (10) thay đổi code sau smoke không đổi số (kiểm trùng bit); (11) patience 20, max_epochs 223, head_lr, lưới λ hiệu chỉnh trên fold 0 / sub 0 của repeat 0 (DS-01, DS-08, DS-19; chỉ inner-val) — "nhìn trước dải siêu tham số", phải khai báo; (12) arm H-P02 chưa cài; (13) timing Kaggle chưa đo trước |
| E045 | Một bộ học đồ thị (FAST + chọn k theo twin); PQC 3 cấu hình (L ∈ {1,2,3}, lr 0.05); synthetic |
| E046 | Twin trên light cone của đồ thị học — cùng giới hạn bộ học đồ thị như E045 |
| E047 | Oracle hyperedge; một topology (star); PQC/CP/MLP 3 cấu hình, twin_full 16; highrank_k2 rank ≤ 3 (CP R=4 biểu diễn chính xác, không phải "rank cao" thật); t-test 5 seed cho cut rule (power thấp; claim G2-α cần ≥ 10 seed); PQC dừng sớm, năng lượng tương tác học được thấp ở k ≥ 4 (0.07–0.19 vs GT 0.69) ⇒ thua có thể do tối ưu hoá; PQC 141/191 tham số — cùng cỡ CP R=4 (85–145), nhỏ hơn twin đầy đủ chỉ khi K=2, k ≥ 4 (649/3145) |
| E050 | Một vòng thiết kế; LCAM hiện thực hẹp hơn I-29 (logistic Fourier + FAST + tam giác); LR class-balanced là "baseline mạnh nhất" nhưng hiệu chuẩn kém (ECE DS-08 0.215, DS-17 0.143) ⇒ so sánh Brier/ECE có thể thiên vị; EBM outer_bags 8; DS-18 train subsample ≤ 2000; 20 cấu hình/mô hình; synthetic t-test 10 seed; job EBM là đuôi dài (≈ 1 giờ chờ 3 job cuối) |

## O. Nhánh song song trên `main` (phát hiện khi rà soát lần 2) — **quan trọng cho Q-02**

- Nhánh remote hiện có: `claude/happy-thompson-819fjn` (nhánh này), `claude/stoic-thompson-a47ovf` (nhánh cũ — tổ tiên của nhánh này), `claude/jolly-franklin-3h0uyo` (nhánh của phiên song song — **trùng đúng `main`**, tip `980bbc5`), `main`.
- Lịch sử: nhánh nghiên cứu cũ `claude/stoic-thompson-a47ovf` đã được merge vào `main` lúc 2026-12-09 10:21 (commit `94e3b5b`). Sau đó **một phiên khác làm tiếp trên `main`** (2026-12-09 10:45–11:41, 16 commit, tới `980bbc5`), còn nhánh này (`claude/happy-thompson-819fjn`) đi tiếp từ `94e3b5b`. Hai nhánh **phân kỳ**: `main` có 16 commit không có ở đây; nhánh này có ~89 commit không có ở `main`. ⇒ Q-02 không phải "chưa merge gì": đã có merge sớm; phần sau phân kỳ.
- Nội dung chỉ có trên `main` (xem bằng `git show origin/main:<path>` hoặc `git log 94e3b5b..origin/main`):
  - **E014 link-degree ladder** (`experiments/E014_link_degree_ladder/`, `reports/p2/e014_tables.md`): kết quả đã đưa vào nhánh này thành **F-016** (bảng trong FINDINGS_REGISTRY).
  - Orchestrator khác (`tools/experiment_orchestrator/`: executors, spec, store, validate, tests với fake Kaggle CLI) — nhánh này dùng `scripts/orchestration/orch.py`.
  - `src/kqml/datasets_ext.py`, `src/kqml/synthetic.py`, `tests/test_synthetic.py` (suite synthetic phiên bản `main`, "Bayes-AUROC calibration") — nhánh này dùng `benchmarks/synthetic/`.
  - `reports/p2/` bản `main` (bvr_tables, paired CSV, summary_long) — số liệu P2 cùng nguồn E011–E013.
  - `AGENTS.md` trên `main` đã **bỏ** quy tắc credential/tài khoản Kaggle ("user request", commit `e95f4b7`); nhánh này vẫn giữ quy tắc token (D-017/D-023).
- **Trùng/xung đột ID** (cùng số, khác nghĩa) nếu merge:

| ID | `main` | nhánh này |
|---|---|---|
| F-010 | KQML kém LR rõ rệt; checkpoint quan trọng hơn kiến trúc | mọi thành phần lượng tử bỏ được; kém LR/SVM/EBM (bao trùm F-010 + F-011 của `main`) |
| F-011 | Fourier14 ≈ PQC; bỏ PQC ≈; 2–3 qubit ≈ 1 qubit | topology khớp = lợi ích cấu trúc (synthetic) |
| F-012 | E014: overfit do link tuần hoàn | không lợi thế sample efficiency (E045) → E014 = **F-016** ở đây |
| D-015..D-019 | V3.2 adoption, Master Plan v0.2 đề xuất, không dùng token nhiều tài khoản, P2 local, Q-07 đề xuất keep18 | orchestrator, pin Kaggle, pool tài khoản, ≤ 3 agent, Q-07 |
| D-017a | **giữ** chính sách 1 tài khoản dù người dùng yêu cầu lại (lý do: gộp quota) | không có; thay bằng D-023 (người dùng xác nhận chủ 15 tài khoản là teammates đồng ý đóng góp compute) |
| E020 / E021 | E020 = dataset acquisition (8 UCI); E021 = interaction screening (chưa chạy) | E020 = interaction screening (đã chạy); E021 = synthetic oracle |
| NR-003/004 | PQC không cải thiện; dose-response bị bác bỏ | **đã đồng bộ cùng nghĩa** (NR-003, NR-004) |

- Khuyến nghị: **không merge thẳng**. Nếu người dùng muốn hợp nhất vào `main`: lấy nhánh này làm gốc (đầy đủ và mới hơn), đánh số lại các ID của `main` (F-010..F-012 → bảng trên; D-015..D-019, D-017a → D-0xx mới hoặc ghi "lịch sử nhánh main"), giữ E014 (không trùng), bỏ orchestrator/synthetic trùng chức năng hoặc lưu ở `history/`. Chính sách tài khoản: D-023 (người dùng quyết định sau) thay D-017a.

## P. Tài khoản Kaggle (alias, không có token)

16 alias, tất cả `authorized: true` (D-023), `max_slots` 5: anderson1202, dinhthinh, hieuho669, huuhien95, huyenco, loinguyentran, mucnokieu, mxuanquy, nguyenhoa99, nguynduylm, quynhle07, quynhtran35, synchan5704, yeshenhi, yuan1103, nhatlong (username `nhatlong1103`). Registry alias: `configs/kaggle_accounts.local.yaml` (gitignored; mẫu `configs/kaggle_accounts.example.yaml`). Token: người dùng cung cấp lại → `/root/.config/kqml/kaggle_tokens.env` (chmod 600, `KAGGLE_API_TOKEN__<ALIAS>=…`). Tiếp nhận: cài `env/requirements-orchestration.txt` → nạp token → `orch.py accounts` → `orch.py status`. Tài nguyên/giới hạn đã đo: `experiments/kaggle_resources.json`. Khuyến nghị (D-017, D-023): token đã dán trong chat ⇒ nên tạo lại.

## Q. Ghi chú repo khác
- `UPSTREAM_SNAPSHOT_STATUS.md` (commit đầu `fb876a9`) mô tả snapshot upstream "một phần" — **lỗi thời**: D-002 sau đó nhập đầy đủ công trình gốc vào `original/` (gồm PDF paper, 2 notebook, LICENSE từ git history), pin upstream `c49b57f…`.
- `assets/` chứa hình minh hoạ của repo gốc (`Fig2_...jpg`) và `temp.md` (1 dòng, placeholder) — không có nội dung nghiên cứu.
- `claims/CLAIM_EVIDENCE_MATRIX.md` (OC-01..OC-09, C-01..C-06) và `negative_results/NEGATIVE_RESULTS.md` (NR-001..NR-019) đã cập nhật đầy đủ 2026-12-10.
- Code thí nghiệm không được nhắc riêng (vd. `E044_rq1q_closure/heads.py`, `spectrum_prior.py`, `cost_probe.py`; `E040_tint_topology/qmodel.py` — PQC nhiều qubit dùng lại ở E042/E045/E047; `E047_fourier_wall/tasks.py`; `kaggle/kernel/run_shard.py`; `docs/strategies/scoring/strategy_scores*.py`) nằm trong thư mục thí nghiệm tương ứng.

## R. Negative results đầy đủ (bản sao `negative_results/NEGATIVE_RESULTS.md`, 2026-12-10)

| ID | Kết quả | Bằng chứng | Ý nghĩa | Ngày |
|---|---|---|---|---|
| NR-001 | Bản KQML-Liver đã chạy không vượt logistic regression trên chính test split của nó (AUROC 0.700 vs 0.815) | E000, F-003 | claim "outperforming existing baselines" không đứng dưới metric threshold-free | 2026-12-09 |
| NR-002 | Hướng "tối đa hoá accuracy ILPD" bị loại khỏi phạm vi | F-004, PF-04 | trần thấp, test nhỏ, không tạo contribution Q1 | 2026-12-09 |
| NR-003 | PQC (1–3 qubit) không cải thiện so với Fourier link cổ điển hoặc bỏ hẳn PQC (ILPD) | E011/E012, F-010 (trên `main`: F-011) | quantum layer không cần thiết trong KQML-Liver | 2026-12-09 |
| NR-004 | Giả thuyết dose-response "bậc tần số link → overfit" bị bác bỏ | E014 (nhánh `main`), F-016 | cơ chế khác (tính tuần hoàn + không early stopping) | 2026-12-09 |
| NR-005 | Mạch 2–3 qubit (ZZ + CNOT, như mô tả paper) không hơn 1 qubit | E012 C08/C09, F-010 | claim "tương tác bậc cao nhờ entanglement" không có hiệu ứng đo được | 2026-12-09 |
| NR-006 | Topology PQC khớp đồ thị tương tác không vượt EBM cùng cặp (bậc 2) | E040, F-011 | lợi ích "topology" là lợi ích cấu trúc, không lượng tử | 2026-12-09 |
| NR-007 | Tuning PQC rộng hơn không đóng khoảng cách tới EBM khớp | E042, F-011 | thất bại không do thiếu tuning | 2026-12-09 |
| NR-008 | Twin Fourier cổ điển cùng cấu trúc ≥ PQC 13/14 ô; ngoại lệ parity3 là confound bậc | E041, E043, F-011 | không có lợi ích đặc thù lượng tử ở oracle structure | 2026-12-09 |
| NR-009 | PQC với topology học từ dữ liệu: 0/21 ô α, PQC < bar cổ điển 21/21 | E045, E046, F-012 | không có lợi thế sample efficiency | 2026-12-09 |
| NR-010 | "Fourier wall" (bậc k ≤ 5) bị twin CP hạng thấp đóng lại; 0 ô PQC > mọi cổ điển | E047, F-013 | cửa sổ α cuối cùng đóng | 2026-12-09 |
| NR-011 | Link 1 qubit ≈ FourierLink (đầy đủ/parity/MAP) trên 5 dataset × 4 n; mọi link sau KAN kém KAN-only 20/20 ô | E044, F-014 | RQ\*-1q đóng về thực chất | 2026-12-10 |
| NR-012 | Prior phổ PQC (MAP) không có tác dụng đo được (MAP ≈ MAP-Σ xáo trộn) | E044, H-P03 | "PQC như prior" không giải thích được gì | 2026-12-10 |
| NR-013 | Arm H-P02 (Random14/Deg7) không chạy vì trigger không bật | E044 | — | 2026-12-10 |
| NR-014 | PQC topology học bằng FAST không học được hyperedge bậc 3 ở n ≤ 400 (recall 0.07–0.13) | E045, H-P14 | nút thắt chung của mọi mô hình có cấu trúc khi không oracle | 2026-12-09 |
| NR-015 | G2-α thất bại; M-α1/M-α2 bị bỏ | `reports/G2_GATE_REVIEW.md`, D-034 | kịch bản β | 2026-12-10 |
| NR-016 | P8 vòng 1: LCAM, AFLR không qua sàng lọc (non-inferior nhưng không lợi thế; EBM > cả hai trên synthetic chain/star/xor n ≥ 400) | E050, F-015, D-035 | phần "phương pháp mới" của β chưa đứng ⇒ khuyến nghị γ | 2026-12-10 |
| NR-017 | Chẩn đoán sai sự cố Kaggle SaveKernel 400 là "quota tài khoản" (thực tế: script quá lớn do gói kết quả) | E044_B, orchestrator | bài học vận hành: `seed_pattern` + `max_script_mb` | 2026-12-10 |
| NR-018 | Đề xuất keep-all làm dữ liệu chính (D-019) không được áp dụng; E012_keep18 dừng 7/40 job | D-019, D-024 | người dùng quyết định drop18 | 2026-12-09 |
| NR-019 | 8 dataset bị loại vì không đủ uy tín (DS-03, 05, 07, 09, 11, 12, 13, 15); kết quả E020 trên chúng không dùng tiếp | D-028 | — | 2026-12-09 |

## S. Claim–Evidence Matrix (bản sao `claims/CLAIM_EVIDENCE_MATRIX.md`, 2026-12-10)

### A. Claim của paper gốc (OC)

| ID | Claim gốc | Bằng chứng | Đánh giá (2026-12-10) | Còn làm |
|---|---|---|---|---|
| OC-01 | Acc 82%, Recall 100% trên ILPD | E010 tái lập chính xác (TP81/FN0/TN10/FP20, AUROC 0.6996, F-005); nhưng single split, ngưỡng 0.5, 223 epoch không early stopping, 18 dòng loại trước split (F-002, F-007); CV 5×5: AUROC 0.708 (best_val) / 0.623 (last); accuracy/recall@0.5 không hơn majority classifier (H-S02) | **partially supported** (con số tái hiện được, nhưng là artifact protocol; không tổng quát hoá dưới CV) | — |
| OC-02 | "Outperforming existing baselines" | LR AUROC 0.815 vs 0.700 cùng split (F-003); CV 5×5: kém LR −0.141 (last, p_Holm 0.011) / −0.056 (best_val); SVM 0.775, EBM 0.768, LR 0.764 (E013, F-010) | **rejected** | — |
| OC-03 | PQC (2–3 qubit, ZZ, CNOT) mô hình hoá tương tác bậc cao bổ sung | code chạy 1 qubit, 0 cổng 2-qubit (F-001); link = trig poly bậc 14, ~14 bậc tự do (F-009, proved); bỏ/thay PQC không mất AUROC (F-010, F-014); 2–3 qubit ≈ 1 qubit (E012 C08/C09) | **rejected** | — |
| OC-04 | Đánh giá leakage-free, giữ nguyên phân phối dữ liệu gốc | preprocessing fit trên train (đúng); nhưng 18 dòng loại trước split theo lỗi phân loại trên test set của Donaire et al. 2026 (F-007), tập loại giàu ca âm khó (F-002); loại 18 dòng tăng AUROC KQML +0.03/+0.04, LR +0.013 (F-010, H-P23) | **rejected** (phần "giữ nguyên phân phối"); leakage preprocessing: không phát hiện | — |
| OC-05 | KAN cho diễn giải nội tại theo feature gốc (Table 2, Fig. 5) | input KAN là PCA/FA/LDA trộn mọi feature (PF), không có code back-projection | **untested**; lập luận cho thấy không trung thực (H-S07) | I-07 nếu cần |
| OC-06 | Symbolic formula cho triển khai nhẹ | không có code/biểu thức | **untested** | — |
| OC-07 | Feature augmentation (PCA+FA+LDA, x·cos x) tăng năng lực biểu diễn | E012 C05 (raw features), C06 (bỏ x·cos x): không khác biệt có ý nghĩa, CI rộng | **not supported** (không phát hiện lợi ích; chưa chứng minh tương đương) | — |
| OC-08 | ENS + focal xử lý mất cân bằng hiệu quả | class weighting gần như không hoạt động: bỏ weighting C03 Δ +0.001 [−0.004, +0.006] (F-006); spec 0.335 ở ngưỡng 0.5 | **rejected** (weighting); calibration chưa đo riêng (H-S08) | — |
| OC-09 | Trích dẫn nguồn cho việc loại 18 dòng | DOI trong paper KQML không tồn tại (…109327); nguồn thật là Donaire et al. EAAI 164:113240 (2026), bài **không** khuyến nghị loại dòng (F-007) | **rejected** (trích dẫn sai) | — |

### B. Claim ứng viên của dự án Enhanced (C-NN) — **chưa claim nào confirmatory** (vùng confirmatory khoá tới G3)

| ID | Claim ứng viên | Bằng chứng | Mức hiện tại | Điều kiện để claim trong paper |
|---|---|---|---|---|
| C-01 | KQML-Liver như đã chạy là KAN + link trig-poly 1-D; mọi thành phần lượng tử bỏ/thay cổ điển được không mất AUROC, và mô hình kém baseline cổ điển | F-001, F-005, F-009, F-010, F-014, F-016 | development (5 dataset) — **mạnh** | báo cáo kèm sensitivity keep-all (D-024); TOST ±0.02 hình thức cần power lớn hơn |
| C-02 | Việc loại 18 dòng ILPD dựa trên lỗi phân loại trên test set của một bài khác và thổi phồng AUROC phụ thuộc mô hình | F-002, F-007, E011–E013 | verified (tài liệu) + development | trình bày trung thực, không cáo buộc |
| C-03 | Tập term ANOVA biểu diễn được của PQC re-uploading nhiều lớp với CZ = light cone đại số / graph ball (Thm C), tiêu chuẩn path-signature (Thm T) và chiều ngược (Thm T\* dưới A1–A6) | `theory/`, E030, E032, review + người đọc thứ hai | proved (reviewed) | nêu "độ đo đều", "có W₀"; hoàn tất novelty Pauli-path |
| C-04 | Lợi ích topology khớp của PQC nhiều qubit là lợi ích cấu trúc: twin cổ điển cùng support/bậc (Fourier, CP hạng thấp) tái tạo mọi lợi ích (twin certification) | F-011, F-012, F-013 | exploratory (synthetic, 10 seed) | chạy lại trên synthetic confirmatory 1000–1019 ở P11 |
| C-05 | Phương pháp quantum-inspired cổ điển (LCAM/AFLR) non-inferior với baseline mạnh nhất nhưng không vượt trội trên dữ liệu lâm sàng uy tín | F-015 | development | chỉ dùng như negative/benchmark result (γ) trừ khi vòng 2 thay đổi |
| C-06 | Tín hiệu tương tác trong dữ liệu y sinh dạng bảng uy tín yếu; mô hình cộng tính (LR) mạnh nhất | E020, F-014, F-015, H-S06 | development | đo hồ sơ cấu trúc trực tiếp (I-44) nếu dùng làm claim chính |

## T. Dữ kiện vận hành đo được (để ước lượng thời gian cho phiên sau)
- Pool Kaggle: 16 tài khoản × 5 slot ⇒ tối đa ~80 job đồng thời (E050: 80 active ngay sau submit lúc 02:15 UTC).
- Tốc độ submit: ~30 s mỗi lần push kernel (một lưới 210 job ≈ 1 giờ 45 phút chỉ để submit) ⇒ gộp unit (`units_per_job`) để giảm số job.
- E050 (95 job, 1175 unit): submit 02:15 → synthetic 70/70 xong lúc 03:03 → thật 22/25 xong sớm, 3 job EBM cuối (DS-01, DS-08, DS-18) thu xong lúc 05:17 ⇒ tổng ≈ 3 giờ; job EBM thật (5 rep × 20 cấu hình × CV lồng) mất ≈ 1–3 giờ, DS-18 (n lớn) chậm nhất.
- EBM `outer_bags` 8 vs 14 (đo trong scratch, ILPD DS-01): thời gian fit ~1/2 (8.1 s vs 16.7 s có tương tác), AUROC chênh ≤ 0.002 (0.7315 vs 0.7331); DS-10 với 14 bags + tương tác 300 s ⇒ dùng outer_bags 8 cho sàng lọc là hợp lý (đã dùng ở E020/E021/E050).
- E050 smoke (chỉ đo thời gian, không dùng để chọn): DS-08 rep0, 2 cấu hình: LCAM 3 s, AFLR 8 s, LR < 1 s, HGB 2 s, EBM 25 s; parity3 n=400: EBM 127 s.
- Giới hạn background shell của phiên ≈ 2 giờ ⇒ `orch.py run --max-hours 1.9`, chạy lại `orch.py run` để thu (job Kaggle không mất). Chỉ một instance `orch.py run` tại một thời điểm.
- `.orch/` (≈ 530 MB, gitignored) chứa log/kernel cục bộ của orchestrator — **không** được đẩy lên repo và sẽ mất khi container bị thu hồi; trạng thái job chính thức nằm ở `experiments/job_registry.jsonl` (đã commit). `catboost_info/` là rác của E013 (gitignored).
