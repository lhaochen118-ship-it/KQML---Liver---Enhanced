# L-059 — Wakaura, "Quantum Kolmogorov–Arnold networks are classically reproducible at their attained accuracy, and a discrete-logarithm encoding need not be…" (Research Square preprint rs-10200068/v2, đăng 20-10-2026, **chưa bình duyệt**)

| | |
|---|---|
| Mức đọc | **full** — toàn văn PDF v2 Research Square (10 trang; p.1 là trang bìa Research Square, nội dung bài từ p.2) |
| Quy ước | [Fact p.X] / [Interp]; trang = trang PDF (gồm trang bìa). Tiêu đề đầy đủ (bị cắt "…" trong registry) xem trang bìa PDF. |

## 1. Câu hỏi
[Fact p.2 abstract/§1] Các biến thể Quantum KAN (QKAN) có thực sự cần máy tính lượng tử hay có thể mô phỏng cổ điển hiệu quả (dequantize), xét theo entanglement (OSEE, bond dimension χ) của mạch được train?

## 2. Formulation / kiến trúc
- [Fact p.2–3, R1] Chebyshev amplitude-encoded QKAN **chính xác là cổ điển** (dequantize đúng).
- [Fact p.3–4 §2] VQKAN proxy: encoding R_y(arccos x), L = 2 lớp re-uploading, ⟨Z⟩ đo được điều khiển góc spline, CRy all-to-all; readout Σ_k Z_{2k−1}Z_{2k}; target: tanh của tổng sin theo cặp.
- [Fact p.4] Đại lượng: OSEE chuẩn hoá S/(n/2); χ_need (bond dimension cần để đạt sai số ε) so với χ_max.

## 3. Giả định
- [Fact p.4 §2.4 caveats] Mô hình **proxy** (không phải VQKAN gốc); **không có baseline KAN cổ điển khớp**; n ≤ 14 (Limitations p.9).

## 4. Kết quả (đánh số R1–R7 theo bài)
- [Fact p.4] Tham số ngẫu nhiên: volume-law, S/(n/2) tăng từ 0.50 (n=4) lên 0.88 (n=14).
- [Fact p.4–5] Sau train: held-out R² chỉ +0.14/+0.27 (n=6) và +0.12/+0.03 (n=8) — mô hình học kém; χ_need nhỏ (1.7–4.5), tỉ lệ χ_need/χ_max = 0.29, 0.24, 0.14; nhưng ở ε = 10^−2 cố định, tỉ lệ 0.90/0.85/0.81 ⇒ tăng gần hàm mũ.
- [Fact p.5, R3] Nhiễu làm OSEE sụp ở p ≈ 0.05.
- [Fact p.5, R4] Readout toàn cục hoặc IQP map ⇒ barren plateau, Var ∼ 2^{−0.7n}.
- [Fact p.6, R5–R6] Kernel discrete-log đạt ≥ 0.99 accuracy, nhưng RBF cổ điển được cho toạ độ discrete-log đạt 0.97–1.00.
- [Fact p.6–7, R7] DL-KAN R² ≈ 1; linear ridge trên đặc trưng DL đạt 0.96.
- [Fact p.9 Notes ref.[2]] Dẫn Shin, Teo, Jeong: χ ≤ M_t (cận bond dimension theo số lần re-upload/tham số) [chưa kiểm tại nguồn gốc → UNVERIFIED về phát biểu chính xác].

## 5. Điểm mạnh
- [Interp] Phân tách rõ: biến thể "amplitude" là cổ điển đúng; biến thể variational có entanglement thực khi ngẫu nhiên nhưng **sau train** chỉ cần χ nhỏ ở sai số lỏng — đúng câu hỏi "entanglement có được dùng không".
- [Interp] R5–R7: "lợi thế" luôn bị một mô hình cổ điển nhận cùng biểu diễn đặc trưng bắt kịp — đồng quan điểm L-004 §IV.A và L-038 (phase vs raw).

## 6. Điểm yếu / threats to validity
- [Fact p.4] Proxy model, không có KAN cổ điển khớp; [Interp] R² held-out rất thấp ⇒ kết luận về χ của mô hình *đã học tốt* là chưa có; preprint chưa bình duyệt, một tác giả.
- [Interp] χ_need ở ε nhỏ tăng gần mũ có thể phản ánh nhiễu của mô hình học kém hơn là cấu trúc hữu ích.

## 7. Open problems (tác giả nêu)
- [Fact p.9] n > 14, mô hình VQKAN gốc, baseline cổ điển khớp, phần cứng.

## 8. Ý tưởng chuyển giao
- [Interp] Đo entanglement (OSEE hoặc χ_need) **của mạch đã train** như chẩn đoán: nếu mạch KQML đa qubit sau train gần như tích (low χ), mọi "interaction contribution" đến từ các số hạng mà một surrogate cổ điển hạng thấp cũng biểu diễn được.

## 9. Implication for KQML-Liver-Enhanced
- **RQ\*** [Interp]: tăng mức bằng chứng rằng các QKAN thường cổ điển-mô-phỏng-được ở quy mô nhỏ; với KQML (1 qubit) điều này là tầm thường (PQCSim chính là mô phỏng). Với biến thể đa qubit (H-S05, ≤ 15 qubit), mạch luôn mô phỏng được bằng statevector; câu hỏi RQ\* do đó **không thể** là "lợi thế lượng tử tính toán" mà chỉ là "inductive bias của họ hàm".
- **Conj-2** [Interp]: R4 (readout toàn cục ⇒ barren plateau) củng cố lý do dùng readout cục bộ và light-cone nhỏ — đúng chiều thiết kế của Conj-2.
- **H-S05** [Interp]: báo cáo OSEE của mạch đã train cho topology khớp đồ thị vs ngẫu nhiên vs separable; nếu OSEE ≈ 0 thì entangler không được dùng.
- **Baseline bắt buộc**: cùng biểu diễn đặc trưng (latent KAN / phase) cho mô hình cổ điển (R5–R7); separable PQC; chẩn đoán entanglement sau train.
