# L-031 — Casas & Cervera-Lierta, "Multidimensional Fourier series with quantum circuits" (Phys. Rev. A 107, 062612 (2023); arXiv:2302.03389v3)

| | |
|---|---|
| Mức đọc | **full** — toàn văn PDF arXiv v3 (19 trang, gồm phụ lục) |
| Quy ước | [Fact p.X §Y] / [Interp]; trang = trang PDF arXiv |

## 1. Câu hỏi
[Fact p.1–2 §I] Mạch lượng tử (qudit/qubit) cần cấu trúc và số tham số thế nào để biểu diễn **chuỗi Fourier đa biến** bậc D theo M biến?

## 2. Formulation / kiến trúc
- [Fact p.3–7 §II–III] Các ansatz: **Line** (mọi biến trên một qudit, tuần tự), **Parallel** (mỗi biến một qudit, có entangling processing), **Mixed**, **Super-parallel**.
- [Fact p.3] Điều kiện bậc tự do: số tham số N_p ≥ ν = (2D+1)^M hệ số (đếm số hệ số cần điều khiển).

## 3. Giả định
- [Fact] Encoding Pauli/qudit chuẩn, khối processing trainable, observable cố định.

## 4. Định lý / mệnh đề
- [Fact p.4 §II; App. E p.15] "If single-qudit gates are used in the processing steps … a product of M one-dimensional Fourier series is generated. Therefore, entanglement must be included in the processing gates to obtain a genuine multidimensional series." [Interp: đây là chiều **cần** (necessity) của "không entanglement ⇒ hàm tách (tích)"; kết hợp với observable tổng của các Z cục bộ thì thành hàm cộng tính.]
- [Fact p.3–7] Đếm bậc tự do cho từng ansatz; Line ansatz trên 1 qudit không đủ bậc tự do khi M tăng.

## 5. Thực nghiệm
- [Fact p.7 Fig.5] Fit chuỗi Fourier 2 chiều ngẫu nhiên: Line ansatz đạt 38.53%, Parallel 95.63% (thước đo fit theo bài).
- [Fact p.8 Conclusion] Mô hình single-qudit bị giới hạn; các ansatz Line/Parallel/Mixed có inductive bias về hàm băng hạn chế; tác giả gợi ý so sánh với surrogate cổ điển.

## 6. Điểm mạnh
- [Interp] Phát biểu rõ "entanglement cần thiết cho chuỗi đa biến thực sự" — tiền đề của chiều cần trong Conj-2 và là phản ví dụ cho claim (a) của L-038.

## 7. Điểm yếu / threats to validity
- [Interp] Đếm tham số (điều kiện cần) không đảm bảo **reachability** (đủ); không có cấu trúc đồ thị/light-cone; target ngẫu nhiên đầy đủ phổ, không có cấu trúc ANOVA thưa.

## 8. Open problems (tác giả nêu)
- [Fact p.8] Thiết kế ansatz hiệu quả hơn cho chuỗi đa biến; so sánh với phương pháp cổ điển.

## 9. Ý tưởng chuyển giao
- [Interp] Thay vì cần đủ (2D+1)^M hệ số, target có ANOVA thưa (chỉ một số tập S) chỉ cần các hệ số có support ⊆ S — kết hợp với light-cone (Conj-2) cho phép đếm tham số **theo đồ thị**, một ý tưởng thiết kế chưa thấy trong L-031.

## 10. Implication for KQML-Liver-Enhanced
- **Conj-2** [Interp]: chiều cần "không entangling ⇒ không có số hạng chéo" đã có trong L-031 (p.4, App. E) và L-038/L-037 ⇒ chiều cần của Conj-2 là **đã biết** (đúng như NOVELTY_CHECK). Chiều đủ (generic) và dạng đồ thị/độ sâu chưa có ở L-031.
- **RQ\*** [Interp]: không trực tiếp; nhưng gợi ý (Conclusion) so với surrogate cổ điển = B5.
- **H-S05** [Interp]: bảng đếm bậc tự do theo đồ thị (số tham số ≥ số hệ số admissible) là kiểm tra cần trước khi train topology.
- **Baseline bắt buộc**: separable (single-qubit processing) ansatz làm control "không tương tác" (B6); Fourier surrogate restricted-support (B5).
