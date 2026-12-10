# Negative Results

Lưu mọi kết quả âm, phương pháp thất bại, hướng bị loại — không xoá; chỉ cập nhật trạng thái.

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
