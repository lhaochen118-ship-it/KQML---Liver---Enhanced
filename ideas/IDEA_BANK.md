# Idea Bank (seed — P5 mở rộng tới 50–100 ý tưởng có chiều sâu)

Trạng thái `seed`: chưa novelty check. Template đầy đủ (problem, gap, core idea, motivation, intuition, mechanism, contribution, related work, novelty risk, feasibility, failure conditions, reviewer objections) điền ở P5.2.

| ID | Ý tưởng | Cơ chế đề xuất | Contribution tiềm năng | Novelty risk | Feasibility |
|---|---|---|---|---|---|
| I-01 | **Dequantization ladder** như công cụ chuẩn: thay PQC bằng chuỗi surrogate (exact Fourier → RFF → MLP → identity) để định vị đóng góp | Fourier view của PQC | protocol + insight (β/γ) | M (L-006/007/008) | cao |
| I-02 | **Interaction-structured entanglement**: suy đồ thị tương tác (EBM/H-statistic/KAN) rồi đặt cổng 2-qubit chỉ trên cạnh của đồ thị | light-cone giới hạn interaction terms | method (α) | M–H | trung bình |
| I-03 | **KAN-main + PQC-residual** có ràng buộc ANOVA (trực giao hoá residual với main effects) | identifiability | method + interpretability | M | trung bình |
| I-04 | **Quantum variational edge functions** trong KAN với điều khiển phổ (chọn tập tần số qua encoding scaling) | PQC = trig poly có cấu trúc hệ số | method (α/β) | H (có thể đã có Quantum-KAN tương tự) | trung bình |
| I-05 | **Interaction-order bound** cho PQC theo encoding/light-cone → công cụ dự đoán mạch nào biểu diễn được bậc tương tác nào | Conj-2 | theory | M–H | cao |
| I-06 | **Synthetic interaction benchmark** cho QML/KAN tabular với ground truth ANOVA + adversarial tasks | — | benchmark (γ, hỗ trợ α/β) | M | cao |
| I-07 | **Faithful feature-space interpretation** cho pipeline có projection (PCA/FA/LDA): diễn giải qua hàm hợp + kiểm tra faithfulness | chain rule / functional decomposition | interpretability method | M | cao |
| I-08 | **Spectral-bias probing**: PQC re-uploading có thiên vị tần số thấp mạnh hơn Fourier layer cổ điển cùng tham số? | phân phối hệ số Fourier ở init (quan sát E001) | phenomenon + theory | M | cao |
| I-09 | **Quantum-inspired classical model**: Fourier-KAN với cấu trúc tương tác học được, dùng làm phương pháp nếu β | dequantization | method (β) | M–H | cao |
| I-10 | **Re-evaluation protocol cho clinical tabular QML** (ILPD + liver datasets), định lượng inflation | — | benchmark/negative (γ) | L–M | cao |
