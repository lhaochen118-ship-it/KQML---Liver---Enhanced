# Strategy B — Scientific Discovery-driven Research

## 1. Triết lý
Contribution đến từ **hiểu biết mới về cơ chế**: hiện tượng nào thật sự xảy ra khi ghép KAN với PQC, vì sao, trong điều kiện nào. Kiến trúc cuối không cố định từ đầu; phương pháp hình thành từ phát hiện.

## 2. Mục tiêu
- O-B1: Đặc trưng hoá **lớp hàm** mà module PQC trong hybrid KAN–PQC thực sự học (phổ Fourier, bậc tương tác, spectral bias).
- O-B2: Xác định điều kiện (cấu trúc hàm mục tiêu, kích thước mẫu, nhiễu) mà module lượng tử *có/không* mang lại lợi ích so với surrogate cổ điển tương đương.
- O-B3: Rút ra nguyên lý thiết kế có thể kiểm chứng và chuyển thành phương pháp.

## 3. Quy trình
| # | Phase | Nội dung | Output |
|---|---|---|---|
| B0 | Init | env, KB | repo |
| B1 | Audit | PF-01..08 | Audit report |
| B2 | Exploratory experiments | probe trên ILPD + synthetic: thay PQC bằng Fourier/spline/identity; đo phổ học được; dequantization | Observation log |
| B3 | Unexpected observations | tổng hợp hiện tượng bất ngờ | Phenomena registry |
| B4 | Scientific questions | RQ từ hiện tượng | RQ registry |
| B5 | Deep hypotheses | giả thuyết cơ chế, phân biệt cạnh tranh | Hypothesis registry |
| B6 | Controlled experiments | synthetic benchmark có ground truth (bậc tương tác, tần số, n) | Evidence |
| B7 | Mechanistic understanding | can thiệp có kiểm soát | Mechanism report |
| B8 | Theoretical discovery | proposition/lemma từ quan sát | Theory notes |
| B9 | Novel method | nguyên lý → phương pháp | Method |
| B10 | Independent validation | dữ liệu thực khác | Validation |

```mermaid
flowchart LR
B0-->B1-->B2-->B3-->B4-->B5-->B6-->B7-->B8-->B9-->B10
B6-.new phenomena.->B3
B7-.contradiction.->B5
```
Research loop chính: B3→B4→B5→B6→B7→(B3).

## 4. Cơ chế
- RQ sinh từ **hiện tượng** (vd. PF-02: phổ Fourier suy giảm nhanh ở init → "PQC có spectral bias về tần số thấp mạnh hơn Fourier layer cổ điển cùng số tham số?").
- Hypotheses ở cấp cơ chế, luôn có giả thuyết thay thế (capacity, regularization, optimization dynamics).
- Thực nghiệm ưu tiên **information gain**: thí nghiệm phân biệt được ≥ 2 giả thuyết.
- Novelty: kiểm tra với literature về Fourier analysis của PQC, dequantization, spectral bias của NN/KAN.

## 5. Decision gates
- GB1 (sau B3): có ≥ 2 hiện tượng tái lập (≥ 5 seeds) chưa được giải thích bởi literature → tiếp; nếu không → chuyển trọng tâm sang benchmark/method.
- GB2 (sau B7): cơ chế được xác nhận bằng can thiệp → B8/B9; nếu cơ chế chỉ là "capacity" → báo cáo negative/dequantization result.
- Dừng hướng: hiện tượng biến mất khi kiểm soát confounder.

## 6. Tài nguyên
Rẻ: synthetic + simulator ≤ 8 qubit + dataset nhỏ; ước lượng 30–100 CPU-giờ cho B2–B7.

## 7. Deliverables
Phenomena registry, mechanism report, synthetic benchmark, theory notes, (tuỳ kết quả) phương pháp.

## 8. Contribution tiềm năng
"Hybrid KAN–PQC thật sự học gì?" — phân tích cơ chế + điều kiện lợi thế + nguyên lý thiết kế. Có giá trị cho cộng đồng QML/KAN kể cả khi kết quả âm với quantum.

## 9. Ưu điểm
Chống anchoring; khai thác negative results; khớp với điểm yếu đã phát hiện (PF-01/02); chi phí thấp; tri thức tích luỹ tốt.

## 10. Hạn chế, rủi ro, failure modes
- Có thể kết thúc với "analysis paper" thiếu method → khó Q1 ở venue ưu tiên phương pháp.
- Mở → dễ lan man; cần kỷ luật gate.
- Dữ liệu thực (ILPD) có trần hiệu năng thấp, nhiễu → hiện tượng trên synthetic có thể không chuyển sang thực.
- Ít giá trị ứng dụng lâm sàng trực tiếp.
- Failure mode: hiện tượng tìm được đã biết trong literature QML (Fourier/dequantization) → novelty thấp.

## 11. Tận dụng & mở rộng
Biến chính các điểm yếu của KQML-Liver thành câu hỏi khoa học; mở rộng ra lý thuyết hybrid models nói chung.
