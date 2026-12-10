# Hypothesis Registry

Seed hypotheses (`H-Snn`) từ audit sơ bộ — **tất cả: chưa kiểm chứng**. Đặc tả đủ 20 trường (mục Phase 7 prompt) sẽ hoàn thiện ở P5.4; dưới đây là các trường cốt lõi để không mất ý tưởng.

### H-S01 — PQC 1-qubit trong KQML-Liver có thể thay bằng Fourier link cổ điển cùng bậc mà không mất hiệu năng
- RQ: RQ-01. Cơ sở: Prop-1 (E001: output là trig poly bậc ≤ 14).
- Cơ chế dự kiến: lớp hàm trùng nhau; khác biệt chỉ đến từ tham số hoá/optimization.
- Alternatives: (a) tham số hoá PQC tạo regularization ngầm (hệ số Fourier bị ràng buộc) → PQC tốt hơn ở n nhỏ; (b) PQC khó tối ưu hơn → kém hơn.
- **Trạng thái 2026-12-09: được hỗ trợ (equivalence, ILPD)** — E012 C01 vs C00 best_val: ΔAUROC −0.014 [90% CI −0.041, +0.012] (drop18), −0.002 [−0.042, +0.038] (keep18); TOST ±0.05 đạt. Alternative (a) chưa loại trừ ở n rất nhỏ (L-058) → kiểm bằng n-sweep + FourierLink ràng buộc parity (F-009). `reports/BASELINE_VERIFICATION_REPORT.md` §3.
- **Cập nhật 2026-12-10 (E044, F-014, development)**: PQC ≈ FourierLink đầy đủ/parity/MAP ở mọi n ∈ {50, 100, 200, full} trên 5 dataset (\|Δ\| ≤ 0.052, 0/60 khác biệt); TOST ±0.02 chưa đạt do power (NB bảo thủ) ⇒ hỗ trợ về hướng, chưa xác nhận hình thức. Alternative (a) (regularization ngầm có lợi ở n nhỏ) **không được hỗ trợ**: không trigger H-P02.
- Null: AUROC(PQC) = AUROC(Fourier deg-14) (TOST margin 0.01).
- Thí nghiệm: P2.3(b), 20 seeds × 5×5 CV, ILPD (cả hai nhánh dữ liệu). Metrics: AUROC, Brier, train curves.
- Xác nhận: equivalence; Bác bỏ: chênh lệch có ý nghĩa (p<0.05, |Δ|>0.01).
- Implication nếu đúng: quantum trong bản gốc không cần thiết → động lực cho RQ-02/03 (m qubit); nếu sai: có cơ chế tham số hoá đáng nghiên cứu (I-08).

### H-S02 — Hiệu năng gốc chủ yếu là artifact của ngưỡng/protocol, không phải năng lực phân biệt
- RQ: RQ-06. Bằng chứng sơ bộ: PF-04 (AUC 0.70 < LR 0.815 cùng split; spec 0.33).
- Null: KQML-Liver không kém LR về AUROC dưới repeated CV.
- Thí nghiệm: P2.2, P2.4. Xác nhận: LR ≥ KQML-Liver với CI không chồng/ kiểm định có ý nghĩa.
- **Trạng thái 2026-12-09: được hỗ trợ** — CV 5×5: C00 (`last`, như paper) kém LR −0.141 AUROC (drop18, p_Holm 0.011), −0.169 (keep18, p_Holm < 0.001); `best_val` kém −0.056/−0.074 (p 0.03/0.006, p_Holm 0.39/0.06). Accuracy/recall@0.5 của C00 không hơn majority classifier. Báo cáo: `reports/BASELINE_VERIFICATION_REPORT.md` §2.

### H-S03 — PQC re-uploading có spectral bias về tần số thấp mạnh hơn Fourier layer cổ điển cùng số tham số
- RQ: RQ-01, RQ-11. Quan sát gợi ý: biên độ hệ số Fourier ở init giảm nhanh theo k (E001).
- Alternatives: chỉ là hệ quả phân phối init; biến mất sau training; tương đương với Fourier layer có init/regularization phù hợp.
- Thí nghiệm: T-MECH M2 (target có nội dung tần số kiểm soát; đo tốc độ học theo tần số; so với Fourier layer với init khớp phổ).
- Implication: nếu đúng & không tái tạo được bằng init cổ điển → inductive bias thật; nếu tái tạo được → classical surrogate với init phù hợp (β).
- **Trạng thái 2026-12-10 (tổng hợp chuyển giao):** **chưa kiểm trực tiếp**; quan sát O-001 (biên độ hệ số ở init giảm từ 1.5e-1 (k=1) xuống 2.6e-6 (k=14)); prior phổ đưa vào MAP **không có tác dụng** trên dữ liệu thật (E044) ⇒ nếu có bias thì không quan trọng cho hiệu năng — bằng chứng: E001, E044.

### H-S04 — Tập ANOVA interaction terms biểu diễn được của PQC bị chặn bởi encoding + đồ thị entanglement (light-cone)
- RQ: RQ-02. Cơ sở: Conj-2. Thí nghiệm: T-INT I1 (Monte-Carlo functional ANOVA trên mạch ngẫu nhiên). Bác bỏ: tồn tại term ngoài light-cone khác 0.
- **Trạng thái 2026-12-10 (tổng hợp chuyển giao):** **proved** (Thm N/C/T/T\*); 0/2280 vi phạm — bằng chứng: E030, E032, theory/.

### H-S05 — Topology khớp đồ thị tương tác cải thiện sample efficiency so với topology không khớp và all-to-all
- RQ: RQ-03. Alternatives: lợi ích chỉ do ít tham số hơn (regularization) → kiểm soát bằng surrogate cổ điển cùng cấu trúc tương tác (I-09).
- Thí nghiệm: T-INT I2, synthetic, n ∈ {50,…,800}.
- Cập nhật 2026-12-09 (F-008): literature (L-008, L-051, L-058, L-059) làm prior nghiêng về **âm**; baseline bắt buộc: surrogate cổ điển (Fourier/GA2M) dùng cùng tập tương tác; kết quả âm được báo cáo như đóng góp (γ).

- Cập nhật 2026-12-09 (E040, F-011, thăm dò): dạng yếu (khớp > không khớp **trong họ PQC**) được hỗ trợ; dạng mạnh (PQC khớp > surrogate cổ điển cùng cấu trúc) **không được hỗ trợ** trên tương tác bậc 2 (EBM cùng cặp ≥ PQC). Bậc 3 (parity3): E041/E043 — Fourier twin cùng cấu trúc ≥ PQC (0.914 vs 0.887 ở n=200) ⇒ dạng mạnh cũng không được hỗ trợ ở bậc 3 (oracle structure). E045 (đồ thị học trên train, n-sweep, quy tắc khai báo trước): 0/21 ô có lợi thế PQC (F-012). E046 (twin trên reachable support), E047 (Fourier wall: CP low-rank đóng lại, F-013). **G2 (D-034): dạng mạnh không được hỗ trợ ⇒ kịch bản β.**
- **Trạng thái 2026-12-10 (tổng hợp chuyển giao):** dạng yếu (trong họ PQC) **hỗ trợ**; dạng mạnh (vượt surrogate cổ điển cùng cấu trúc) **không hỗ trợ** ở bậc 2, 3, k ≤ 5, oracle và không oracle — bằng chứng: E040–E047.

### H-S06 — Interaction tín hiệu trong dữ liệu liver công khai là yếu; phần lớn tín hiệu là additive
- RQ: RQ-07. Thí nghiệm: P4.2 (EBM pairwise gain, H-statistic, permutation). Implication nếu đúng: T-INT dùng synthetic + dataset tabular giàu interaction; liver là case study (trigger T2).
- **Trạng thái 2026-12-09: được hỗ trợ (sơ bộ)** — E020: không dataset liver nào có lợi từ pair terms (ILPD drop18 ΔAUROC −0.002 [−0.011, +0.007]; Hepatitis/Cirrhosis CI rộng; HCV ở trần). Trên 15 biến thể dataset chỉ DS-15 có tín hiệu (+0.033) và có thể là artifact (LR ≈ EBM-pair). Không mô hình có tương tác nào vượt LR (post-hoc). ⇒ trigger T2: T-INT dựa chủ yếu trên synthetic.
- **Cập nhật 2026-12-10 (E044, E050; dataset development uy tín DS-08/17/18/19):** được hỗ trợ mạnh hơn — LR class-balanced mạnh nhất 3/4 dataset; EBM/HGB/LCAM/AFLR không hơn LR (F-015); KAN-only > mọi link (F-014).

- Cập nhật 2026-12-09 (D-028/D-029): DS-15 đã bị loại (không uy tín đủ); trên các dataset còn giữ (ILPD, Cleveland, Mayo PBC, Heart Failure) không có dataset nào cho thấy tín hiệu tương tác (E020). Development mới (Colon, FLChain, Hungarian) chưa screening.
- Vòng P5 (2026-12-09): 24 hypothesis chi tiết H-P01..H-P24 ở `hypotheses/HYPOTHESES_P5_ROUND1.md` (tinh chỉnh H-S0x).

### H-S07 — Diễn giải trên feature gốc của bản gốc không trung thực (unfaithful) do projection + `x·cos x`
- RQ: RQ-05. Thí nghiệm: P1.2 + faithfulness (deletion/insertion) so với EBM/SHAP trên LR.
- **Trạng thái 2026-12-10 (tổng hợp chuyển giao):** **chưa kiểm** (lập luận: PCA/FA/LDA trộn mọi feature ⇒ shape function của KAN không thuộc về feature gốc nào) — bằng chứng: —.

### H-S08 — Kết hợp class weights 13:1 + focal α=0.3 + không early stopping tạo xác suất lệch (miscalibrated) và ngưỡng 0.5 thiên lệch
- RQ: RQ-09. Thí nghiệm: P1.3/P2.2 (reliability diagrams, ECE theo epoch).
- **Trạng thái 2026-12-10 (tổng hợp chuyển giao):** **một phần**: weighting thực ra gần như không hoạt động (F-006); ngưỡng 0.5 cho spec 0.335; calibration chưa đo riêng — bằng chứng: E011, E012.

## Dependency (sơ bộ)
H-S02 → (độc lập) ; H-S01 → H-S03 → H-S05 ; H-S04 → H-S05 ; H-S06 → phạm vi H-S05 trên dữ liệu thực ; H-S07, H-S08 độc lập.
