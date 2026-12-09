# Research Question Registry (seed — mở rộng ở P5)

Trạng thái: `seed` = rút ra từ audit sơ bộ, chưa qua novelty check (P3.4).

| ID | Câu hỏi | Vì sao quan trọng | Gốc | Bằng chứng cần | Trạng thái |
|---|---|---|---|---|---|
| RQ\* | (trục trung tâm — xem Master Plan §1) | | PF-01/02 | | seed |
| RQ-01 | Khi PQC re-uploading đặt sau KAN, nó thay đổi lớp hàm thế nào so với KAN + Fourier link cổ điển cùng bậc? Có sự khác biệt nào ngoài tham số hoá (spectral bias, optimization dynamics)? | Xác định PQC có vai trò thật hay không | PF-02 | dequantization ladder, phổ học được | seed |
| RQ-02 | Với m qubit, encoding + đồ thị entanglement quyết định tập ANOVA interaction terms biểu diễn được như thế nào? | Cơ sở thiết kế mạch theo cấu trúc tương tác | PF-01 | Conj-2 + đo số | seed |
| RQ-03 | Topology khớp đồ thị tương tác thật có cải thiện sample efficiency/interaction recovery so với topology tuỳ ý và so với surrogate cổ điển? | Lợi ích đo được (α) | — | T-INT I2 | seed |
| RQ-04 | Chi phí dequantize hybrid KAN–PQC tăng thế nào theo m, encoding; có regime tabular ít mẫu nào mà surrogate kém hiệu quả? | Điều kiện lợi thế/không lợi thế | — | Th4 + thí nghiệm | seed |
| RQ-05 | Diễn giải nội tại của KAN còn giữ được không khi input là PCA/FA/LDA + biến đổi không đơn ánh? Cách nào để diễn giải trên feature gốc trung thực? | Claim interpretability của gốc | PF-05 | faithfulness tests | seed |
| RQ-06 | Bao nhiêu phần hiệu năng báo cáo trong literature ILPD/QML-liver đến từ lựa chọn protocol (split, threshold, loại dòng, resampling)? | Độ tin cậy lĩnh vực | PF-03/04/06/07 | P2.2 + P3.6 | seed |
| RQ-07 | Tín hiệu tương tác thật trong dữ liệu xét nghiệm gan có tồn tại và ổn định qua dataset không? | Quyết định trục T-INT có ý nghĩa lâm sàng | R-05 | P4.2 | seed |
| RQ-08 | Phân tách KAN main effects + module residual interaction có cải thiện identifiability của interaction (so với KAN 2 tầng tự do) không? | Interpretability có cơ sở | — | synthetic với ground truth | seed |
| RQ-09 | Class weighting + focal loss trong regime ít mẫu ảnh hưởng thế nào đến calibration và ngưỡng (PF-08)? | Reliability | PF-08 | P1.3, P2.2 | seed |
| RQ-10 | Kiến trúc nào trên Pareto frontier (AUROC, interpretability, params/qubits) cho tabular y sinh ít mẫu? | Practical value | — | P11 | seed |
| RQ-11 | PQC như *edge function* trong KAN (thay vì module sau KAN) có inductive bias khác Fourier-KAN cổ điển không? | Thiết kế Quantum-KAN thế hệ mới | prompt 6.5 | T-MECH | seed |
| RQ-12 | Có thể biến khung phân tích (dequantization + interaction structure) thành **giao thức đánh giá chuẩn** cho hybrid QML trên tabular không? | Contribution benchmark (γ) | — | P4 + P11 | seed |
