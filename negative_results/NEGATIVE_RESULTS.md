# Negative Results

Lưu mọi kết quả âm, phương pháp thất bại, hướng bị loại — không xoá; chỉ cập nhật trạng thái.

| ID | Kết quả | Bằng chứng | Ý nghĩa | Ngày |
|---|---|---|---|---|
| NR-001 | Bản KQML-Liver đã chạy không vượt logistic regression trên chính test split của nó (AUROC 0.700 vs 0.815) | E000, F-003 | claim "outperforming existing baselines" không đứng dưới metric threshold-free | 2026-12-09 |
| NR-002 | Hướng "tối đa hoá accuracy ILPD" bị loại khỏi phạm vi | F-004, PF-04 | trần thấp, test nhỏ, không tạo contribution Q1 | 2026-12-09 |
| NR-003 | PQC (1–3 qubit) không cải thiện so với Fourier link cổ điển hoặc bỏ hẳn PQC | E011/E012, F-011 | quantum layer không cần thiết trong KQML-Liver | 2026-12-09 |
| NR-004 | Giả thuyết dose-response 'bậc tần số link → overfit' bị bác bỏ | E014, F-012 | cơ chế khác (tính tuần hoàn) | 2026-12-09 |
