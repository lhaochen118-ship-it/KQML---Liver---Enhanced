# P3.3 — Deep Read Synthesis: định vị RQ\* và Conj-2 sau khi đọc toàn văn

| | |
|---|---|
| Ngày | 2026-12-09 |
| Phạm vi | 12 công trình đọc toàn văn: L-004, L-008, L-030, L-031, L-037, L-038, L-039, L-050, L-051, L-053, L-058, L-059 (L-008: thân bài đầy đủ, phụ lục đọc lướt; L-053: thân bài + App. C). Ghi chú chi tiết: `literature/deep_reads/L-xxx_*.md` |
| PDF | Chỉ lưu ở scratch ngoài repo; không commit |
| Quy ước | [Fact] = có trang/mục trong deep-read tương ứng; [Interp] = suy luận của người đọc; [UNVERIFIED] = chưa kiểm tại nguồn |
| Đầu vào | `literature/NOVELTY_CHECK.md` (P3.4), `theory/THEORY_NOTES.md`, `hypotheses/HYPOTHESIS_REGISTRY.md`, `docs/RESEARCH_MASTER_PLAN.md` (RQ\* dòng 18), `src/kqml/models.py` (chỉ đọc) |

---

## 0. Phát hiện phụ trong lúc đọc (sơ bộ, chưa đăng ký thí nghiệm)

**[Cập nhật phiên chính: đã đăng ký và tái kiểm trên mạch PennyLane thật → E031, F-009]** **[Sơ bộ — kiểm tra số độc lập, chưa phải experiment đã đăng ký]** Link 1 qubit của KQML (14 × RX(z) xen 13 RY trainable, sau đó BasicEntanglerLayers 1 qubit = 2 RX trainable, đo Z — theo thứ tự cổng của `PQCSim`) có dạng

  g(z) = cos(φ₁+φ₂)·E(z) + sin(φ₁+φ₂)·O(z),

với E chẵn, O lẻ, cả hai là đa thức lượng giác bậc ≤ 14 do 13 góc RY xác định. Kiểm tra trên 5 lần rút tham số ngẫu nhiên (lưới 64 điểm): phần lẻ khi φ = 0 bằng 0 chính xác; sai số của phân tích trên ≤ 5.6e−16; |c_k| với k > 14 ≤ 2.1e−16. Script scratch (ngoài repo): `/tmp/claude-0/s/707484082049/scratchpad/p33/check/parity.py`.

Hệ quả [Interp]: (i) 2 RX cuối sụp thành **một** góc hiệu dụng ⇒ link có ~14 tham số hiệu dụng so với 29 hệ số của FourierLink; (ii) giải thích trực giác: RX(φ) sau RX(z) cuối = RX(z+φ) chỉ ở lớp cuối, **không** phải dịch pha z → z+θ toàn cục; (iii) đây là ràng buộc cấu trúc cụ thể mà H-S01 phải tính đến (thêm arm "FourierLink ràng buộc chẵn/lẻ + 1 góc trộn"). **Đề nghị phiên chính**: đăng ký thành experiment (ví dụ "E0xx_link_parity_check") và/hoặc chứng minh giải tích (đối xứng z → −z kết hợp liên hợp bởi Z), trước khi đưa vào THEORY_NOTES.

---

## 1. Bảng định vị (trục × công trình)

Ký hiệu: ✔ có/đáp ứng; ◐ một phần; ✘ không; — không áp dụng.

| Trục | L-004 | L-030 | L-031 | L-037 | L-038 | L-039 | L-053 | L-058 | L-059 | L-008 | L-050 | L-051 | **Dự án (mục tiêu)** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lớp hàm Fourier chính xác (phổ) | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✘ | ✘ | ✘ | ✘ | ✘ | ✔ (Prop-1, đã biết) |
| Quan hệ tham số ↔ hệ số / reachability | ◐ (đếm bậc tự do) | ✔ (1 qubit) | ◐ (đếm) | ✔ (1 lớp, generic) | ◐ | ✘ | ✔ (1 qubit, generic) | ✘ | ✘ | ✘ | ✘ | ✘ | ◐ (Prop-1c, §0) |
| Mức **ANOVA / interaction order theo tập feature** | ✘ | ✘ | ✘ | ✘ (vector tần số 2 biến) | ✔ | ✘ | ✘ | ✘ | ✘ | ✘ | ✘ | ✘ | ✔ (Conj-2) |
| Light-cone / support theo đồ thị | ✘ | — | ✘ | ✔ (1 vòng: {n}∪N(n)) | ✘ | ✘ | — | ✘ | ✘ | ✘ | ✘ | ✘ | ✔ (nhiều lớp) |
| Cổng giao hoán không mở rộng support ("đại số") | ✘ | — | ✘ | ✔ (Lemma 2, App. E.5) | ✘ | ✘ | — | ✘ | ✘ | ✘ | ✘ | ✘ | ✔ |
| Chiều đủ / genericity | ✘ | ✔ (1 qubit) | ✘ | ✔ (Cor.1, 1 lớp) | ✘ | ✘ | ✔ (Prop 2.3, 1 qubit) | ✘ | ✘ | ✘ | ✘ | ✘ | ✔ (nhiều lớp, theo S) |
| Re-uploading nhiều lớp + entangling | ✔ (phổ) | — | ✔ (đếm) | ✘ (App. F) | ✘ | ✔ (QNN baseline) | — | ✔ | ✔ | ✔ | ✘ | ✘ | ✔ |
| Hybrid KAN + lượng tử | ✘ | ✘ (hybrid chung, §4) | ✘ | ✘ | ✘ | ✘ | ✔ (1 qubit/cạnh) | ✔ | ✔ | ◐ (Dressed) | ✘ | ✘ | ✔ |
| Topology từ dữ liệu | ✘ | ✘ | ✘ | ◐ (đồ thị phần cứng, ω* từ DFT) | ◐ (chọn S joint) | ✘ | ✘ | ◐ (ADAPT chọn toán tử) | ✘ | ✘ | ✔ (tương quan **input**) | ✔ (phụ thuộc **input**) | ✔ (tương tác **target**) |
| Classical bar đầy đủ (GAM/GA2M/JOINT/surrogate) | ✘ | ✘ | ✘ | ✘ (constant + template QNN) | ✔ | ◐ (boosting, RFF) | ◐ (FourierKAN không regularize) | ◐ (KRR post hoc) | ◐ (RBF cùng feature) | ✔ (out-of-the-box, grid) | ✘ | ◐ (SVM không tune) | ✔ |
| Thống kê (seed ghép cặp, đa so sánh, pre-reg) | — | — | — | ◐ (Welch+Holm, 3 seed) | ✔ (CI bootstrap) | ✘ | ◐ (mean±std) | ✔ (pre-reg, Holm) | ✘ | ◐ | ✘ | ◐ (Holm, 1 split) | ✔ |
| Small-n tabular y sinh thật | ✘ | ✘ | ✘ | ✘ | ◐ (lập luận §8, không dữ liệu) | ◐ (B. Cancer trong 15 bộ) | ✘ | ✘ | ✘ | ✘ | ◐ (B. Cancer, 1 split) | ◐ (heart, 1 split) | ✔ (ILPD) |
| Kết luận về "lợi ích lượng tử" | — | cổ điển mô phỏng được | — | — | chỉ ở order ≥ 3, dense joint spectrum | surrogate ≈ QNN | "quantum-inspired" | implicit regularization | cổ điển tái tạo được | cổ điển thắng | (không baseline) | không thắng | (mở; prior âm) |

---

## 2. Khoảng trống còn lại của RQ\* sau khi đọc toàn văn (đối kháng)

**Cố gắng chứng minh gap đã đóng** [Interp]:

1. **Với KQML bản chạy (1 qubit) — gap đã đóng.** Prop-1 (= L-004; L-053 Thm 2.2(a)) + L-030 §4 ("the QNN serves as an activation function") + §0 ở trên: PQC là hàm **một biến** của latent z; theo nghĩa ANOVA đối với feature, đóng góp tương tác của nó là "hàm lượng giác ràng buộc của một latent đã trộn feature" — mọi tương tác đến từ KAN. Lợi ích nếu có chỉ có thể là regularization do ràng buộc tham số, và giải thích đó đã được L-053 (p.23, App. C) và L-058 (Fig.4 p.7) nêu và kiểm (với control yếu). ⇒ Nửa RQ\* cho KQML 1 qubit = **known**; H-S01 = replication với control tốt hơn.
2. **Với PQC đa qubit — khung đánh giá đã có.** L-038 đã đặt: functional ANOVA, interaction order, bar GAM/GA2M/JOINT, ablation entanglement ở encoding vs variational (+0.136 vs −0.004), tiên đoán cụ thể cho dữ liệu y tế (§8: refuse) và lập luận C5 (đồ thị thưa ⇒ twin cổ điển liệt kê được ⇒ thắng). L-037 có công cụ support/genericity (1 vòng). L-031 có chiều cần. L-050/L-051 có "topology từ dữ liệu" (kết quả âm). L-008/L-058/L-059/L-039: prior âm mạnh.
3. **Tìm xem ai đã làm đúng tổ hợp còn lại** — tìm 16+ truy vấn arXiv (querylog) và đọc toàn văn 12 bài: **không thấy** công trình nào (a) chứng minh support ANOVA cho re-uploading **nhiều lớp/nhiều vòng** entangling với genericity theo tập feature; (b) đặt entangler graph theo **đồ thị tương tác của target** ước lượng trong train fold và so với GA2M/JOINT/surrogate trên **cùng** tập tương tác; (c) đo interaction contribution của PQC đa qubit **bên trong hybrid KAN** ở small-n clinical tabular. Rủi ro chưa loại trừ: L-035 Wiedmann et al. (thuật toán phổ chính xác cho mạch bất kỳ; chỉ đọc abstract) và arXiv:2604.04292 "Circuit Harmonic Matrices" (Campbell, Del Debbio, Wallden; chỉ abstract, **chưa đăng ký** trong registry) có thể chiếm phần "tính support theo mạch" — phải đọc toàn văn trước P6.

**Gap còn lại (phát biểu chính xác)** [Interp]: *Với kiến trúc hybrid có pre-layer **tách theo feature** (mỗi feature → một qubit qua ánh xạ 1 biến) và PQC đa qubit re-uploading nhiều lớp với entangler theo đồ thị G, (i) đặc trưng tường minh tập ANOVA term khả đạt (generic) theo (G, độ sâu, số lần re-upload, quan hệ giao hoán), kèm cận bậc theo |S|; (ii) kiểm định thực nghiệm, so với bar cổ điển **khớp support** (GA2M/JOINT trên cùng tập S, Fourier surrogate giới hạn trên support khả đạt, FourierLink/KAN tune), liệu chọn G từ đồ thị tương tác của target có cải thiện sample efficiency hoặc interaction recovery ở small-n không.* Phần (i) là mở rộng có tính kỹ thuật của L-037 (App. F tự nhận chưa làm L > 1), giá trị ở mức **lemma + hệ quả thiết kế**; phần (ii) có prior **âm** (L-038 C5, sparse pocket: JOINT 0.968 vs QNN 0.758; L-051 heart; L-058 Fig.4) ⇒ đóng góp thực tế khả dĩ nhất là **audit/certification âm có cấu trúc** ("twin cổ điển khớp support giải thích toàn bộ"), không phải lợi thế.

**Ràng buộc kiến trúc mới phát hiện** [Interp]: Conj-2 như phát biểu (x_i chỉ trên qubit i) **không áp dụng** cho KQML (KAN [15,16,8,1] trộn mọi feature trước PQC). Mọi claim về tương tác/topology phải dùng biến thể pre-layer tách theo feature; nếu giữ KAN trộn, light-cone theo feature mất ý nghĩa.

**Đề xuất cho phiên chính (không tự sửa kế hoạch)**: tách RQ\* thành RQ\*-1q (đã trả lời → finding audit + H-S01) và RQ\*-mq (mở, hẹp, prior âm, thiết kế để kết quả âm vẫn công bố được). Đây là thay đổi phạm vi → cần người dùng duyệt (AGENTS.md).

---

## 3. Baseline / control bắt buộc

| ID | Baseline / control | Lý do (nguồn) |
|---|---|---|
| B1 | FourierLink bậc 14 tune L2/spectral decay trong inner CV; FourierLink ràng buộc (chẵn/lẻ + 1 góc trộn, §0); PQCSim | H-S01; L-053 App. C (FourierKAN không regularize), L-058 Fig.4 |
| B2 | KAN đơn; KAN + spline head; **cùng latent features** → head cổ điển (LR, spline, MLP nhỏ) | L-004 §IV.A p.9; L-008 Fig.14; L-030 §4 |
| B3 | KRR/RBF-SVM tune (LOOCV/inner CV), LR, HGB/LightGBM, TabPFN | L-058 (KRR bắt kịp), L-008, L-039 Table 1 |
| B4 | GAM (tần số học được), GA2M/EBM **giới hạn trên tập cặp của entangler**, JOINT trên các tập light-cone | L-038 (bar đầy đủ; thiếu JOINT ⇒ bar dừng ở 0.721) |
| B5 | Fourier surrogate trên lưới tần số nguyên **giới hạn trên support khả đạt**; RFF; (tuỳ chọn) NFS-lite | L-038 grid surrogate; L-039; L-037 App. B.3 least-squares bound |
| B6 | PQC separable (không entangler, cùng số tham số); topology ngẫu nhiên cùng số cạnh; all-to-all; **topology theo tương quan input** (kiểu L-050/L-051); ablation entangler ở encoding vs chỉ variational; ablation placement (Expose/Align) | L-008, L-031, L-037 Table 3, L-038 (+0.136 vs −0.004), L-050/L-051 |
| B7 | Audit "ANOVA term / hệ số reachable" bằng DFT ở tham số ngẫu nhiên, **trước khi train** | L-037 App. B.3 p.15 |
| B8 | Quét cỡ mẫu n (ví dụ 10→N đầy đủ) | L-058 Fig.4 (lợi thế biến mất khi n tăng) |
| B9 | Pre-registration, seed ghép cặp, Holm, paired bootstrap CI cho Δ so với **bar tốt nhất** | L-058, L-038 |
| B10 | Biểu diễn phase vs raw/PCA cho mọi mô hình | L-038 (PCA lanes vs phases), L-059 R5–R7 |
| B11 | Sàng lọc Tier-1 ILPD theo tiêu chí L-038 (interaction order, độ dày phổ joint) trước khi chạy lượng tử | L-038 §8 tiên đoán y tế "refuse" |
| B12 | Chẩn đoán entanglement của mạch **đã train** (OSEE/χ) | L-059 |

Mọi chọn lựa (đồ thị tương tác, ngưỡng, hyperparameter) phải trong train fold/inner CV (rủi ro thấy ở L-050: ngưỡng τ chọn theo dataset không nêu thủ tục).

---

## 4. Đính chính verdict trong NOVELTY_CHECK

| # | Mục NOVELTY_CHECK | Hiện trạng | Đề xuất đính chính | Căn cứ |
|---|---|---|---|---|
| C1 | §1 Prop-1c, đoạn [Interp] | "RX encoding + RY trainable tương đương (đổi cơ sở) thiết lập RZ/RY của L-030"; "2 RX trainable … chỉ dịch pha z → z+θ" | Đổi cơ sở X↔Z biến |0⟩ → |+⟩ và Z → X nên Lemma 1 L-030 **không chuyển trực tiếp**; 2 RX cuối **không** dịch pha toàn cục mà trộn phần chẵn/lẻ: g = cos φ·E + sin φ·O (sơ bộ, §0). Verdict Prop-1c giữ **partially known**, gần đóng bởi một phép tính nhỏ. | L-030 p.5; §0 |
| C2 | §2 mô tả L-037 | "Lemma 2: một vòng entangling giới hạn tần số ≤ deg(n)+1" | Lemma 2 (p.5) là hằng đẳng thức Ising: U†Z_nU = Z_n ⇒ entangler ngay trước readout **không có tác dụng**; trần deg(n)+1 là Cor.1(ii) (App. D.6). App. E.5 (p.31): mọi cổng 2 qubit trên cạnh tại n giữ support {n}∪N(n); iSWAP star cho c ≡ 0 còn √iSWAP thì không. | L-037 p.5, p.24–25, p.31 |
| C3 | §2 điểm (a) "light-cone đại số" và (b) "genericity" là "điểm có thể mới" | partially known | (a) **đã có trong L-037 cho 1 vòng** (Lemma 2 + ablation No Expose + App. E.5); (b) kỹ thuật chứng minh genericity (đa thức lượng giác nửa góc ⇒ khác 0 hầu khắp nếu khác 0 tại 1 điểm, Cor.1 / D.6) **chuyển nguyên** sang nhiều lớp ⇒ chiều đủ quy về dựng **một witness** cho mỗi S. Verdict Conj-2 vẫn **partially known**, nhưng gap hẹp hơn: chỉ còn nhiều lớp/nhiều vòng, mức ANOVA theo tập feature (1 qubit/feature), đặc trưng đóng theo (G, depth), cận bậc theo \|S\|, hệ quả thiết kế. Định vị: "mở rộng của L-037". | L-037 p.5–6, p.24–25, p.32 |
| C4 | §2 phạm vi Conj-2 | ngầm áp dụng cho dự án | Ghi rõ Conj-2 **không áp dụng** cho KQML (KAN trộn feature trước PQC); chỉ áp dụng cho pre-layer tách theo feature. | `src/kqml/models.py` (đọc), §2 |
| C5 | §2 mô tả L-038 | claim "mã hoá đa qubit adds the joint frequency" | Thêm cảnh báo: claim (a) của L-038 "per-qubit encoding ⇒ additive" **sai trong trường hợp tổng quát** (phản ví dụ RY⊗RY → CNOT → Z₂ cho cos φ₁ cos φ₂; L-031 p.4 và L-037 App. B.3 nhất quán với phản ví dụ). Tức là entangler variational **có thể** tạo số hạng chéo; L-038 thực nghiệm thấy nó không giúp (−0.004), nhưng đó là quan sát, không phải định lý. | `deep_reads/L-038_fourier_wall.md` |
| C6 | §0 / §3 dòng L-008 | "bỏ entanglement thường không kém" | Sắc thái: bỏ entanglement **làm giảm** DataReuploading và QBM; không ảnh hưởng DressedQuantumCircuit (gần KQML nhất). | L-008 p.15–17 Fig.12–13 |
| C7 | §1 dòng L-039 | "surrogate cùng support Fourier … tương đương QNN" | NFS **học** tần số trong [−L,L]^d (không cố định support); Fig.2: NFS ≈ QNN ≈ RFF; Fig.3: QNN nhìn chung tốt hơn ở quét width; không kiểm định thống kê, không khớp tham số. | L-039 p.4–7 |
| C8 | §3 RQ\* | partially known | Giữ **partially known** cho RQ\* tổng thể, nhưng ghi rõ: phần 1 qubit (KQML bản chạy) **đã trả lời** (L-004 + L-030 §4 + L-053 + L-058); phần đa qubit còn mở, hẹp, prior âm. | §2 |
| C9 | §4 topology từ đồ thị | partially known / novel-as-far-as-searched ở dạng cụ thể | Giữ nguyên; bổ sung: L-050 chỉ 3–4 feature, τ chọn không rõ thủ tục, không baseline cổ điển; L-051 heart AUC: SVM-RBF 0.903 ≥ CRY-P 0.900 ⇒ arm "đồ thị tương quan input" là control bắt buộc để tách khỏi "đồ thị tương tác target". | L-050 p.8–10; L-051 Table 18 |
| C10 | Ứng viên chưa đăng ký | — | Thêm arXiv:2604.04292 (Campbell, Del Debbio, Wallden, "Circuit Harmonic Matrices"; chỉ abstract qua arXiv API) vào registry ở bước kế tiếp; đọc toàn văn cùng L-035 trước P6 vì có thể chiếm phần "tính support theo mạch" của Conj-2. | querylog 2026-12-09 |

---

## 5. Hệ quả cho hypotheses (gợi ý, không sửa registry)
- **H-S01** [Interp]: kỳ vọng FourierLink tune ≈ PQC; nếu PQC thắng ở n nhỏ, kiểm tra bằng FourierLink ràng buộc (B1) và n-sweep (B8) trước khi diễn giải.
- **H-S05** [Interp]: prior âm (L-038 C5, L-050/L-051, L-008); cần kiến trúc pre-layer tách theo feature; arm đồ thị tương quan input; audit reachable term (B7) để giải thích bất kỳ khác biệt nào.
- **Conj-2** [Interp]: chứng minh theo Heisenberg picture (lan truyền support qua từng lớp, cổng giao hoán không mở rộng) + genericity bằng witness kiểu L-037 Cor.1; kiểm chứng bằng DFT ở tham số ngẫu nhiên.
