# Executive summary — KQML-Liver-Enhanced (2026-12-10)

**Mục tiêu.** Kiểm chứng và mở rộng KQML-Liver (hybrid KAN + PQC chẩn đoán bệnh gan, ILPD) thành một đóng góp nghiên cứu mức Q1: phần lượng tử đóng góp gì, và có phương pháp nào tốt hơn có thể bảo vệ được không.

**Đã xác lập (bằng chứng mạnh).**
1. Mô hình gốc tái lập chính xác (E010), nhưng mạch chạy thật là **1 qubit, không entanglement** — tầng lượng tử là một đa thức lượng giác 1 biến bậc ≤ 14 với ~14 bậc tự do (F-001, F-009, proved).
2. Dưới CV 5×5, bỏ hoặc thay phần lượng tử bằng link cổ điển **không mất AUROC**; mô hình **kém** LR/SVM/EBM (E011–E013, F-010); trên 5 dataset × 4 cỡ mẫu, link 1 qubit ≈ FourierLink cổ điển và KAN-only tốt nhất 20/20 ô (E044, F-014).
3. Việc loại 18 dòng ILPD dựa trên lỗi phân loại trên test set của một bài khác (Donaire et al. 2026); trích dẫn trong paper gốc sai DOI (F-007).
4. Lý thuyết: tập tương tác ANOVA mà PQC re-uploading nhiều lớp biểu diễn được = light cone/graph ball của đồ thị entangler (Thm C, T, T\* — proved, reviewed).
5. PQC nhiều qubit với topology khớp đồ thị tương tác **không** vượt surrogate cổ điển cùng cấu trúc ở bất kỳ chế độ nào đã thử — oracle, không oracle, bậc cao, "Fourier wall" (E040–E047, F-011..F-013).

**Quyết định.** G1 đạt (D-027); G2 = **β** (D-034: đóng góp = chứng nhận twin cổ điển + lý thuyết + audit + phương pháp quantum-inspired cổ điển). P8 vòng 1 (E050): hai phương pháp quantum-inspired (LCAM, AFLR) **non-inferior nhưng không vượt** LR/EBM; dữ liệu lâm sàng uy tín gần cộng tính (F-015) ⇒ **không ứng viên qua** (D-035).

**Khuyến nghị.** Chuyển **γ**: paper "certify before claim" — audit tái lập + dequantization + twin certification + lý thuyết reachable-term + benchmark âm; vòng 2 P8 chỉ khi khai báo trước giả thuyết cụ thể.

**Trạng thái.** Phiên dừng theo yêu cầu người dùng; không còn job chạy. Vùng confirmatory (DS-04, DS-14, DS-16, synthetic 1000–1019) chưa chạm — khoá tới G3.

**Cần người dùng.** (1) Vòng 2 P8 hay γ (D-036); (2) Q-02 merge vào `main` — lưu ý `main` đã phân kỳ (phụ lục mục O); (3) quan hệ với paper ACIVS 2026 đang review; (4) cung cấp lại token Kaggle khi chạy tiếp.

Chi tiết: `handoff/README_CHUYEN_GIAO.md` → `handoff/PHU_LUC_DAY_DU.md` → `RESEARCH_STATE.md`.
