# Findings Registry

Mỗi finding: ID, nội dung, bối cảnh, Phase/Iteration, bằng chứng, thực nghiệm, mức tin cậy, phạm vi, giải thích khả dĩ, giới hạn, ý nghĩa, ảnh hưởng hướng nghiên cứu, hypotheses mới, cơ hội cải tiến, việc cần kiểm chứng thêm.

### F-001 — Tầng lượng tử thực thi trong KQML-Liver là đa thức lượng giác 1 biến bậc ≤ 14 (không entanglement)
- Phase: P1 sơ bộ. Bằng chứng: E001 (+ đọc code cell 22, 30). Tin cậy: **cao** (toán + số). Phạm vi: notebook đã cho kết quả paper (cả 2 phiên bản).
- Giải thích khả dĩ cho mâu thuẫn với paper: paper mô tả cấu hình thiết kế khác với cấu hình đã chạy; cần hỏi tác giả.
- Ý nghĩa: claim "quantum models higher-order interactions" không được hỗ trợ; mở RQ-01/02.
- Skeptic: liệu có cấu hình m-qubit nào khác cho cùng kết quả? → không có trong 2 notebook hiện có. Cần kiểm chứng thêm: P2.1.
- Hypotheses mới: H-S01, H-S03, H-S04.

### F-002 — 18 dòng bị loại thủ công giàu ca âm tính khó
- Bằng chứng: E000. 15/18 âm (83% vs 29%); 10/15 ca âm bị LR phân loại sai OOF (67% vs 13%). Tin cậy: **cao** về thống kê mô tả; **không biết** lý do loại.
- Giải thích khả dĩ: (a) loại theo lỗi dữ liệu đã biết (cần tài liệu); (b) loại theo độ khó/kết quả mô hình. Không thể phân biệt từ dữ liệu.
- Ảnh hưởng: mọi so sánh với số gốc phải có nhánh giữ đủ dữ liệu (D-008); Q-01.

### F-003 — Trên cùng test split, logistic regression vượt KQML-Liver về AUROC (0.815 vs 0.700) và balanced accuracy (0.754 vs 0.667)
- Bằng chứng: E000 (split khớp giữa sklearn 1.7.1/1.9.1), output notebook gốc. Tin cậy: **trung bình–cao** (một split; CI AUC gốc ≈ [0.60, 0.80]); cần P2 xác nhận dưới repeated CV.
- Ý nghĩa: hiệu năng gốc không vượt baseline tuyến tính; Recall 100% là artifact ngưỡng.

### F-004 — Trần hiệu năng ILPD dưới CV cho mô hình tham chiếu ≈ AUROC 0.75–0.76
- Bằng chứng: E000 (LR 0.750 giữ dữ liệu, 0.763 khi loại 18 dòng; RF 0.73–0.75). Tin cậy: trung bình (chưa tuning, chưa nested). Hàm ý: ILPD không phù hợp làm nơi chứng minh lợi thế phương pháp; dùng như case study.

### F-005 — KQML-Liver được tái lập chính xác (bit-level ở confusion matrix) trong môi trường pinned
- Phase: P2.1. Bằng chứng: E010. Tin cậy: **cao**.
- v2026 (ψ=0.502, 223 epoch): TP81/FN0/TN10/FP20, AUROC 0.6996, Brier 0.1534 — trùng notebook; loss epoch 1 (train 0.0890 / val 0.0934) trùng output notebook.
- v_git_history (ψ=0.5, 200 epoch): cùng confusion matrix; AUROC 0.6984 (notebook 0.6959), Brier 0.1527 (0.1536) — lệch nhỏ, nhiều khả năng do khác phiên bản thư viện.
- Val loss nhỏ nhất ở epoch 18 (v2026), mô hình huấn luyện tới 223 epoch không early stopping (liên quan PF-06).
- Chế độ tăng tốc (KAN `symbolic_enabled=False` + PQC simulator thuần torch `PQCSim`) cho **cùng** confusion matrix, AUROC, Brier và loss 5 epoch đầu trên split gốc; `PQCSim` khớp PennyLane (1–4 qubit) tới ≤1.4e-6 output, ≤9e-6 gradient, cùng khởi tạo (`E010/check_pqc_sim.json`). Dùng cho E011/E012.

### F-006 — Class weighting ENS của bản gốc gần như không hoạt động (PF-09)
- Bằng chứng: đọc code cell 38/41 (kiểm chứng); ảnh hưởng thực nghiệm chờ E012 C03/C04. Tin cậy: **cao** về cơ chế; **chưa đo** về hiệu ứng. **Cập nhật 2026-12-10:** đã đo — E012 C03 (bỏ class weighting) ΔAUROC +0.001 [−0.004, +0.006], TOST ±0.05 đạt ⇒ weighting gốc gần như không hoạt động (`reports/BASELINE_VERIFICATION_REPORT.md`); C04 (per-sample weights) không khác biệt có ý nghĩa.
- Ý nghĩa: mô tả "ENS weighting + focal" trong paper không phản ánh tối ưu hoá thực tế.

### F-007 — Tiêu chí loại 18 dòng ILPD bắt nguồn từ loại dòng dựa trên kết quả trên test set (Q-07)
- Phát biểu: nguồn (Donaire et al., EAAI 164:113240, 2026) loại 18 bản ghi **khỏi test set của chính họ** vì mô hình của họ phân loại sai trong cả 10 lần chạy; KQML áp dụng 16/18 bản ghi đó (+ bản sao thứ hai của 2 cặp trùng) cho **toàn bộ dataset trước split**; paper KQML trích DOI không tồn tại.
- Bằng chứng: toàn văn (§4.2 bước 4, Table 8) do P3 agent đọc; đối chiếu số liệu `literature/scripts/match_donaire_table8.py` (phiên chính chạy lại, kết quả trùng): khớp duy nhất mỗi bản ghi, thiếu idx 41, 69. Chi tiết `literature/Q07_18ROWS.md`. Tin cậy: **cao** cho đối chiếu dữ liệu; **trung bình-cao** cho trích dẫn toàn văn (phiên chính chưa tự đọc PDF).
- Ý nghĩa: tiêu chí phụ thuộc mô hình/test set → vi phạm ràng buộc (3) của D-010 và AGENTS.md; kích hoạt D-019 (đề xuất keep-all làm cấu hình chính, chờ người dùng xác nhận). Kết hợp F-002: loại các ca âm khó làm lạc quan hoá metric.

### F-008 — Novelty (P3.4, novel-as-far-as-searched): Prop-1 đã biết; Conj-2 và RQ\* đã biết một phần
- Prop-1 (1 qubit re-uploading = trig poly bậc ≤ r) là kết quả đã biết (L-004, L-030, L-053) → chỉ dùng làm audit finding (F-001), không phải đóng góp lý thuyết.
- Conj-2 chiều "cần" gần hiển nhiên từ causality (L-037); khoảng trống: chiều "đủ"/genericity cho re-uploading nhiều lớp, light-cone đại số.
- RQ\*: phần "lớp hàm" phần lớn đã có (L-038 Fourier Wall; L-058/L-059 QKAN tái tạo cổ điển, lợi ích = implicit regularization); còn mở: đóng góp tương tác của PQC *bên trong hybrid KAN* so với surrogate cổ điển khớp cấu trúc tương tác, small-n clinical tabular; topology từ đồ thị tương tác **của target** (L-050/L-051 dùng tương quan feature, không thắng nhất quán).
- Bằng chứng: `literature/NOVELTY_CHECK.md`, `literature/QUANTUM_KAN_LANDSCAPE.md`; nhiều bài mới đọc abstract → P3.3 deep reading đang chạy. Tin cậy: **trung bình**.
- Ý nghĩa: trigger T1 của Strategy S: thu hẹp RQ\*, chuyển trọng tâm Conj-2 sang chiều "đủ", prior của H-S05 nghiêng về kết quả âm → thiết kế để kết quả âm vẫn công bố được (kịch bản γ được tăng trọng số).

### F-009 — Link 1 qubit thực thi = cos(φ)·E(z) + sin(φ)·O(z) (E chẵn, O lẻ): ~14 bậc tự do hiệu dụng thay vì 29
- Phát biểu: với QAOAEmbedding (1 qubit, 13 lớp, local_field Y) + 2 RX trainable, mọi bộ trọng số cho g(z) = cos(φ)E(z) + sin(φ)O(z), φ = tổng 2 góc RX; E (φ=0) là chuỗi cosin, O (φ=π/2) là chuỗi sin, đều bậc ≤ 14 và cùng do 13 góc RY quyết định.
- Bằng chứng: P3.3 agent phát hiện (5 lần rút); phiên chính tái kiểm trên mạch PennyLane thật, 20 lần rút: phần lẻ của E = 0, phần chẵn của O ≤ 3e-16, sai số phân tích ≤ 1.1e-15 (E031). Tin cậy: **cao** (numerically verified; chứng minh giải tích chưa viết). **Cập nhật 2026-12-10:** đã chứng minh — F9.1–F9.3 proved (giải tích, reviewed), F9.4 (chiều đúng 14) proved computer-assisted bằng số học hữu tỉ chính xác (`theory/PROOF_F009_parity.md`, `theory/review/REVIEW_2026-12-09.md` §1.4, `theory/review/r_f009.py`).
- Ý nghĩa: link lượng tử là họ con bị ràng buộc của FourierLink bậc 14 (29 hệ số) ⇒ C01 là dequantization *bao trùm*; cần thêm baseline FourierLink có ràng buộc parity/regularization (B1 trong `literature/DEEP_READ_SYNTHESIS.md`) để tách "biểu diễn" khỏi "regularization ngầm" (L-058).

### F-010 — Dưới CV 5×5, mọi thành phần "lượng tử" của KQML-Liver có thể bỏ/thay cổ điển mà không mất AUROC; mô hình kém LR/SVM/EBM
- Phát biểu: PQC → Fourier link bậc 14 (C01), bỏ PQC (C02), PQC 2–3 qubit (C08/C09) đều tương đương C00 trong ±0.05 AUROC (TOST); C00 thấp hơn LR 0.06–0.17 AUROC tuỳ state/nhánh; loại 18 dòng làm tăng AUROC mọi mô hình, mạnh nhất cho KQML (+0.03/+0.04).
- Bằng chứng: E011–E013, `reports/BASELINE_VERIFICATION_REPORT.md`. Tin cậy: **cao** cho hướng hiệu ứng trên ILPD; một dataset.
- Ý nghĩa: hỗ trợ H-S01, H-S02; RQ\*-1q gần như đóng ở mức thực nghiệm trên ILPD (còn n-sweep + FourierLink ràng buộc, D-020); đóng góp tiềm năng chuyển sang RQ\*-mq hoặc kịch bản γ (audit/negative result).

### F-011 — (thăm dò, synthetic) Lợi ích của topology khớp đồ thị tương tác là lợi ích cấu trúc, không đặc thù lượng tử
- Phát biểu: với encoding feature-separable, PQC có CZ trên đồ thị tương tác thật hơn PQC không khớp/không entangle/all-to-all +0.08…+0.44 AUROC (E040). Nhưng **mọi** lợi ích đó được mô hình cổ điển cùng cấu trúc tái tạo: (a) EBM giới hạn trên cùng tập cặp ≥ PQC khớp trên mọi family bậc 2 (+0.02…+0.07); (b) Fourier twin (logistic trên đặc trưng lượng giác, cùng tập (hyper)cạnh, refit chỉ train) ≥ PQC khớp ở 13/14 ô (E043), kể cả parity3 bậc 3 (n=200: 0.914 vs 0.887; n=1000: 0.944 vs 0.941); (c) HGB giới hạn vào feature của đồ thị thật bắt kịp PQC ở parity3 n=1000 (E041). Twin cũng có hiệu ứng "khớp ≫ không khớp" y hệt PQC.
- Ngoại lệ parity3 của E040 (PQC ≫ EBM) = confound bậc tương tác (EBM chỉ bậc ≤ 2), đã giải quyết bởi E043.
- Recovery AP ≈ 1 của mô hình "khớp" là theo cấu trúc (oracle); không oracle, `ebm_auto` phục hồi đồ thị tốt hơn `pqc_all2all`.
- Bằng chứng: E040 (70 unit), E041 (70), E043 (420 fit; seed 0–9). Tin cậy: **trung bình–cao** cho synthetic với oracle structure (5 seed ghép cặp, p không hiệu chỉnh). Robustness E042 (seed 5–9, tune L × lr trên val): tuning giúp PQC ở n nhỏ nhưng không đóng khoảng cách với EBM cùng cặp (chain/star/xor; cả cận trên test-oracle vẫn dưới EBM); PQC tuned ≈ hoặc < Fourier twin.
- Ý nghĩa: H-S05 dạng mạnh không được hỗ trợ ở bậc 2 và 3; kịch bản G2 nghiêng **β** (twin certification CD-1 là đóng góp thực nghiệm) hoặc γ; cửa sổ α còn lại: CD-2 (không oracle) và CD-3 (Fourier wall).

### F-012 — (thăm dò, synthetic) Không có lợi thế sample-efficiency của PQC khi topology học từ dữ liệu (X-4, quy tắc khai báo trước)
- Phát biểu: với đồ thị tương tác ước lượng chỉ trên train và đưa chung cho mọi mô hình, PQC_learned không vượt max(twin, EBM) cùng đồ thị ở ô nào (0/21, Holm) và thấp hơn bar cổ điển tốt nhất ở 21/21 ô (n ∈ {100, 400, 1600}, 7 family, 10 seed). Lỗi học đồ thị ở n nhỏ làm giảm mọi mô hình như nhau.
- Ngoại lệ đang kiểm: parity3 n=400 (PQC > twin/EBM cùng đồ thị nhờ light-cone rộng hơn; không qua Holm; ≤ HGB) → E046: twin trên reachable support thu hẹp khoảng cách (n=400: 0.629 vs 0.671; n=1600: 0.545 vs 0.547); HGB không ràng buộc ≥ PQC ⇒ không có lợi thế so với bar cổ điển tốt nhất.
- Bằng chứng: E045. Tin cậy: trung bình–cao (synthetic; một bộ học đồ thị).
- Ý nghĩa: H-P13 (không lợi thế mẫu) được hỗ trợ; RQ\*-mq cho G2 nghiêng β/γ; còn X-7 (Fourier wall) là phép thử α cuối.

### F-013 — (thăm dò, synthetic) "Fourier wall" có thật nhưng bị twin low-rank cổ điển đóng lại (X-7)
- Phát biểu: với tương tác bậc k = 2..5 (d = 10, 10 seed), PQC vượt twin Fourier đầy đủ có ý nghĩa chỉ ở product_k5 n=800 (twin đầy đủ cần ~3000 hệ số); ở đúng ô đó twin CP low-rank (R ≤ 4, cùng cỡ tham số PQC) ≥ PQC. Không ô nào PQC vượt CP tốt nhất hay vượt mọi mô hình cổ điển (Holm). Ở k thấp PQC kém twin/CP rõ rệt.
- Bằng chứng: E047 (`experiments/E047_fourier_wall/summary.md`). Tin cậy: trung bình–cao (oracle hyperedge, một topology star; PQC học ít tương tác ở k ≥ 4 — có thể là tối ưu hoá).
- Ý nghĩa: cửa sổ α cuối (CD-3) đóng; cùng F-011, F-012 ⇒ G2 nghiêng mạnh về β.

### F-014 — (development, dữ liệu thật) Link 1 qubit không khác FourierLink cổ điển ở bất kỳ n nào; mọi link sau KAN đều kém bỏ link (X-3)
- Phát biểu: cùng KAN của KQML gốc, nested 5×5, n ∈ {50, 100, 200, full}, ILPD drop18 + Cleveland, Colon, FLChain, Hungarian: (a) PQC − FourierLink (đầy đủ / parity / MAP prior phổ) có \|Δ AUROC\| ≤ 0.052, dấu không nhất quán, 0/60 contrast khác biệt có ý nghĩa; TOST ±0.02 không đạt vì CI Nadeau–Bengio (bảo thủ) quá rộng ⇒ H-P01 "không kết luận" theo quy tắc hình thức, không bác bỏ; trigger H-P02 không bật. (b) Prior phổ không có tác dụng đo được (MAP ≈ MAP-Σ xáo trộn). (c) KAN-only (bỏ link) có AUROC cao nhất ở **20/20** ô (+0.028 so với link tốt nhất, trung bình); PQC − KAN-only âm 20/20 (−0.012…−0.068), riêng ô không qua Holm.
- Bằng chứng: E044 (7500 dòng, 600 unit). Tin cậy: **cao** cho "không có lợi ích PQC" (5 dataset, mọi n); **trung bình** cho "link có hại" (mẫu hình nhất quán nhưng từng ô không có ý nghĩa sau hiệu chỉnh; KAN-only chỉ 1 cấu hình nên hướng này bảo thủ).
- Giới hạn: K = 6 cấu hình/arm (A4); một kiến trúc KAN; development, không confirmatory.
- Ý nghĩa: RQ\*-1q đóng về thực chất (đóng hình thức cần power lớn hơn: ≥ 50 outer fold hoặc margin rộng hơn); củng cố F-010 trên 4 dataset ngoài ILPD. Cùng F-011..F-013 ⇒ G2 = β (`reports/G2_GATE_REVIEW.md`, D-034).

### F-015 — (development, dữ liệu thật + synthetic) Phương pháp quantum-inspired cổ điển LCAM/AFLR non-inferior nhưng không có lợi thế; dữ liệu development gần cộng tính (E050)
- Phát biểu: nested 5×5 n = full trên DS-08/17/18/19: LCAM và AFLR có Δ AUROC so với baseline mạnh nhất trong {LR, EBM, HGB, KAN-only} từ −0.011 đến +0.001; LCAM non-inferior (CI90 > −0.02) 3/4, AFLR 1/4; không lợi thế Brier/ECE có ý nghĩa sau Holm. LR class-balanced là baseline mạnh nhất ở 3/4 dataset (EBM ở DS-08, chênh 0.002) ⇒ tương tác gần như không đóng góp AUROC trên các dataset này. Synthetic (7 family, 10 seed): EBM ≥ LCAM/AFLR, hơn có ý nghĩa ở chain/star/xor n ≥ 400; parity3 chỉ HGB học được; recovery AP AFLR ≈ LCAM.
- Bằng chứng: E050 (`experiments/E050_p8_screening/summary.md`). Tin cậy: cao cho "không lợi thế AUROC" (5 dataset, 25 fold, 20 cấu hình/mô hình); trung bình cho "non-inferior" (CI90 rộng ~±0.013–0.02).
- Giới hạn: một vòng thiết kế; LR class-balanced hiệu chuẩn kém nên so sánh Brier/ECE với "baseline mạnh nhất theo AUROC" có thể thiên vị; development, không confirmatory.
- Ý nghĩa: P8 vòng 1 không cho ứng viên β (D-035) ⇒ vòng 2 hoặc γ. Cùng F-014: trên dữ liệu thật y tế dạng bảng cỡ nhỏ–trung bình, cả lớp link lượng tử lẫn twin cổ điển của nó không thêm giá trị so với mô hình cộng tính.

### F-016 — (exploratory, ILPD; kết quả từ nhánh `main`) Overfit ở epoch cuối do link tuần hoàn, không theo bậc tần số (E014)
- Nguồn: thí nghiệm E014 chạy bởi một phiên song song trên nhánh `main` (commit `a99519d`/`980bbc5`, 2026-12-09), **không có trên nhánh này**; bảng: `git show origin/main:reports/p2/e014_tables.md`. Trên `main` đây là "F-012" (trùng số với F-012 của nhánh này — xem `handoff/PHU_LUC_DAY_DU.md` mục O).
- Phát biểu: ILPD drop18, CV 5×5, ngưỡng Youden val: KAN + link Fourier bậc r ∈ {1, 2, 4, 8, 14} và PQC r ∈ {2, 4, 8, 14} (L = 1, 3, 7, 13 lớp) đều kém identity (KAN-only, AUROC last 0.686) ở epoch cuối: Δ −0.062…−0.107 (r = 1 tệ nhất, −0.107 [−0.190, −0.024]); ở best_val tất cả tương đương identity (Δ −0.023…+0.002, CI chứa 0). Spearman ρ(r, AUROC last) âm nhẹ (fourier −0.19, pqc −0.28; fold không độc lập — chỉ mô tả).
- Tin cậy: trung bình–cao (một dataset, 25 fold). Bác bỏ dạng dose-response "bậc tần số link → overfit"; cơ chế khả dĩ: tính tuần hoàn của link + không early stopping. Nhất quán với F-010, F-014 (KAN-only ≥ mọi link).

### Quan sát (chưa thành finding) — O-001
Ở tham số ngẫu nhiên, biên độ hệ số Fourier của mạch 1 qubit giảm nhanh theo tần số (E001) → H-S03.
