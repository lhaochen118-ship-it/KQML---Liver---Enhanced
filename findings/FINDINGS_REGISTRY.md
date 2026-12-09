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

### Quan sát (chưa thành finding) — O-001
Ở tham số ngẫu nhiên, biên độ hệ số Fourier của mạch 1 qubit giảm nhanh theo tần số (E001) → H-S03.
