# Strategy E — Theory-first (Spectral/Functional) Research

## 1. Triết lý
Bắt đầu từ **toán học của lớp mô hình**: đặc trưng hoá hybrid KAN∘PQC như một lớp hàm, chứng minh các tính chất (biểu diễn, phổ, bậc tương tác, khả năng dequantize), rồi suy ra thiết kế và dự đoán kiểm chứng được. Thực nghiệm chủ yếu để kiểm tra dự đoán lý thuyết.

## 2. Mục tiêu
- O-E1: Định lý biểu diễn: KAN (spline) ∘ PQC re-uploading = KAN với **edge/link functions Fourier có ràng buộc**; mô tả tập tần số khả dĩ theo encoding.
- O-E2: Với PQC nhiều qubit: liên hệ **đồ thị entanglement + sơ đồ encoding** với tập *interaction terms* (functional ANOVA) mà mạch có thể biểu diễn (light-cone / interaction-order bounds).
- O-E3: Hệ quả thiết kế: chọn topology mạch từ đồ thị tương tác mục tiêu; điều kiện để PQC *không* dequantize hiệu quả bằng phương pháp cổ điển cùng ngân sách.

## 3. Quy trình
| # | Phase | Nội dung | Output |
|---|---|---|---|
| E0 | Init | env, KB | repo |
| E1 | Formalization | định nghĩa lớp hàm, ANOVA decomposition | Definitions |
| E2 | Literature (math) | Fourier PQC, dequantization, KAN theory | Prior-art (theory) |
| E3 | Propositions | phát biểu + chứng minh/counterexample | Theory notes |
| E4 | Predictions | dự đoán định lượng kiểm chứng được | Prediction list |
| E5 | Synthetic tests | kiểm chứng trên hàm có ground truth | Evidence |
| E6 | Design principles | topology-from-interaction-graph | Method sketch |
| E7 | Real-data check | ILPD + vài dataset | Validation |
| E8 | Paper | theory + experiments | Manuscript |

```mermaid
flowchart LR
E0-->E1-->E2-->E3-->E4-->E5-->E6-->E7-->E8
E5-.prediction fails.->E3
```

## 4. Cơ chế
RQ sinh từ cấu trúc toán; hypotheses = hệ quả của proposition; novelty phải kiểm tra kỹ vì phân tích Fourier của PQC là chủ đề đã được nghiên cứu nhiều.

## 5. Decision gates
- GE1 (sau E3): ≥ 1 kết quả lý thuyết *không tầm thường và chưa có trong literature* → tiếp; nếu chỉ tái phát biểu kết quả đã biết → chuyển sang dạng "corollary + empirical".
- GE2 (sau E5): dự đoán đúng trên synthetic → E6; sai → sửa lý thuyết.

## 6. Tài nguyên
Compute rất thấp; thời gian tư duy/kiểm tra chứng minh cao; cần kiểm tra chứng minh độc lập (rủi ro sai sót).

## 7. Deliverables
Definitions, propositions + proofs, predictions, synthetic validation, design principles.

## 8. Contribution tiềm năng
Hiểu biết lý thuyết về hybrid KAN–PQC; nguyên lý thiết kế tổng quát. Đột phá cao nếu kết quả mới; rủi ro novelty cao.

## 9. Ưu điểm
Chiều sâu toán học; tổng quát hoá; rẻ compute.

## 10. Hạn chế, rủi ro, failure modes
- Rủi ro trùng prior art (Fourier series view, classical surrogates đã có).
- Khoảng cách theory → hiệu năng thực tế trên dữ liệu lâm sàng nhiễu.
- Ít ứng dụng trực tiếp; reviewer biomedical ít quan tâm.
- Chứng minh do agent tạo cần kiểm tra cẩn thận; nguy cơ "định lý trang trí" (mục 6.4 prompt cấm).
- Failure mode: kết quả đúng nhưng tầm thường.

## 11. Tận dụng & mở rộng
Tận dụng PF-02 (hybrid gốc = KAN + Fourier link) làm ví dụ đầu tiên; mở rộng thành lý thuyết cho cả lớp quantum-classical hybrid.
