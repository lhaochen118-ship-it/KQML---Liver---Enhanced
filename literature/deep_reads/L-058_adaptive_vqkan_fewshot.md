# L-058 — Wakaura, Mulyawan, Suksmono, "Few-sample regression with an adaptively grown variational quantum Kolmogorov–Arnold network" (arXiv:2503.21336v4)

| | |
|---|---|
| Mức đọc | **full** — toàn văn PDF arXiv v4 (11 trang, gồm App. A và Table 4 p.10–11) |
| Quy ước | [Fact p.X] / [Interp]; trang = trang PDF |

## 1. Câu hỏi
[Fact p.1 abstract; p.1–2 §1] Có thể xây một VQKAN "adaptive" (tăng dần toán tử kiểu ADAPT-VQE) đạt lỗi thấp hơn QNN và các baseline cổ điển với **rất ít mẫu** (N = 10), và lợi thế đó đến từ đâu?

## 2. Formulation
- [Fact p.2 §2] Lớp KAN lượng tử: tích các Pauli rotation exp(−iπ φ_p(z) P_p), mỗi φ_p là quadratic B-spline 8 control point theo tín hiệu vào; toán tử được thêm dần từ pool (chọn theo gradient) kiểu ADAPT.
- [Fact p.2] Encoding R_y(arccos x_j + π/2); readout Z0Z1 (4 qubit) hoặc (2/N_q) Σ_j Z_{2j}Z_{2j+1} (mở rộng); tối ưu COBYLA.
- [Fact p.2–3] Target: hàm 4 qubit (Eq. 3) và họ scaling f̃_d = chuẩn hoá của Σ_i sin(x_{2i} + x_{2i+1}) — **cấu trúc cặp khớp đúng với các cặp readout**.

## 3. Giả định / protocol
- [Fact p.3] N = 10 điểm train, 50 điểm test; lỗi = tổng độ lệch tuyệt đối; seed ghép cặp, **pre-registered** (seed 30–49, commit 74a528d); Holm correction.
- [Interp] Kiến trúc readout cặp (2j,2j+1) và target cặp (2i,2i+1) là **inductive bias khớp oracle**: mô hình được "biết trước" đồ thị tương tác.

## 4. Định lý
- [Fact] Không có định lý; công trình thuần thực nghiệm.

## 5. Thực nghiệm (số then chốt)
- [Fact p.4] 4 qubit: VQKAN 11.5±4.2, QNN 10.7±1.7, tuned QNN 11.2±2.4, linear 7.7±1.8, MLP 7.9±1.6 — **VQKAN không thắng** ở bài toán gốc.
- [Fact p.4–5 Table 2–3] Scaling: d=12: 11.1±2.0 vs oracle-baseline 13.0±2.5 (p=0.017); d=16: 11.7±3.1 vs 15.0±2.0 (p=0.004); d=18: 16.3±3.5 vs 15.8±1.9 (p=1.0, thất bại).
- [Fact p.5] Kernel ridge với LOOCV (thêm sau): 11.2±3.5 (p=0.96 ở d=12), 13.7±3.2 (p=0.048 ở d=16), 14.4±2.7 (d=18). Ridge/CV-KAN chỉ 17.2/15.0; GP 17.0.
- [Fact p.7 Fig.4] Quét cỡ mẫu: N=20: VQKAN 10.2 vs 7.0/6.6 (baseline cổ điển tốt nhất); N=100: 9.5 vs KRR 3.2. Tác giả kết luận: lợi thế ở N=10 là "implicit regularisation of a low-capacity model … not an expressivity advantage".
- [Fact p.6] Toán tử được chọn: 53 XX, 50 XY, 31 YY, 30 YZ (2 qubit chiếm ưu thế).
- [Fact p.6–7] Nhiễu đến p2 = 0.03 không làm hỏng; IBM hardware chênh ≤ 0.28.
- [Fact p.10 App. A] Phân loại 2D: VQKAN 22.9±6.8 điểm sai (= majority vote), QNN 7.7, SVM 7.7.

## 6. Điểm mạnh
- [Fact/Interp] Pre-registration, seed ghép cặp, Holm, và **tự báo cáo kết quả âm** (N lớn, d=18, phân loại) — chuẩn mực phương pháp đáng sao chép.
- [Interp] Fig.4 là bằng chứng trực tiếp nhất trong tài liệu rằng "lợi thế small-n" của mô hình lượng tử-KAN biến mất khi n tăng và đối thủ được tune.

## 7. Điểm yếu / threats to validity
- [Interp] Baseline KRR được thêm hậu kiểm (post hoc) và ở d=12 đã ngang VQKAN; với tune tốt hơn (kernel cộng tính theo cặp, GA2M) khả năng cao cổ điển thắng cả d=16.
- [Interp] Target được chọn khớp cấu trúc readout ⇒ không phải bằng chứng cho bài toán có đồ thị tương tác chưa biết.
- [Interp] Metric tổng độ lệch tuyệt đối trên 50 điểm test, N=10 ⇒ phương sai rất lớn (độ lệch chuẩn ~20–35%).

## 8. Open problems (tác giả nêu)
- [Fact p.8] Tìm target mà cấu trúc Kolmogorov–Arnold nên thắng RBF; mở rộng sang phân loại.

## 9. Ý tưởng chuyển giao
- [Interp] Thiết kế n-sweep (N=10→100) là cách tốt nhất để phân biệt "implicit regularization" và "expressivity"; protocol pre-registration + seed ghép cặp + Holm.
- [Interp] Thống kê toán tử được chọn (XX/XY) gợi ý mô hình tự tìm số hạng 2-biến khi target có cấu trúc cặp — tương tự ý H-S05 nhưng ở mức toán tử.

## 10. Implication for KQML-Liver-Enhanced
- **RQ\*** [Interp]: L-058 là bằng chứng mạnh nhất rằng mọi lợi thế small-n của mô hình KAN-lượng tử có thể giải thích bằng **implicit regularization của mô hình dung lượng thấp**, không phải tương tác/entanglement. Vì vậy RQ\* phải có control "mô hình cổ điển dung lượng thấp, cùng support, được regularize tune trong inner CV"; nếu không, mọi Δ dương đều bị đọc như L-058.
- **H-S01** [Interp]: FourierLink tune (L2/spectral decay) là twin đúng; lợi thế của PQC (nếu có) nhiều khả năng là ràng buộc tham số (KQML chỉ ~14 tham số hiệu dụng — xem DEEP_READ_SYNTHESIS §0).
- **H-S05** [Interp]: L-058 chọn readout khớp target; với ILPD đồ thị chưa biết ⇒ phải ước lượng trong train fold, và so với GA2M/EBM trên cùng tập cặp.
- **Conj-2** [Interp]: không liên quan trực tiếp.
- **Baseline bắt buộc**: KRR/RBF-SVM tune bằng LOOCV hoặc inner CV; n-sweep; pre-registration và seed ghép cặp; báo cáo kết quả âm.
