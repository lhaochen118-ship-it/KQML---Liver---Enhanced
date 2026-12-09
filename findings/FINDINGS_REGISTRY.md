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
- Bằng chứng: đọc code cell 38/41 (kiểm chứng); ảnh hưởng thực nghiệm chờ E012 C03/C04. Tin cậy: **cao** về cơ chế; **chưa đo** về hiệu ứng.
- Ý nghĩa: mô tả "ENS weighting + focal" trong paper không phản ánh tối ưu hoá thực tế.

### F-007 — Q-07: nguồn của 18 dòng là Table 8 của Donaire et al. (2026, L-030); tiêu chí là **lỗi dự đoán trên test set**, không phải khuyến nghị làm sạch
- Phase: P3.6. Bằng chứng: toàn văn L-030 (§4.2 bước 4 p.6; caption Table 8 p.12) + code/data công bố (commit e50928c), `literature/ILPD_LITERATURE.md` §0–3, §7. Tin cậy: **cao** (trích nguyên văn + tái lập).
- Nội dung: các bản ghi *test* bị mô hình QML của tác giả "consistently misclassified across all 10 executions" bị loại **khỏi test set, sau khi chia**; Table 8 công bố "for reproducibility reasons". Không có câu khuyến nghị người khác loại; không báo cáo hiệu năng trước/sau; "10 executions" không được định nghĩa, không có code.
- KQML-18 ≠ Donaire-19: KQML thiếu CSV 41, 69, thêm CSV 33 (bản trùng của 34); KQML loại **trước** split trên toàn dataset.
- Ý nghĩa: tiêu chí là model-dependent + test-set-dependent → mâu thuẫn ràng buộc (3) của D-010 và tiền đề "paper Q1 khuyến nghị loại" → đề xuất D-019 (chờ người dùng). Khớp F-002 (tập loại giàu ca âm khó): đây đúng là các ca mô hình đoán sai.
- Giới hạn: Q1 của EAAI [UNVERIFIED]; không biết vì sao KQML khác danh sách (Q-07a).

### F-008 — Code công bố của Donaire et al. có train/test overlap: 100/146 dòng test có bản sao trong training
- Phase: P3.6. Bằng chứng: tái lập notebook công bố (`literature/ILPD_LITERATURE.md` §4): kích thước 432/146, 19 dòng in ra và `X_test` khớp `preprocessed_dataset.npz` tới max|Δ| = 0; nguyên nhân `df_cleaned.drop(test.index)` sau `reset_index` loại CSV 0..146 thay vì các dòng test. Metric notebook khớp Table 7 (AUC 0.9148). Tin cậy: **cao** cho code công bố; **trung bình** cho paper (tác giả có thể dùng code khác, nhưng mọi con số khớp).
- Ý nghĩa: AUC 0.91 / Acc 84% của Donaire không là ước lượng held-out → không dùng làm baseline so sánh; nếu nhắc tới phải chú thích. Thêm: mean-imputation A/G trước split; "13 duplicated rows" nhưng code chỉ bỏ 5; mã hoá Gender trong text ngược code.
- Hành động mở: có báo cho tác giả (erratum) hay không là quyết định của người dùng (Q-07c).

### F-009 — Trích dẫn Donaire trong paper KQML-Liver sai (DOI không tồn tại); Table 1 KQML dùng số tự tái lập khác số Donaire báo cáo
- Bằng chứng: ref [7] (PDF trong `original/` và arXiv:2611.15241 v1) ghi DOI 10.1016/j.engappai.2025.109327, vol 135 — doi.org responseCode 100, Crossref 404. Tin cậy: **cao**. Ý nghĩa: P13 phải trích đúng L-030; bổ sung vào danh sách sai lệch giữa paper và thực thi (cùng F-001, F-006).

### F-010 — Dưới 5×5 CV, KQML-Liver (protocol gốc) kém logistic regression rõ rệt; protocol (checkpoint) quan trọng hơn kiến trúc
- Bằng chứng: E011/E013, `reports/BASELINE_VERIFICATION_REPORT.md` §2.1–2.2. ΔAUROC vs LR −0.141 (p_Holm 0.010, drop18), −0.169 (keep18, p_Holm 0.0006); best_val − last +0.085/+0.095. Tin cậy: **cao** (trong ILPD). Xác nhận H-S02, F-003.

### F-011 — Phần lượng tử không đóng góp hiệu năng: Fourier14 cổ điển ≈ PQC; bỏ PQC ≈ hoặc tốt hơn; mạch 2–3 qubit ZZ+CNOT ≈ 1 qubit
- Bằng chứng: E011/E012 C01, C02, C08, C09. Mọi |Δ| ≤ 0.014 ở best_val, CI ⊂ ±0.05; C02 epoch cuối +0.062 [+0.005, +0.120]. Tin cậy: **cao** cho "không phát hiện lợi ích"; equivalence ±0.01 (H-S01) không khả thi trên ILPD.

### F-012 — Overfit epoch cuối do link tuần hoàn, không theo bậc tần số
- Bằng chứng: E014. Fourier r = 1,2,4,8,14 và PQC r = 2,4,8,14 đều kém identity ở epoch cuối (−0.06…−0.11), r = 1 tệ nhất; best_val tương đương. Tin cậy: trung bình–cao. Bác bỏ dạng dose-response của giả thuyết "dung lượng tần số → overfit".

### Quan sát (chưa thành finding) — O-001
Ở tham số ngẫu nhiên, biên độ hệ số Fourier của mạch 1 qubit giảm nhanh theo tần số (E001) → H-S03.
