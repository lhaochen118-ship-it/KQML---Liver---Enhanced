# Strategy S — Evidence-gated Discovery-to-Method (Staged Synthesis) — **đề xuất chọn**

> Thiết kế *sau* khi so sánh A–E (xem `../RESEARCH_STRATEGY_COMPARISON.md`, `../RESEARCH_STRATEGY_REVIEW.md`).
> Không phải mặc định "Strategy C": S có **thứ tự bắt buộc** (nền bằng chứng trước), **trục khoa học cố định** (cơ chế đóng góp của PQC trong KAN, đặc biệt cho tương tác), và **cây kết quả định trước** để chịu được kết quả âm.

## 1. Triết lý
1. *Evidence before invention* (từ D): không phát triển phương pháp trên nền bằng chứng chưa sạch (PF-03, PF-04).
2. *Understand before design* (từ B + E): xác định PQC thật sự đóng góp gì (lớp hàm, phổ, bậc tương tác) và khi nào cổ điển tái tạo được.
3. *Design from principles* (từ A): phương pháp cuối được suy ra từ cơ chế đã xác nhận, không từ tìm kiếm kiến trúc mù.
4. *Adaptive allocation within stages* (từ C): trong Stage II, các track song song được phân bổ theo information gain; giữa các stage là gate cứng.

## 2. Câu hỏi khoa học trung tâm
> **RQ\*: Trong kiến trúc hybrid KAN–PQC cho dữ liệu dạng bảng ít mẫu, module lượng tử đóng góp lớp hàm/inductive bias nào — đặc biệt cho tương tác giữa thuộc tính — mà các thành phần cổ điển cùng ngân sách không tái tạo được; và có thể thiết kế mạch từ cấu trúc tương tác để biến đóng góp đó thành lợi ích đo được (sample efficiency, interaction recovery, interpretability) hay không?**

RQ phụ (khởi đầu; Phase P5 mở rộng): xem `../../research_questions/RESEARCH_QUESTIONS.md`.

## 3. Bốn Stage
```mermaid
flowchart TB
subgraph S1[Stage I — Foundation  ~ D]
P0[P0 Init]-->P1[P1 Deep audit]-->P2[P2 Reproduction & re-baseline]
P1-->P3[P3 Literature]
P2-->P4[P4 Datasets, protocol, synthetic suite]
P3-->P4
end
G1{{G1 Foundation gate}}
subgraph S2[Stage II — Discovery & Theory  ~ B+E, allocation ~ C]
P5[P5 Questions-Ideas-Hypotheses]-->P6[P6 Mechanism probing: T-MECH, T-INT, T-THEORY]
P6-->P7[P7 Iterative discovery loops]
P7-->P5
end
G2{{G2 Mechanism gate}}
subgraph S3[Stage III — Method convergence  ~ A]
P8[P8 Method design & screening]-->P9[P9 Mechanistic understanding of method]-->P10[P10 Consolidation & protocol lock]
end
G3{{G3 Method lock gate}}
subgraph S4[Stage IV — Confirmation & publication]
P11[P11 Confirmatory benchmark]-->P12[P12 Claims & adversarial review]-->P13[P13 Paper & submission]
end
S1-->G1-->S2-->G2-->S3-->G3-->S4
G2-.scenario γ.->P11
P12-.critical weakness.->P7
```

## 4. Cây kết quả định trước (pre-declared outcome tree)
| Kịch bản | Điều kiện (bằng chứng Stage II) | Contribution hướng tới |
|---|---|---|
| **α — Quantum có vai trò khả định** | Tồn tại regime (cấu trúc tương tác/phổ/n) mà PQC có topology khớp đồ thị tương tác vượt surrogate cổ điển cùng ngân sách, có ý nghĩa thống kê, tái lập | Phương pháp *interaction-structured hybrid KAN–PQC* + lý thuyết điều kiện lợi thế + bằng chứng đa dataset |
| **β — Dequantizable** | Mọi lợi ích PQC được tái tạo bởi Fourier/structured classical layer cùng ngân sách | Lý thuyết + phân tích dequantization của hybrid KAN–PQC; phương pháp *quantum-inspired* (Fourier/interaction-structured KAN cổ điển) nếu nó cải thiện interaction recovery/sample efficiency |
| **γ — Không có lợi thế mô hình** | Không biến thể nào vượt baseline mạnh (EBM/LR/GBDT) trên tiêu chí chính | Benchmark + protocol + negative results có hệ thống + insight cơ chế (fallback D) |

Kịch bản được xác định tại G2 bằng tiêu chí định lượng trong `../RESEARCH_DECISION_GATES.md`; không được chọn kịch bản theo mong muốn.

## 5. Tracks trong Stage II
| Track | Câu hỏi | Thí nghiệm lõi | Phân bổ khởi đầu |
|---|---|---|---|
| T-MECH | PQC trong KAN học hàm gì? spectral bias? | Dequantization ladder: PQC ↔ Fourier layer (cùng phổ) ↔ RFF ↔ spline link ↔ identity; phổ học được; 1→m qubit | 40% |
| T-INT | Topology entanglement ↔ tương tác biểu diễn được? | Synthetic suite có ground-truth ANOVA (bậc 1/2/3, sparse/dense, tần số); interaction recovery (H-statistic, Shapley interaction, mixed partials) | 40% |
| T-THEORY | Phát biểu chính xác & kiểm chứng | Representation propositions, interaction-order bound theo light-cone, counterexamples; đối chiếu literature | 20% |
Phân bổ cập nhật mỗi iteration theo information gain (quy tắc ở `../RESEARCH_WORKFLOW.md` §4).

## 6. Ưu điểm
- Nền bằng chứng sạch trước (giải quyết PF-03/04/06/07) → giảm rủi ro reviewer lớn nhất.
- Trục khoa học sắc, sinh ra trực tiếp từ audit (PF-01/02) → tránh "thêm module".
- Kết quả âm vẫn có đường tới contribution (β, γ).
- Synthetic suite + dequantization controls trả lời phản biện "quantum không cần thiết" ngay từ thiết kế.

## 7. Hạn chế & rủi ro (trung thực)
- Dài hơn D; Stage I tiêu tốn ~20–25% ngân sách trước khi có ý tưởng mới.
- Kịch bản β/γ có tiềm năng Q1 thấp hơn α; phụ thuộc chất lượng phân tích.
- Trục "interaction" có thể không xuất hiện trên dữ liệu lâm sàng thực (tín hiệu ILPD có thể gần additive) → cần dataset có tương tác thật (yêu cầu P4).
- Điểm số trong ma trận cho S thiên vị (S thiết kế sau so sánh) — đã ghi chú.
- Prior art về Fourier/dequantization PQC rất dày → novelty của T-THEORY phải được kiểm chứng sớm ở P3 (gate G1 có điều kiện riêng).

## 8. Tài nguyên
~80–250 CPU-giờ tổng cho Stage I–III trên máy hiện tại (4 CPU, 15 GB RAM); simulator ≤ 10–12 qubit; không cần GPU cho kịch bản chính. Chi tiết: `../RESEARCH_RESOURCE_PLAN.md`.

## 9. Tận dụng KQML-Liver & vượt ra ngoài
Dùng KQML-Liver làm (i) đối tượng tái lập, (ii) case study đầu tiên của phân tích cơ chế (hybrid 1-qubit = KAN + Fourier link), (iii) dữ liệu liver làm case study lâm sàng. Mở rộng ra: lớp hybrid KAN–PQC tổng quát, synthetic interaction benchmark, nhiều dataset y sinh/tabular.
