# Hypothesis Registry

Seed hypotheses (`H-Snn`) từ audit sơ bộ — **tất cả: chưa kiểm chứng**. Đặc tả đủ 20 trường (mục Phase 7 prompt) sẽ hoàn thiện ở P5.4; dưới đây là các trường cốt lõi để không mất ý tưởng.

### H-S01 — PQC 1-qubit trong KQML-Liver có thể thay bằng Fourier link cổ điển cùng bậc mà không mất hiệu năng
- RQ: RQ-01. Cơ sở: Prop-1 (E001: output là trig poly bậc ≤ 14).
- Cơ chế dự kiến: lớp hàm trùng nhau; khác biệt chỉ đến từ tham số hoá/optimization.
- Alternatives: (a) tham số hoá PQC tạo regularization ngầm (hệ số Fourier bị ràng buộc) → PQC tốt hơn ở n nhỏ; (b) PQC khó tối ưu hơn → kém hơn.
- Null: AUROC(PQC) = AUROC(Fourier deg-14) (TOST margin 0.01).
- Thí nghiệm: P2.3(b), 20 seeds × 5×5 CV, ILPD (cả hai nhánh dữ liệu). Metrics: AUROC, Brier, train curves.
- Xác nhận: equivalence; Bác bỏ: chênh lệch có ý nghĩa (p<0.05, |Δ|>0.01).
- Implication nếu đúng: quantum trong bản gốc không cần thiết → động lực cho RQ-02/03 (m qubit); nếu sai: có cơ chế tham số hoá đáng nghiên cứu (I-08).

### H-S02 — Hiệu năng gốc chủ yếu là artifact của ngưỡng/protocol, không phải năng lực phân biệt
- RQ: RQ-06. Bằng chứng sơ bộ: PF-04 (AUC 0.70 < LR 0.815 cùng split; spec 0.33).
- Null: KQML-Liver không kém LR về AUROC dưới repeated CV.
- Thí nghiệm: P2.2, P2.4. Xác nhận: LR ≥ KQML-Liver với CI không chồng/ kiểm định có ý nghĩa.

### H-S03 — PQC re-uploading có spectral bias về tần số thấp mạnh hơn Fourier layer cổ điển cùng số tham số
- RQ: RQ-01, RQ-11. Quan sát gợi ý: biên độ hệ số Fourier ở init giảm nhanh theo k (E001).
- Alternatives: chỉ là hệ quả phân phối init; biến mất sau training; tương đương với Fourier layer có init/regularization phù hợp.
- Thí nghiệm: T-MECH M2 (target có nội dung tần số kiểm soát; đo tốc độ học theo tần số; so với Fourier layer với init khớp phổ).
- Implication: nếu đúng & không tái tạo được bằng init cổ điển → inductive bias thật; nếu tái tạo được → classical surrogate với init phù hợp (β).

### H-S04 — Tập ANOVA interaction terms biểu diễn được của PQC bị chặn bởi encoding + đồ thị entanglement (light-cone)
- RQ: RQ-02. Cơ sở: Conj-2. Thí nghiệm: T-INT I1 (Monte-Carlo functional ANOVA trên mạch ngẫu nhiên). Bác bỏ: tồn tại term ngoài light-cone khác 0.

### H-S05 — Topology khớp đồ thị tương tác cải thiện sample efficiency so với topology không khớp và all-to-all
- RQ: RQ-03. Alternatives: lợi ích chỉ do ít tham số hơn (regularization) → kiểm soát bằng surrogate cổ điển cùng cấu trúc tương tác (I-09).
- Thí nghiệm: T-INT I2, synthetic, n ∈ {50,…,800}.

### H-S06 — Interaction tín hiệu trong dữ liệu liver công khai là yếu; phần lớn tín hiệu là additive
- RQ: RQ-07. Thí nghiệm: P4.2 (EBM pairwise gain, H-statistic, permutation). Implication nếu đúng: T-INT dùng synthetic + dataset tabular giàu interaction; liver là case study (trigger T2).

### H-S07 — Diễn giải trên feature gốc của bản gốc không trung thực (unfaithful) do projection + `x·cos x`
- RQ: RQ-05. Thí nghiệm: P1.2 + faithfulness (deletion/insertion) so với EBM/SHAP trên LR.

### H-S08 — Kết hợp class weights 13:1 + focal α=0.3 + không early stopping tạo xác suất lệch (miscalibrated) và ngưỡng 0.5 thiên lệch
- RQ: RQ-09. Thí nghiệm: P1.3/P2.2 (reliability diagrams, ECE theo epoch).

## Cập nhật trạng thái 2026-12-09 (P2.5)
- H-S01: **inconclusive at pre-specified margin (0.01)**; không phát hiện khác biệt (−0.014 [−0.046, +0.018]); tương đương ±0.05 post hoc (F-011).
- H-S02: **xác nhận** (F-010).
- PF-09/F-006: hiệu ứng đo được ≈ 0 (C03 ≡ C00 trong ±0.02).
- H-N01 (mới, E014): "overfit epoch cuối tăng theo bậc tần số r của link" — **bác bỏ** dạng dose-response; thay bằng H-N02 (chưa kiểm chứng): tính tuần hoàn/không đơn điệu của link gây overfit (F-012).
- H-S06: chưa kiểm chứng (E021 chưa chạy).

## Dependency (sơ bộ)
H-S02 → (độc lập) ; H-S01 → H-S03 → H-S05 ; H-S04 → H-S05 ; H-S06 → phạm vi H-S05 trên dữ liệu thực ; H-S07, H-S08 độc lập.
