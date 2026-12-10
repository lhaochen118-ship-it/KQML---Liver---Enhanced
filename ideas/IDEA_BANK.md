# Idea Bank — P5 vòng 1 (P5.2)

> **Cập nhật 2026-12-10:** file này viết ngày 2026-12-09 (trước E041–E050, review lý thuyết, D-028/D-029); trạng thái trong file có thể lỗi thời (vd. RQ-13..RQ-17 đã được E043/E045–E047 trả lời; Conj T\* đã proved dưới A1–A6; development = DS-08/17/18/19). Trạng thái cập nhật từng RQ/I-xx/CD: `handoff/PHU_LUC_DAY_DU.md` mục A–C; findings mới nhất: `findings/FINDINGS_REGISTRY.md` (tới F-015).

| | |
|---|---|
| Ngày | 2026-12-09 |
| Thay thế | bản seed I-01..I-10 (giữ nguyên ID, nội dung mở rộng theo template) |
| Template (Master Prompt V3.2, Phase 6) | Problem · Gap · Core idea · Motivation · Intuition (toán) · Mechanism · Contribution · Related work · Novelty risk · Feasibility · Failure conditions · Reviewer objections |
| Số ý tưởng | **53** (I-01..I-53). Dừng ở 53 vì các ý tưởng tiếp theo sinh ra trong vòng này là biến thể nhỏ (đã gộp; xem `NOVELTY_MATRIX_AND_RANKING.md` §4). |
| Divergent pass | **I-42..I-53, khối G** — ngoài trục RQ\* (đánh dấu ⟂). I-50, I-53 là "bán-divergent" (chuyển giao chéo lĩnh vực, có liên hệ gián tiếp với RQ\*). |
| Prior trung thực | F-010 (PQC 1 qubit bỏ được, KQML < LR), F-011 (EBM cùng cặp ≥ PQC khớp trên mọi family bậc 2), H-S06/E020 (không dataset thật có tín hiệu tương tác rõ; ca duy nhất DS-15 đã bị loại khỏi mọi vùng), F-008 (novelty hẹp). Kịch bản khả dĩ: β/γ. Ý tưởng được đánh giá theo giá trị **kể cả khi kết quả âm**. |
| Dữ liệu | chỉ: synthetic (test bed chính T-INT; exploratory seed 0–9, confirmatory 1000–1019 sau G3), DS-01 ILPD drop18 (exploratory), "development datasets" (hiện DS-08 + dataset thay thế đang thẩm định), "confirmatory datasets" (sau G3). Không ý tưởng nào dựa vào dataset đã loại. |

Ký hiệu: **Kịch bản** α/β/γ (G2). **Novelty risk** L/M/H (H = nhiều khả năng đã có). **Feasibility** gồm ước lượng CPU-giờ (từ E040: PQC 8–10 qubit, L = 2, không tune ≈ 20 s/fit ở n = 200, ≈ 90 s ở n = 1000; EBM 5–60 s; cổ điển tuyến tính < 1 s). **[Scratch]** = tính nhanh trong `ideas/scratch/`, không phải experiment đăng ký.

Mục lục theo khối: A (RQ\*-1q / T-MECH) I-01, I-08, I-11..I-14 · B (cấu trúc tương tác / T-INT) I-02, I-15..I-27 · C (phương pháp) I-03, I-04, I-09, I-28..I-32 · D (lý thuyết) I-05, I-33..I-36 · E (đánh giá/protocol, γ) I-06, I-10, I-37..I-39 · F (diễn giải/calibration) I-07, I-40, I-41 · **G ⟂ divergent** I-42..I-53.

---

## A. RQ\*-1q — audit link 1 qubit (T-MECH)

### I-01 — Dequantization ladder như công cụ chuẩn (seed, mở rộng)
- **Problem**: định vị phần đóng góp của module lượng tử trong một hybrid mà không phải tin vào lời kể của tác giả.
- **Gap**: L-053/L-058 so với một surrogate duy nhất, control yếu; không có "thang" chuẩn.
- **Core idea**: thay PQC lần lượt bằng chuỗi mô hình có lớp hàm lồng nhau: PQC → FourierLink ràng buộc parity (F-009) → FourierLink đầy đủ bậc 14 → spline link → linear head (identity) → bỏ hẳn KAN head (B2 cùng latent). Mỗi nấc chỉ bỏ một tính chất.
- **Motivation**: F-010 đã cho thấy C01/C02 tương đương C00 trên ILPD; ladder biến điều đó thành phương pháp tái sử dụng được.
- **Intuition**: nếu lớp hàm ℱ_PQC ⊂ ℱ_parity ⊂ ℱ_Fourier14 và hiệu năng không đổi dọc thang, thì đóng góp nằm ở phần chung (KAN), không ở phần riêng của PQC.
- **Mechanism**: so sánh ghép cặp theo fold; nấc đầu tiên gây mất AUROC > δ_R định vị tính chất cần thiết.
- **Contribution**: protocol + kết quả audit (γ); là nền cho I-37.
- **Related work**: L-006, L-007, L-039 (surrogate), L-053 (FourierKAN), L-058, L-008.
- **Novelty risk**: M (ý tưởng surrogate đã có; "thang lồng nhau + parity" là phần mới, nhỏ).
- **Feasibility**: cao; ~20–30 CPU-h (ILPD + development, 25 fold × 5 nấc × 4 n).
- **Failure conditions**: mọi nấc tương đương nhau (kết quả vẫn có giá trị: đóng RQ\*-1q) — "thất bại" thực sự chỉ khi CI quá rộng để kết luận TOST δ_R.
- **Reviewer objections**: "Hiển nhiên vì 1 qubit là cổ điển" → trả lời: chính vì hiển nhiên mà paper gốc vẫn claim; ladder đo nó chứ không giả định.

### I-08 — Spectral-bias probing của link re-uploading (seed, mở rộng)
- **Problem**: PQC re-uploading có học tần số thấp trước/mạnh hơn Fourier layer cùng tham số không?
- **Gap**: L-032, L-034, L-095 nêu spectral bias của QNN (mức abstract); chưa so với Fourier **có init/regularization khớp phổ**.
- **Core idea**: target 1-D (trên latent z) với phổ kiểm soát (một tần số k* ∈ {1..14}); đo tốc độ học hệ số k* theo epoch cho PQC, Fourier init ngẫu nhiên, Fourier init khớp phổ PQC (I-12).
- **Motivation**: O-001 (biên độ giảm nhanh theo k ở init); alternative (a) của H-S01.
- **Intuition**: gradient theo hệ số k của PQC tỉ lệ với đạo hàm đa thức lượng giác của tham số; ở init ngẫu nhiên phần lớn khối lượng ở k nhỏ.
- **Mechanism**: nếu bias biến mất khi Fourier được init khớp phổ → bias là do init/phân phối, không do lượng tử.
- **Contribution**: phenomenon + giải thích cổ điển (β).
- **Related work**: L-026, L-027, L-032, L-034, L-095, L-033.
- **Novelty risk**: M–H (spectral bias QNN đã được viết; điểm mới chỉ là control khớp phổ trong hybrid).
- **Feasibility**: rất cao (< 2 CPU-h, 1 qubit, không dữ liệu thật).
- **Failure conditions**: không thấy bias nào khác Fourier init ngẫu nhiên.
- **Reviewer objections**: "Kết quả trên target 1-D không chuyển sang bài toán thật" → gắn với I-11 (n-sweep thật).

### I-11 — FourierLink ràng buộc parity và control "số bậc tự do" (B1 mở rộng)
- **Problem**: PQC 1 qubit có ~14 bậc tự do trên một đa tạp độ đo 0 (F-009). Nếu nó thắng FourierLink 29 hệ số ở n nhỏ, đó là do **số bậc tự do** hay do **hình dạng đa tạp**?
- **Gap**: chưa ai tách hai giải thích; L-058 chỉ so với KRR.
- **Core idea**: 4 arm cùng KAN: (1) PQC 1 qubit (bản thực thi), (2) FourierLink đầy đủ 29 hệ số tune L2, (3) FourierLink cấu trúc cos φ·E + sin φ·O hệ số tự do, (4) FourierLink giới hạn trên **không gian con ngẫu nhiên 14 chiều** (control số bậc tự do), + (5) PQC bản cổ điển hoá chính xác (tích ma trận 2×2 — PQC 1 qubit **là** mô hình cổ điển).
- **Motivation**: alternative (a) của H-S01 là thứ duy nhất ngăn đóng RQ\*-1q.
- **Intuition**: nếu (4) ≈ (1) ≠ (2): số chiều quyết định; nếu (1) ≠ (4): hình dạng đa tạp (prior cụ thể) quyết định.
- **Mechanism**: n-sweep (B8) n ∈ {50, 100, 200, full} trong outer-train.
- **Contribution**: đóng RQ\*-1q với lời giải thích cơ chế (β/γ).
- **Related work**: L-030, L-053, L-058, L-004; F-009.
- **Novelty risk**: L–M (bộ control này chưa thấy trong literature).
- **Feasibility**: cao; KQML fit vài phút → ~25–35 CPU-h cho ILPD + development.
- **Failure conditions**: mọi arm tương đương ở mọi n (vẫn là kết luận) — nguy cơ thật: CI ở n = 50 quá rộng.
- **Reviewer objections**: "random subspace là control nhân tạo" → bổ sung arm (4') giới hạn bậc ≤ 7 (14 hệ số tự nhiên).

### I-12 — PQC như prior trên không gian hàm: so với Fourier prior khớp phổ
- **Problem**: tham số hoá PQC định nghĩa một phân phối hàm ở init; phân phối đó có là một prior hữu ích không thể bắt chước bằng regularization cổ điển?
- **Gap**: L-033 (redundancy/vanishing expressivity) phân tích phương sai hệ số; chưa ai dùng nó như prior so với Gaussian Fourier prior có phương sai theo tần số khớp.
- **Core idea**: (i) ước lượng Σ_k = Var[c_k] của link ngẫu nhiên; (ii) FourierLink với penalty Σ_k c_k²/Σ_k (MAP với prior khớp phổ); (iii) so sánh với PQC và FourierLink L2 thường.
- **Motivation**: O-001 + H-S03; nếu (ii) ≈ PQC thì mọi "regularization ngầm" đã dequantize.
- **Intuition**: penalty khớp phổ là xấp xỉ bậc hai của prior PQC; khác biệt còn lại = phần phi-Gaussian của prior (đa tạp, F-009).
- **Mechanism**: đo khoảng cách hàm học được; ΔAUROC theo n.
- **Contribution**: dequantization ở mức prior, không chỉ mức lớp hàm (β).
- **Related work**: L-033, L-032, L-095, L-058.
- **Novelty risk**: M.
- **Feasibility**: cao (< 10 CPU-h; Monte-Carlo 1 qubit rẻ).
- **Failure conditions**: Σ_k suy biến/phụ thuộc mạnh vào init → prior không định nghĩa ổn định.
- **Reviewer objections**: "prior ở init không phải prior sau train" → bổ sung so sánh động lực (I-13).

### I-13 — Khởi tạo khớp hàm: tách hình học tối ưu khỏi lớp hàm
- **Problem**: khác biệt PQC vs Fourier có thể đến từ landscape tối ưu chứ không từ lớp hàm.
- **Gap**: các so sánh hiện có dùng init độc lập ⇒ trộn hai nguồn.
- **Core idea**: khởi tạo FourierLink bằng **đúng hàm** của PQC ở init (chiếu hệ số), rồi huấn luyện cả hai với cùng optimizer; khác biệt quỹ đạo = do tham số hoá (Jacobian/NTK), không do điểm xuất phát.
- **Motivation**: F-005: C00 val loss nhỏ nhất ở epoch 18 nhưng train tới 223 → động lực tối ưu quan trọng với kết quả gốc.
- **Intuition**: gradient flow trong không gian hàm = K(θ)·∇L với K = J Jᵀ; PQC có K hạng ≤ 14, Fourier có K = I (29 chiều) ⇒ PQC học trong không gian con biến đổi theo θ.
- **Mechanism**: đo hạng/phổ của K theo epoch; so đường cong val.
- **Contribution**: phân tích cơ chế (β), công cụ cho RQ-18 ở bản nhiều qubit.
- **Related work**: L-009, L-045, L-097 (QNTK/covariance).
- **Novelty risk**: M.
- **Feasibility**: rất cao (1 qubit; < 3 CPU-h).
- **Failure conditions**: quỹ đạo trùng nhau ⇒ tham số hoá không quan trọng (kết quả vẫn dùng được).
- **Reviewer objections**: "chỉ áp dụng cho 1 qubit" → mở rộng ở I-19.

### I-14 — Head-swap trên latent KAN đóng băng (B2)
- **Problem**: đánh giá head (PQC vs cổ điển) khi representation **giống hệt**.
- **Gap**: C02 (bỏ PQC) huấn luyện lại toàn bộ ⇒ trộn khác biệt representation.
- **Core idea**: huấn luyện KQML đầy đủ, đóng băng KAN, thay head (PQC, FourierLink, spline, LR trên z) và chỉ fit lại head trong inner CV.
- **Motivation**: L-030 §4 ("QNN serves as an activation function"); L-008 Fig.14.
- **Intuition**: với z cố định, bài toán head là hồi quy logistic 1 biến; mọi head linh hoạt đủ sẽ gần như trùng.
- **Mechanism**: ΔAUROC giữa head; cùng fold.
- **Contribution**: bằng chứng gọn cho audit (γ).
- **Related work**: L-030, L-008.
- **Novelty risk**: L (đơn giản; giá trị là kiểm soát).
- **Feasibility**: rất cao (< 3 CPU-h).
- **Failure conditions**: head PQC tốt hơn có ý nghĩa — sẽ là phát hiện bất ngờ cần giải thích.
- **Reviewer objections**: "head fit lại trên z được tối ưu cho PQC" → thêm thứ tự ngược (train với Fourier head rồi swap sang PQC).

---

## B. RQ\*-mq — cấu trúc tương tác, topology (T-INT)

### I-02 — Interaction-structured entanglement (seed, cập nhật sau F-011)
- **Problem**: đặt cổng 2 qubit theo đồ thị tương tác của target.
- **Gap**: GAP-02 (L-050/L-051 dùng tương quan input).
- **Core idea**: đồ thị tương tác ước lượng (EBM FAST/H-statistic) → CZ trên cạnh; độ sâu L chọn sao cho graph ball phủ hyperedge (I-17); audit B7 trước train.
- **Motivation**: E040: matched ≫ mismatched trong họ PQC (+0.08…+0.44).
- **Intuition**: Thm N/C: ⟨Z_j⟩ phụ thuộc đúng B_G(j, r); topology khớp = không gian giả thuyết khớp.
- **Mechanism**: inductive bias cấu trúc (giảm không gian giả thuyết) — **giống hệt** cơ chế của GA2M giới hạn cặp (F-011).
- **Contribution**: sau F-011, chủ yếu là *thiết kế đúng cho đối chứng*, không phải phương pháp α (prior âm).
- **Related work**: L-050, L-051, L-099, L-037, L-038.
- **Novelty risk**: M–H.
- **Feasibility**: trung bình (xem I-16/I-22).
- **Failure conditions**: đã quan sát một phần: EBM cùng cặp ≥ PQC.
- **Reviewer objections**: "lợi ích là của cấu trúc, mạch chỉ là vật mang" — đây chính là kết luận F-011; ý tưởng chỉ còn sống như một arm trong I-15/I-22.

### I-15 — Twin cổ điển trên support khả đạt ("reachable-support twin certification")
- **Problem**: chứng nhận rằng mọi lợi ích của một PQC (với đồ thị G, độ sâu L) được tái tạo bởi một mô hình cổ điển có **cùng support ANOVA và cùng tập tần số**.
- **Gap**: L-038 dùng GAM/GA2M/JOINT nhưng không suy twin từ mạch; L-039 học tần số tự do; không ai dựng twin trực tiếp từ reachable set (Thm C/Thm T).
- **Core idea**: từ (G, L, encoding) tính reachable set R = {S : term S có thể ≠ 0} và tập tần số Ω_S; twin = hồi quy logistic (ridge/group-lasso) trên đặc trưng tensor-product Fourier ∏_{q∈S} {1, cos k u_q, sin k u_q} với S ∈ R. Bản oracle (G thật) và bản học (G trong inner CV).
- **Motivation**: F-011 bậc 2; [Scratch] parity3 (5 seed E040, cùng split/test): twin "main effects Fourier trên mọi feature + tensor K = 1 trên 3 feature của hyperedge" − pqc_matched = **+0.004** (n = 200; 4/5 seed dương) và **−0.002** (n = 1000) — tức ≈ nhau trong δ_S; twin chỉ trên 3 feature: +0.028 / +0.003…+0.005. Ngoại lệ parity3 của E040 nhiều khả năng là confound bậc (đúng như E041 được thiết kế để kiểm).
- **Intuition**: PQC với G, L sinh hàm trong span của {e^{iω·x} : supp ω ∈ R, |ω_q| ≤ L}; twin tuyến tính trên **đúng** span đó là bao lồi của lớp hàm PQC ⇒ về biểu diễn luôn ⊇ PQC; câu hỏi chỉ còn là thống kê (số đặc trưng vs n).
- **Mechanism**: twin ⊇ PQC về biểu diễn; ridge kiểm soát phương sai. PQC chỉ có thể thắng nếu số đặc trưng của twin ≫ n (→ I-21) hoặc prior PQC đặc biệt (→ I-20).
- **Contribution**: kết quả trung tâm cho β/γ: "certificate" tổng quát + công cụ; nối lý thuyết (Thm C) với thực nghiệm.
- **Related work**: L-038, L-039, L-006, L-007, L-040, L-035/L-036 (support), L-037.
- **Novelty risk**: M (tinh thần "classical surrogate" đã biết; dựng từ reachable set ANOVA của mạch nhiều lớp + so với PQC khớp topology là phần mới).
- **Feasibility**: rất cao về compute (cổ điển; số đặc trưng ≤ vài nghìn ở d ≤ 10, L = 2): ~3–6 CPU-h cho mọi family × n × seed 0–9; PQC đã có cho seed 0–4 (E040), seed 5–9 cần ~5 CPU-h.
- **Failure conditions**: số đặc trưng bùng nổ (support lớn, L lớn) ⇒ twin không fit được ⇒ chuyển sang I-20/I-21 (bản thân đó là thông tin).
- **Reviewer objections**: "twin dùng thông tin mạch (R) — không công bằng với baseline thông thường" → đúng, twin là **control cơ chế**, không phải baseline thực tế; báo cáo kèm EBM/HGB không thông tin mạch.

### I-16 — Học đồ thị tương tác trong inner CV (không oracle), kể cả hyperedge
- **Problem**: mọi lợi ích "topology khớp" của E040 dùng oracle; G2-α yêu cầu báo cáo không oracle.
- **Gap**: L-050 chọn ngưỡng không rõ thủ tục; không ai đo "giá của oracle" cho PQC so với cổ điển.
- **Core idea**: pipeline ước lượng G trên inner-train: (a) EBM FAST top-k cặp, (b) H-statistic trên HGB, (c) twin bậc 2 group-lasso, (d) cho hyperedge: test 3-way trên phần dư của mô hình bậc 2 (H³ hoặc twin bậc 3 trên ứng viên); chọn k bằng inner CV. Cùng G dùng cho **cả** PQC và twin/EBM.
- **Motivation**: E040: ebm_auto AP = 1.0 ở n = 1000 nhưng 0.57–0.76 ở n = 200; pqc_all2all phục hồi kém.
- **Intuition**: nếu ước lượng G là nút thắt, lợi ích topology bị chặn bởi recall/precision đồ thị; PQC có thể nhạy hơn với cạnh thừa (all2all kém) hay cạnh thiếu.
- **Mechanism**: đo AUROC theo chất lượng đồ thị (precision, recall) — đường cong "graph quality → performance" cho mỗi lớp mô hình.
- **Contribution**: thiết kế không oracle trung thực (yêu cầu G2-α(i)); RQ-14.
- **Related work**: L-012/L-013 (FAST), L-015 (H), L-017 (NID), L-084.
- **Novelty risk**: M.
- **Feasibility**: cao; chi phí chủ yếu PQC (xem I-22).
- **Failure conditions**: ở n nhỏ không phát hiện được hyperedge (3-way thuần không có tín hiệu bậc 2 — parity3 là ca khó nhất); đó là giới hạn cần báo cáo.
- **Reviewer objections**: "chọn đồ thị bằng EBM rồi so với EBM là vòng tròn" → dùng nhiều estimator, báo cáo riêng; G cố định trước khi fit mô hình cuối.

### I-17 — Thiết kế đồ thị phủ hyperedge bằng graph ball (combinatorial ball-cover)
- **Problem**: để mạch biểu diễn term bậc k trên tập S, cần S ⊆ B_G(j, r) cho một j; tam giác (E040 parity3) chỉ là một cách.
- **Gap**: chưa có quy tắc thiết kế tối thiểu số cạnh/độ sâu cho tập hyperedge cho trước.
- **Core idea**: bài toán: cho tập hyperedge H và độ sâu r, tìm G ít cạnh nhất sao cho ∀S ∈ H ∃j: S ⊆ B_G(j, r) và (Prop P2) không có vật cản GF(2) làm triệt tiêu term mục tiêu; đồng thời hạn chế term "thừa" (support ngoài H).
- **Motivation**: E040: all2all kém matched ⇒ support thừa có hại; ring-4 (D-022) ⇒ topology "đúng đồ thị" vẫn có thể triệt tiêu term.
- **Intuition**: star với tâm j phủ mọi S chứa j với r = 1; path phủ đoạn liên tiếp; trade-off cạnh ↔ support thừa.
- **Mechanism**: thiết kế tối ưu hoá rời rạc (ILP nhỏ, d ≤ 12).
- **Contribution**: design rule (lý thuyết ứng dụng) — có giá trị cho cả twin cổ điển (support twin = support mạch).
- **Related work**: L-037 (đặt cổng theo Fourier geometry), L-099.
- **Novelty risk**: M.
- **Feasibility**: cao (không dữ liệu; ILP nhỏ).
- **Failure conditions**: thiết kế tối ưu không khác heuristic "tam giác/clique" về hiệu năng.
- **Reviewer objections**: "chỉ có ích nếu PQC có lợi, mà F-011 nói không" → giá trị chính: cho twin và cho I-19 (phân tích support thừa).

### I-18 — Sửa topology theo audit (tránh zero GF(2))
- **Problem**: Prop P2: một số đồ thị làm main effect (hoặc term) triệt tiêu cấu trúc dù nằm trong light-cone.
- **Gap**: L-035 p.8 ghi nhận tần số mất không giải thích được; chưa ai đo hệ quả với học.
- **Core idea**: tạo target đặt trọng số lên term mà audit dự đoán bị triệt tiêu (ví dụ main effect qubit đối diện trên ring-4, CZ, L = 2) và so: topology bị cản trở vs topology "sửa" (thêm/bớt một cạnh hoặc thêm readout Rot) có cùng ball.
- **Motivation**: biến Prop P2 (novel-as-far-as-searched, D-025) thành hệ quả thực nghiệm (RQ-19).
- **Intuition**: term bị triệt tiêu ⇒ mô hình không biểu diễn được phần target đó ⇒ trần AUROC giảm đúng bằng tỉ phần phương sai của term.
- **Mechanism**: tiên đoán định lượng: AUROC trần tính được từ ground truth trừ term bị cản.
- **Contribution**: lý thuyết + thực nghiệm khép kín (β, đóng góp phụ).
- **Related work**: L-035, L-036, L-037.
- **Novelty risk**: M.
- **Feasibility**: rất cao (4–6 qubit; < 3 CPU-h).
- **Failure conditions**: optimizer "đi vòng" (term bị cản được bù bằng term khác tương quan) → zero lý thuyết không quan trọng thực tế.
- **Reviewer objections**: "target được dựng để khớp lý thuyết" → đúng, đây là mechanism probe; nêu rõ phạm vi.

### I-19 — Phân rã thất bại của all-to-all: phương sai vs tối ưu hoá vs vật cản
- **Problem**: E040: pqc_all2all < pqc_matched (−0.08…−0.25) dù support ⊇.
- **Gap**: chưa phân biệt 3 cơ chế (RQ-18).
- **Core idea**: 3 can thiệp: (a) **phương sai**: twin all-pairs (support của all2all) vs twin matched — nếu twin cũng mất tương tự ⇒ phương sai/cấu trúc; (b) **tối ưu hoá**: khởi tạo all2all từ nghiệm matched (thêm CZ = cổng không đổi? không — CZ không có tham số; thay bằng CPhase(γ) với γ init 0 trên cạnh thừa) và xem có trôi khỏi nghiệm tốt; đo chuẩn gradient; (c) **vật cản**: audit B7 xem term mục tiêu có bị triệt tiêu với đồ thị đầy đủ ở L = 2.
- **Motivation**: phân biệt "topology là inductive bias" với "topology là thủ thuật huấn luyện".
- **Intuition**: với CZ đầy đủ ở L = 2, ball = mọi feature ⇒ không gian giả thuyết đầy, ít mẫu ⇒ phương sai; nhưng cũng có thể landscape phẳng (L-009).
- **Mechanism**: CPhase(γ) cho phép nội suy liên tục giữa matched và all2all — một "đường đồng luân topology".
- **Contribution**: cơ chế (β); câu trả lời quyết định cho I-32.
- **Related work**: L-009, L-045, L-038 (encoding vs variational entangler).
- **Novelty risk**: M.
- **Feasibility**: cao (~8–12 CPU-h, 3 family × 2 n × 10 seed).
- **Failure conditions**: không can thiệp nào giải thích phần lớn khoảng cách.
- **Reviewer objections**: "CPhase(γ) thay đổi lớp mô hình" → báo cáo cả CZ cố định.

### I-20 — Twin low-rank (CP/TT) trên tensor hệ số Fourier theo đồ thị
- **Problem**: nếu support lớn, twin đầy đủ có (2K+1)^|S| đặc trưng; PQC có số tham số tuyến tính. Một twin cổ điển **hạng thấp** có khép khoảng cách đó không?
- **Gap**: L-043 (VQML ⊂ MPS), L-059 (QKAN tái tạo bằng TN), L-099 (không entangle ⇒ rank-một) — chưa áp vào tensor ANOVA theo đồ thị tương tác của target.
- **Core idea**: twin = Σ_j w_j ∏_{q∈B(j)} φ_{jq}(x_q) (CP rank-một mỗi ball, tức "tích hàm 1 biến"), mở rộng rank R và TT theo thứ tự trên G; so PQC cùng G, cùng số tham số.
- **Motivation**: phản biện mạnh nhất cho mọi claim α kiểu "Fourier wall" (I-21).
- **Intuition**: ⟨Z_j⟩ của mạch với entangler thưa có tensor hệ số "entanglement-rank" bị chặn; nếu R nhỏ đủ, twin hạng R có ít tham số hơn PQC.
- **Mechanism**: đo rank hiệu dụng của tensor hệ số PQC đã train (DFT trên lưới, SVD theo bipartition) rồi fit twin cùng rank.
- **Contribution**: dequantization có cấu trúc (β), nối với B12.
- **Related work**: L-043, L-059, L-099, L-083 (KA unit g(Σφ)), L-002.
- **Novelty risk**: M–H (TN dequantization đã biết; điểm mới là theo đồ thị tương tác target + ANOVA).
- **Feasibility**: trung bình (cài đặt CP/TT với L2, ~5–10 CPU-h).
- **Failure conditions**: twin low-rank khó tối ưu (non-convex) — cần nhiều init, khiến so sánh mất công bằng.
- **Reviewer objections**: "PQC cũng non-convex — cùng ngân sách tuning" → đúng, áp dụng prereg budget bằng nhau.

### I-21 — Bản đồ regime "Fourier wall" có kiểm soát
- **Problem**: tìm (hoặc bác bỏ) vùng (bậc k, tần số K, |S|, n) mà PQC hiệu quả mẫu hơn twin.
- **Gap**: L-038 lập luận và tiên đoán; chưa có quét có kiểm soát với twin đầy đủ + low-rank + n-sweep.
- **Core idea**: họ synthetic mới (exploratory, chưa dùng seed confirmatory): target = tích các nhân tử tần số K trên hyperedge kích thước k ∈ {2, 3, 4, 5}, nhúng trong d = 8–10 feature; quét n; so PQC (topology phủ hyperedge, I-17) vs twin đầy đủ vs twin low-rank vs HGB/MLP.
- **Motivation**: cửa sổ α trung thực duy nhất còn lại (RQ-15).
- **Intuition**: twin đầy đủ có (2K+1)^k đặc trưng/hyperedge; PQC ~O(kL) tham số; nhưng target tích là **rank-một** ⇒ twin rank-một (I-20) có O(kK) tham số — dự đoán: cửa sổ đóng khi có twin low-rank.
- **Mechanism**: phân biệt 3 lời giải thích cho bất kỳ lợi thế nào: số tham số, prior phổ, entanglement-rank.
- **Contribution**: kết quả âm có điều kiện rõ (γ/β) hoặc cửa sổ α hẹp, synthetic-only (α giới hạn).
- **Related work**: L-038, L-040, L-041, L-031.
- **Novelty risk**: M.
- **Feasibility**: trung bình (~40–80 CPU-h; d ≤ 10 statevector).
- **Failure conditions**: PQC khó train ở k ≥ 4 (barren/landscape) ⇒ không kết luận được về biểu diễn — vẫn ghi nhận.
- **Reviewer objections**: "family được thiết kế cho PQC thắng" → nêu trước (Master Prompt cấm thiết kế benchmark để tạo lợi thế) — đây là **stress test có cả adversarial tasks** cho mỗi phía.

### I-22 — n-sweep với ngân sách tuning bằng nhau (B8, test chính của H-S05)
- **Problem**: G2-α đòi sample efficiency ≤ 1/1.5 hoặc ΔAUROC ≥ δ_S qua ≥ 10 seed; E040 chỉ có n ∈ {200, 1000}, 5 seed, không tune.
- **Gap**: L-058 Fig.4 (lợi thế biến mất khi n tăng) — chưa có bản cho topology.
- **Core idea**: n ∈ {50, 100, 200, 400, 800, 1600} (prefix-nested), seed 0–9, PQC {learned, oracle, mismatched, all2all} vs {EBM auto, EBM matched, twin learned/oracle, HGB}, ngân sách tuning bằng nhau.
- **Motivation**: là thí nghiệm pre-register của H-S05.
- **Intuition**: lợi thế cấu trúc lớn nhất ở n nhỏ; nếu PQC không hơn twin ở n = 50–100 thì không ở đâu cả.
- **Mechanism**: đường cong học + tỉ lệ n để đạt cùng AUROC.
- **Contribution**: bằng chứng G2 (bất kỳ kịch bản nào).
- **Related work**: L-058, L-008.
- **Novelty risk**: L (thiết kế chuẩn; giá trị là bằng chứng).
- **Feasibility**: trung bình–cao: ~70 CPU-h (3 cấu hình tune) tới ~200 CPU-h (8 cấu hình); chạy Kaggle pool.
- **Failure conditions**: PQC không hội tụ ở n = 50 (val 10 mẫu) — cần quy tắc early-stop cố định.
- **Reviewer objections**: "ngân sách tuning nhỏ bất lợi cho PQC" → báo cáo độ nhạy theo ngân sách ở 1 family.

### I-23 — Entanglement của mạch đã train có giải thích hiệu năng sau khi kiểm soát support? (B12)
- **Problem**: claim "entanglement captures interactions" cần kiểm khi support cố định.
- **Gap**: L-059 đo entanglement thấp ở QKAN; chưa có phân tích có kiểm soát support.
- **Core idea**: đo OSEE/entropy bipartition của trạng thái trung bình theo dữ liệu cho mạch đã train; hồi quy ΔAUROC (PQC − twin) theo entanglement trong cùng (family, G).
- **Motivation**: phân biệt "entanglement" với "support" như nguồn lợi ích.
- **Intuition**: nếu twin cùng support đã đủ, entanglement chỉ là phương tiện tạo support.
- **Mechanism**: tương quan + can thiệp (giảm góc CPhase).
- **Contribution**: mô tả (γ), trả lời một reviewer objection kinh điển.
- **Related work**: L-059, L-043, L-046.
- **Novelty risk**: M.
- **Feasibility**: rất cao (hậu xử lý mô hình đã có; < 2 CPU-h).
- **Failure conditions**: entanglement biến thiên rất ít giữa run → không có tín hiệu.
- **Reviewer objections**: "tương quan ≠ nhân quả" → kèm can thiệp CPhase (I-19).

### I-24 — Entangler ở encoding vs ở variational trong hybrid
- **Problem**: L-038 thấy entangler ở encoding (+0.136) khác hẳn ở variational (−0.004).
- **Gap**: chưa kiểm trong mạch re-uploading nhiều lớp feature-separable với topology theo target.
- **Core idea**: ablation vị trí CZ: chỉ giữa các lớp encoding, chỉ trước readout (L-037 Lemma 2: không tác dụng), cả hai.
- **Motivation**: hiểu phần nào của mạch tạo support (Thm N: r = L hay L−1 tuỳ readout).
- **Intuition**: CZ trước readout giao hoán với Z ⇒ vô dụng (L-037 Lemma 2) — một sanity check lý thuyết có tiên đoán chính xác.
- **Mechanism**: dự đoán support theo Thm N/Cor N1 → kiểm.
- **Contribution**: sanity/mechanism (nhỏ).
- **Related work**: L-037, L-038.
- **Novelty risk**: H (L-037 đã có phần lớn).
- **Feasibility**: rất cao.
- **Failure conditions**: —.
- **Reviewer objections**: "đã biết" → dùng làm unit test của audit, không làm claim.

### I-25 — Dùng fANOVA của PQC đã train làm công cụ phát hiện tương tác
- **Problem**: PQC all-to-all có thể làm "detector" tương tác không cần biết trước đồ thị?
- **Gap**: —
- **Core idea**: fit PQC all2all, tính TII trên logit, xếp hạng cặp.
- **Motivation**: claim phổ biến trong QML.
- **Intuition**: detector tốt cần mô hình fit tốt; all2all fit kém (E040).
- **Mechanism**: —
- **Contribution**: (âm) đã có bằng chứng E040: AP 0.10–0.73 vs ebm_auto 1.0 ở n = 1000.
- **Related work**: L-017, L-012.
- **Novelty risk**: L.
- **Feasibility**: cao.
- **Failure conditions**: đã xảy ra (E040).
- **Reviewer objections**: — → **bị loại** (xem ranking §4), giữ như dòng kết quả âm trong I-37.

### I-26 — Đồ thị interventional vs conditional khi feature tương quan
- **Problem**: với feature tương quan (`correlated_pairwise`), tương tác không định danh được on-manifold; đồ thị ước lượng phụ thuộc định nghĩa.
- **Gap**: L-016, L-084 bàn định nghĩa; chưa ai xét hệ quả cho topology mạch.
- **Core idea**: so topology từ đồ thị interventional (ground truth) vs đồ thị conditional ước lượng; đo AUROC/recovery; thêm arm "topology theo tương quan input" (B6, kiểu L-050).
- **Motivation**: dữ liệu lâm sàng có cộng tuyến; artifact cộng tuyến là lý do nghi ngờ tín hiệu tương tác duy nhất từng thấy ở E020.
- **Intuition**: khi tương quan cao, cạnh "sai" theo định nghĩa interventional có thể tốt cho dự đoán.
- **Mechanism**: tách "đúng cấu trúc" khỏi "có ích cho dự đoán".
- **Contribution**: hiệu chỉnh cách đánh giá recovery (γ, phụ).
- **Related work**: L-016, L-084, L-050, L-051.
- **Novelty risk**: M.
- **Feasibility**: cao (~5 CPU-h).
- **Failure conditions**: khác biệt nhỏ hơn nhiễu seed.
- **Reviewer objections**: "chỉ một family synthetic" → quét ρ.

### I-27 — Ngân sách qubit < số feature: chọn/nén feature giữ cấu trúc tương tác
- **Problem**: dữ liệu thật có d > số qubit mô phỏng được; KAN nén feature → qubit phá light-cone theo feature (DEEP_READ C4).
- **Gap**: chưa có quy tắc "graph-aware feature selection" cho mạch.
- **Core idea**: so (a) KAN nén d → m, (b) chọn m feature theo main effect, (c) chọn theo đồ thị (giữ đỉnh của cạnh mạnh), trên `irrelevant_heavy` (40 feature).
- **Motivation**: điều kiện tiên quyết để RQ\*-mq áp dụng cho dữ liệu thật/hybrid KAN.
- **Intuition**: nén trộn feature làm mọi qubit phụ thuộc mọi feature ⇒ topology mất nghĩa.
- **Mechanism**: recovery đo trên input gốc (prereg §3.3).
- **Contribution**: design rule cho hybrid (β, phụ).
- **Related work**: L-079, L-080 (KAN tabular), DEEP_READ C4.
- **Novelty risk**: M.
- **Feasibility**: cao (~5–10 CPU-h).
- **Failure conditions**: mọi cách chọn tương đương vì EBM/HGB đã chọn tốt.
- **Reviewer objections**: "đây là feature selection thông thường" → giá trị nằm ở hệ quả cho light-cone.

---

## C. Phương pháp (ứng viên P8 nếu G2 cho phép)

### I-03 — KAN main effects + residual interaction module, ràng buộc ANOVA (seed, mở rộng)
- **Problem**: hybrid hiện tại để KAN và PQC cùng học mọi thứ ⇒ không định danh được ai học tương tác.
- **Gap**: L-084 (purification) chưa áp cho hybrid KAN.
- **Core idea**: f = Σ_i g_i(x_i) [KAN 1 tầng, additive] + r(x) với r bị chiếu trực giao lên phần bù additive (purification trong train); r = PQC (topology G) **hoặc** twin cùng G (control).
- **Motivation**: prompt §9 ví dụ "tách main khỏi interaction giảm gánh nặng biểu diễn của circuit".
- **Intuition**: PQC 8–10 qubit lãng phí năng lực cho main effects (E040: pqc_none ≈ ebm_add nhưng kém EBM ở n nhỏ) — giao main effects cho KAN.
- **Mechanism**: identifiability qua trực giao hoá (fANOVA).
- **Contribution**: kiến trúc có diễn giải; câu hỏi PQC vs twin trong residual vẫn là I-15.
- **Related work**: L-084, L-082 (KAAM), L-012.
- **Novelty risk**: M.
- **Feasibility**: trung bình (cài đặt purification theo batch; ~10–20 CPU-h).
- **Failure conditions**: purification bất ổn ở n nhỏ; recovery không hơn EBM.
- **Reviewer objections**: "đây là GA2M với residual lạ" → đúng nếu twin ≈ PQC; đóng góp lúc đó là β.

### I-04 — PQC làm edge function KAN có điều khiển phổ (seed)
- **Problem / Gap / Core idea**: thay B-spline bằng DR 1 qubit có scaling encoding để chọn tập tần số.
- **Motivation**: RQ-11.
- **Intuition**: edge 1 qubit = trig poly 1 biến (Prop-1) ⇒ tương đương Fourier-KAN có ràng buộc.
- **Mechanism**: như I-11 nhưng ở mọi cạnh.
- **Contribution**: thấp — L-053, L-054, L-058, L-059 đã làm và kết luận "quantum-inspired"/tái tạo cổ điển.
- **Related work**: L-053, L-054, L-058, L-059, L-064, L-067.
- **Novelty risk**: **H**.
- **Feasibility**: cao.
- **Failure conditions**: tương đương FourierKAN (dự đoán).
- **Reviewer objections**: "đã có DARUAN/QuIRK" → **bị loại** (ranking §4); phần còn giá trị gộp vào I-12 (prior).

### I-09 — Fourier-KAN cổ điển có cấu trúc tương tác học được (seed; ứng viên β)
- **Problem**: nếu β, cần một phương pháp cổ điển kế thừa insight.
- **Gap**: Fourier-KAN không có cấu trúc tương tác tường minh.
- **Core idea**: KAN tầng 1 additive Fourier + tầng tương tác: các node nhân (L-002) chỉ trên cạnh/hyperedge của đồ thị học trong inner CV (I-16).
- **Motivation**: quantum-inspired surrogate có cấu trúc.
- **Intuition**: twin I-15 nhưng tham số hoá như KAN (nén, diễn giải được bằng shape function).
- **Mechanism**: sparsity cấu trúc + Fourier basis.
- **Contribution**: phương pháp β (nếu vượt EBM ở ≥ 1 metric phụ; nếu không: γ).
- **Related work**: L-002, L-053, L-083, L-012.
- **Novelty risk**: M–H (KAN có multiplication node đã có).
- **Feasibility**: trung bình.
- **Failure conditions**: không vượt EBM/GA2M ở metric nào (dự đoán có khả năng — E040).
- **Reviewer objections**: "EBM đã đủ" — cần lợi thế cụ thể (order ≥ 3, sample efficiency) mới đáng.

### I-28 — Pre-layer KAN tách theo feature → qubit ("separable KAN–PQC")
- **Problem**: Conj-2/Thm C không áp dụng cho KQML vì KAN trộn feature trước PQC (DEEP_READ C4); muốn nghiên cứu RQ\*-mq **trong hybrid KAN–PQC** cần kiến trúc khác.
- **Gap**: chưa có hybrid KAN–PQC nào giữ cấu trúc ANOVA theo feature.
- **Core idea**: mỗi feature x_i → KAN 1 biến ψ_i(x_i) → góc encoding của qubit i (thay a·x + b của E040); entangler theo G; readout như E040.
- **Motivation**: làm cho "hybrid KAN–PQC" là đối tượng của câu hỏi, không chỉ PQC.
- **Intuition**: ψ_i 1 biến giữ support theo feature (Thm N vẫn đúng), nhưng mở rộng tập tần số (encoding phi tuyến ⇒ phổ không còn nguyên; L-036 companion `[UNVERIFIED]`).
- **Mechanism**: ψ_i học "frequency warping" cho từng feature.
- **Contribution**: kiến trúc cầu nối (α/β); twin tương ứng = twin I-15 trên ψ_i(x_i).
- **Related work**: L-053, L-094 (trainable frequency), L-037.
- **Novelty risk**: M.
- **Feasibility**: trung bình (~10–20 CPU-h pilot).
- **Failure conditions**: ψ_i chỉ học scaling tuyến tính (không khác E040).
- **Reviewer objections**: "khác KQML gốc" → đúng; nêu rõ là hybrid mới cho RQ\*-mq (D-020).

### I-29 — "Light-cone additive model" (LCAM): mô hình cổ điển theo graph ball
- **Problem**: readout Σ_j w_j⟨Z_j⟩ với ⟨Z_j⟩ phụ thuộc B_G(j, r) gợi ý họ mô hình f = Σ_j h_j(x_{B(j)}); có hữu ích như mô hình diễn giải được?
- **Gap**: GA2M giới hạn bậc 2; KA unit (L-083) không theo đồ thị.
- **Core idea**: h_j = mạng/boosting nhỏ hoặc Fourier tensor hạng thấp trên x_{B(j)}; G học trong inner CV; diễn giải bằng purification thành main + pair + hyperedge.
- **Motivation**: kênh β: insight lý thuyết → phương pháp cổ điển.
- **Intuition**: bậc tương tác cực đại = |B(j)|, điều khiển bằng đồ thị và r.
- **Mechanism**: inductive bias "tương tác cục bộ trên đồ thị".
- **Contribution**: phương pháp β nếu thắng GA2M trên family có hyperedge (mixed_messy, parity3) mà không thua ở bậc 2.
- **Related work**: L-083, L-002, L-012, L-014.
- **Novelty risk**: M (gần GA2M + JOINT của L-038).
- **Feasibility**: cao (~5–10 CPU-h).
- **Failure conditions**: ≈ HGB giới hạn feature (E041 hgb_matched) ⇒ không có gì mới.
- **Reviewer objections**: "chỉ là JOINT trên neighborhood" → đóng góp là quy tắc chọn neighborhood từ lý thuyết + đồ thị target.

### I-30 — Ràng buộc heredity (strong hierarchy) cho tương tác
- **Problem**: ở n nhỏ, ước lượng tương tác không có main effect tương ứng thường là nhiễu.
- **Gap**: chưa áp cho hybrid/topology design.
- **Core idea**: chỉ cho phép cạnh (i, j) nếu cả i, j có main effect đáng kể (strong) hoặc một (weak); áp cho đồ thị ước lượng của I-16, cho twin, cho PQC.
- **Motivation**: prompt §9: "hierarchical interaction constraints tăng phục hồi ở small data".
- **Intuition**: giảm không gian tìm kiếm C(d,2) → C(d_main,2).
- **Mechanism**: prior cấu trúc.
- **Contribution**: cải thiện recovery ở n nhỏ (nếu có); có adversarial test: xor_pairwise, parity3 (không main effect ⇒ heredity **phải** thất bại).
- **Related work**: L-012, L-084.
- **Novelty risk**: M–H (hierarchy là kinh điển trong thống kê).
- **Feasibility**: rất cao (< 3 CPU-h).
- **Failure conditions**: không cải thiện trên family có heredity.
- **Reviewer objections**: "đã biết" → chỉ là thành phần của I-16, không là đóng góp riêng.

### I-31 — Đối chứng cổ điển cùng bậc ≥ 3 làm chuẩn (KA unit, multiplication node, JOINT)
- **Problem**: E040 parity3 confound do EBM chỉ bậc 2.
- **Gap**: protocol cần một "bar" cổ điển cùng bậc cho mọi hyperedge.
- **Core idea**: bộ control cố định: JOINT/HGB giới hạn feature của hyperedge (E041), KA-unit boosting (L-083), KAN với multiplication node (L-002), Fourier twin (I-15).
- **Motivation**: PREREG §3.3 đã yêu cầu; cần cài đặt chuẩn.
- **Intuition**: —
- **Mechanism**: —
- **Contribution**: công cụ (γ), không đóng góp khoa học riêng.
- **Related work**: L-083, L-002, L-038.
- **Novelty risk**: L (công cụ).
- **Feasibility**: cao.
- **Failure conditions**: —
- **Reviewer objections**: — (gộp vào I-37 khi xếp hạng).

### I-32 — "Structure first, circuit second": cấu trúc học trước có giảm chi phí mạch/tăng trainability?
- **Problem**: prompt §9: học interaction structure trước có tăng trainability và parameter efficiency?
- **Gap**: chưa có đo chi phí mạch (số CZ, số tham số, số đánh giá mạch tới hội tụ).
- **Core idea**: so PQC topology học trước vs PQC all2all vs PQC "pruned trong lúc train" (CPhase với L1 trên γ) theo: epochs tới val tốt nhất, số đánh giá mạch, chuẩn gradient ở init, AUROC.
- **Motivation**: lợi ích khả dĩ duy nhất **không** đòi PQC hơn twin: một quy trình thiết kế mạch rẻ hơn (hữu ích cho QML dù không có lợi thế).
- **Intuition**: ít cổng 2 qubit ⇒ ít nhiễu (phần cứng), landscape ít phẳng.
- **Mechanism**: phụ thuộc kết quả I-19 (tối ưu hoá vs phương sai).
- **Contribution**: engineering insight cho QML (β phụ); trung thực: không phải lợi thế lượng tử.
- **Related work**: L-009, L-045, L-037, L-099.
- **Novelty risk**: M.
- **Feasibility**: cao (~8 CPU-h).
- **Failure conditions**: không khác biệt về trainability ở 8–10 qubit (quá nhỏ để thấy barren plateau).
- **Reviewer objections**: "simulator-only, không có nhiễu phần cứng" (D-011) → giới hạn phạm vi claim.

---

## D. Lý thuyết (T-THEORY)

### I-05 — Cận bậc tương tác theo encoding/light-cone (seed; nay = Thm N/C, Prop P2)
- **Problem**: dự đoán mạch nào biểu diễn được tập term nào.
- **Gap**: GAP-07: L-037 chỉ 1 vòng; L-035/L-036 cho cận theo path.
- **Core idea**: Thm C (support mức feature = graph ball, generic, L > 1) + Prop P2/Cor P2′ (vật cản GF(2)).
- **Motivation**: E030 (0/2280 vi phạm), D-025.
- **Intuition**: Heisenberg support propagation + witness Clifford + analyticity.
- **Mechanism**: —
- **Contribution**: lemma kỹ thuật + design rule (đóng góp phụ; D-025 "không đủ làm đóng góp chính một mình").
- **Related work**: L-035, L-036, L-037, L-098, L-033, L-048.
- **Novelty risk**: M (Thm C, P2 novel-as-far-as-searched; phần còn lại known).
- **Feasibility**: đã viết; cần review (D-022).
- **Failure conditions**: reviewer tìm lỗi/đã có trong companion của L-036 `[UNVERIFIED]`.
- **Reviewer objections**: "folklore light-cone" → wording an toàn đã soạn (NOVELTY_CHECK_THEORY §1).

### I-33 — Reachable-term audit thành công cụ phần mềm + quy tắc thiết kế (B7)
- **Problem**: biến Thm C/Thm T/Prop P2 thành công cụ dùng được trước khi train.
- **Gap**: L-035 có thuật toán phổ chính xác chi phí mũ; chưa có audit ANOVA rẻ theo đồ thị.
- **Core idea**: input (G, L, readout, encoding) → reachable set R, danh sách term bị cản (GF(2)), số đặc trưng twin; output cảnh báo "topology triệt tiêu term mục tiêu" + twin tự động (I-15).
- **Motivation**: D-022 yêu cầu B7 trước mỗi topology.
- **Intuition**: tính trên đồ thị (đa thức), không trên 2^m.
- **Mechanism**: —
- **Contribution**: công cụ + tích hợp vào protocol (γ/β).
- **Related work**: L-035, L-036, L-098.
- **Novelty risk**: M.
- **Feasibility**: cao (code có sẵn trong `theory/scripts`).
- **Failure conditions**: Conj T\* sai ⇒ audit chỉ là cận trên.
- **Reviewer objections**: "cận trên không chặt vô dụng" → báo cáo độ chặt trên E030 (2270/2280).

### I-34 — Đếm bậc tự do hiệu dụng: hạng Jacobian (θ → hệ số Fourier) vs chiều twin (Th3)
- **Problem**: so "dung lượng" PQC với twin một cách chặt.
- **Gap**: L-004, L-031 đếm bậc tự do thô; F-009 cho 1 qubit (14).
- **Core idea**: tính hạng generic của J(θ) = ∂c/∂θ cho mạch nhiều qubit (theo G, L) so với |{ω trong reachable set}|; tỉ lệ = "độ nén" của tham số hoá PQC.
- **Motivation**: dự đoán khi nào PQC có thể hiệu quả mẫu hơn twin đầy đủ (hạng ≪ số đặc trưng) — và khi đó twin low-rank (I-20) là control đúng.
- **Intuition**: đa tạp hàm có chiều = rank J; ở n ~ rank, PQC có thể ổn định hơn.
- **Mechanism**: tiên đoán định lượng cho I-21.
- **Contribution**: proposition + kiểm số (β).
- **Related work**: L-004, L-031, L-097, L-030.
- **Novelty risk**: M.
- **Feasibility**: cao (autograd trên lưới; d ≤ 8).
- **Failure conditions**: hạng ≈ số đặc trưng (không nén) ⇒ không có cửa sổ.
- **Reviewer objections**: "chiều không quyết định generalization" → kèm thực nghiệm I-21.

### I-35 — Tìm phản ví dụ có hướng cho Conj T\* (chiều ngược mức term)
- **Problem**: Conj T\* (term khả đạt theo parity ⇒ ≠ 0 với θ generic) khớp 2280/2280 + 150/150 nhưng chưa chứng minh; L-036 có ngoại lệ do luật phản xạ (c₀ ≡ 0).
- **Gap**: kiểm số hiện tại là lưới/ngẫu nhiên, không tìm kiếm đối kháng.
- **Core idea**: tìm kiếm có hướng trên không gian (G, L, cổng, readout): ưu tiên cấu hình có đối xứng frame (time-reversal/reflection theo L-036), đồ thị có N(0) độc lập/chẵn (gần điều kiện Prop P2), CNOT (cone symplectic) — mục tiêu: term trong reachable-by-parity nhưng ≡ 0.
- **Motivation**: D-022 yêu cầu review đối kháng; một phản ví dụ phải tìm **trước** khi claim, không sau.
- **Intuition**: các zero "ẩn" thường đến từ đối xứng; nếu mọi zero tìm được đều do frame-symmetry (L-036) hoặc GF(2) (P2), Conj T\* có thể được phát biểu lại với giả định loại trừ.
- **Mechanism**: —
- **Contribution**: hoặc phản ví dụ (refuted → ghi negative result, D-gate "không vá"), hoặc bằng chứng mạnh hơn cho phát biểu đã hiệu chỉnh.
- **Related work**: L-036, L-035, L-098.
- **Novelty risk**: M.
- **Feasibility**: rất cao (không dữ liệu; < 5 CPU-h; code `theory/scripts`).
- **Failure conditions**: không tìm thấy gì (vẫn là bằng chứng, nhưng không phải chứng minh).
- **Reviewer objections**: "tìm kiếm không đầy đủ" → nêu rõ không gian tìm kiếm.

### I-36 — Cận generalization qua trần biên độ hệ số (L-036) vs ridge norm của twin
- **Problem**: giải thích vì sao twin ≥ PQC ở n nhỏ (F-011, scratch parity3).
- **Gap**: L-036 có trần biên độ; chưa dùng cho generalization trong tabular.
- **Core idea**: cận Rademacher theo chuẩn ℓ1 hệ số dưới ràng buộc biên độ của PQC vs của twin với ridge.
- **Motivation**: đóng góp lý thuyết thay vì chỉ thực nghiệm.
- **Intuition**: cả hai lớp là tuyến tính trong cùng đặc trưng; chỉ khác tập ràng buộc hệ số.
- **Mechanism**: —
- **Contribution**: có thể là proposition nhỏ; rủi ro cận quá lỏng để có ý nghĩa.
- **Related work**: L-036, L-041, L-040.
- **Novelty risk**: M.
- **Feasibility**: thấp–trung bình (lý thuyết, không chắc ra kết quả chặt).
- **Failure conditions**: cận lỏng tới mức không phân biệt.
- **Reviewer objections**: "cận lỏng không giải thích gì" → **ưu tiên thấp**.

---

## E. Đánh giá / protocol (γ)

### I-06 — Synthetic interaction benchmark cho QML/KAN tabular (seed; đã xây)
- **Problem / Gap**: GAP-03; L-038 có synthetic nhưng không cho hybrid KAN–PQC.
- **Core idea**: `benchmarks/synthetic` (13 family, ground truth ANOVA, adversarial tasks) + bổ sung family "Fourier wall" (I-21) và "obstruction" (I-18).
- **Motivation**: test bed chính sau T2.
- **Intuition / Mechanism**: ground truth cho phép đo recovery và cơ chế.
- **Contribution**: benchmark công bố được (γ, hỗ trợ β).
- **Related work**: L-038, L-008.
- **Novelty risk**: M.
- **Feasibility**: cao (đã có, E021).
- **Failure conditions**: reviewer coi synthetic là không thực tế → I-53 (synthetic twin của dữ liệu thật).
- **Reviewer objections**: "benchmark thiết kế để PQC thua/thắng" → có cả adversarial cho mỗi phía.

### I-10 — Re-evaluation protocol cho clinical tabular QML (seed)
- **Problem / Gap**: GAP-04.
- **Core idea**: nested CV, AUROC chính, Nadeau–Bengio, Holm, TOST, B1–B12 (đã đóng băng PREREG).
- **Contribution**: protocol (γ); kết quả trên KQML đã có (F-003, F-007, F-010).
- **Related work**: L-020, L-021, L-023, L-086, L-087, L-080.
- **Novelty risk**: L–M.
- **Feasibility**: cao.
- **Failure conditions / Reviewer objections**: "protocol chuẩn, không mới" → giá trị khi kết hợp I-37 + I-42.
- (Các trường còn lại như bản seed; không tách thành hypothesis riêng.)

### I-37 — "Certify before claim": checklist + phần mềm twin-certification cho QML tabular
- **Problem**: claim lợi ích lượng tử trên tabular thiếu control chuẩn.
- **Gap**: L-008, L-077, L-038 có từng mảnh; chưa có công cụ tự động suy control từ mạch.
- **Core idea**: gói: (1) ladder (I-01), (2) reachable-term audit + twin tự động (I-33, I-15), (3) đối chứng cùng bậc (I-31), (4) thống kê B9, (5) báo cáo FP-rate (I-42).
- **Motivation**: biến toàn bộ Stage II thành một đóng góp γ dùng được dù mọi kết quả đều âm.
- **Intuition / Mechanism**: —
- **Contribution**: protocol + phần mềm + áp dụng trên KQML và 1–2 mô hình QK công bố (I-38).
- **Related work**: L-008, L-038, L-077, L-075.
- **Novelty risk**: M.
- **Feasibility**: cao (tái sử dụng code).
- **Failure conditions**: twin không fit được cho mạch lớn (vượt 10–12 qubit) → giới hạn phạm vi.
- **Reviewer objections**: "engineering, không khoa học" → kèm kết quả cơ chế (I-15, I-19, I-21).

### I-38 — Meta-audit literature Quantum-KAN lâm sàng (RQ-20)
- **Problem / Gap**: chưa có rà soát có hệ thống các claim QK lâm sàng theo B1–B12.
- **Core idea**: bảng: mỗi paper × {qubit thực thi, entanglement, surrogate, baseline tuned, CV/nested, chọn trên test, loại dòng} — chỉ đọc văn bản (không chạy lại).
- **Contribution**: γ (meta-research), Related Work mạnh.
- **Related work**: L-053, L-063, L-071, L-028e, L-028f, L-073, L-074, L-077.
- **Novelty risk**: M.
- **Feasibility**: cao (đọc; ~0 CPU).
- **Failure conditions**: quá ít paper đủ thông tin.
- **Reviewer objections**: "chọn paper thiên lệch" → quy trình tìm kiếm khai báo trước. *(Mechanism/Intuition: không áp dụng.)*

### I-39 — Bảng inflation ILPD literature mở rộng (P3.6)
- **Core idea**: tổng hợp AUROC/accuracy báo cáo vs protocol; ước lượng inflation theo yếu tố.
- **Contribution**: thấp–trung bình (L-086, L-087 đã làm phần lớn).
- **Novelty risk**: H. **Feasibility**: cao. **Failure**: số báo cáo không đủ thông tin protocol.
- **Reviewer objections**: "đã có" → gộp vào I-38 (ranking §4). *(Các trường khác như I-38.)*

---

## F. Diễn giải / calibration

### I-07 — Diễn giải trung thực trên feature gốc cho pipeline có projection (seed)
- **Problem**: Table 2/Fig. 5 gốc diễn giải trên feature gốc dù input là PCA/FA/LDA (PF-05).
- **Gap**: GAP-05.
- **Core idea**: diễn giải qua hàm hợp (chain rule/fANOVA trên input gốc) + test faithfulness (deletion/insertion, ROAR).
- **Motivation**: H-S07.
- **Intuition**: projection tuyến tính trộn feature ⇒ shape function trên thành phần ≠ trên feature.
- **Mechanism**: —
- **Contribution**: γ phụ (audit), ưu tiên thấp sau T2.
- **Related work**: L-084, L-018, L-082.
- **Novelty risk**: M.
- **Feasibility**: cao (~3 CPU-h).
- **Failure conditions**: không tái tạo được cách tính importance gốc (PF-05) → chỉ so được với phương pháp của mình.
- **Reviewer objections**: "faithfulness metric tranh cãi" → dùng nhiều metric.

### I-40 — Độ ổn định của interaction recovery qua fold/seed như metric diễn giải
- **Problem**: recovery trung bình che giấu bất ổn; diễn giải lâm sàng cần đồ thị ổn định.
- **Gap**: E040 chỉ báo cáo AP trung bình.
- **Core idea**: Jaccard top-k cặp giữa các fold/seed cho PQC vs EBM vs twin; trên synthetic + ILPD (mô tả).
- **Motivation**: prompt §9: "interaction ổn định qua domain".
- **Intuition**: mô hình phương sai cao → đồ thị bất ổn.
- **Mechanism**: —
- **Contribution**: metric phụ (γ).
- **Related work**: L-084, L-017.
- **Novelty risk**: M.
- **Feasibility**: rất cao (hậu xử lý).
- **Failure conditions**: mọi mô hình ổn định như nhau.
- **Reviewer objections**: "ổn định ≠ đúng" → kèm recovery.

### I-41 — Calibration dưới class weighting 13:1 + focal α = 0.3 (H-S08)
- **Problem / Core idea**: reliability diagram, ECE/Brier theo epoch cho C00 vs C03 (F-006: weighting gần như không hoạt động).
- **Contribution**: mô tả (thấp). **Related work**: L-019, L-081. **Novelty risk**: L. **Feasibility**: rất cao (log có sẵn).
- **Failure conditions**: —. **Reviewer objections**: "không liên quan RQ\*" → ưu tiên thấp. *(Intuition/mechanism: focal + weighting dịch ngưỡng xác suất.)*

---

## G. ⟂ DIVERGENT PASS (bắt buộc) — ngoài trục RQ\*

Phương pháp sinh: mechanism inversion ("vì sao dữ liệu **không** cần tương tác?"), failure-driven ("vì sao mọi mô hình kẹt ở trần?"), meta-science, cross-domain transfer. Các ý tưởng này có giá trị **độc lập** với việc PQC có lợi hay không.

### I-42 ⟂ — Mô phỏng tỉ lệ "advantage" dương tính giả dưới protocol thông dụng (RQ-24)
- **Problem**: bao nhiêu claim "quantum > classical" trong tabular là dương tính giả do protocol?
- **Gap**: L-008, L-075 chỉ ra hiện tượng; chưa có con số có cấu hình.
- **Core idea**: lấy hai mô hình **đã biết tương đương** (C00 vs C01, F-010; hoặc PQC vs twin trên synthetic) và mô phỏng các protocol thường gặp: 1 split cố định, chọn seed/epoch/ngưỡng trên test, k cấu hình thử, báo cáo accuracy@0.5; đếm tỉ lệ "phát hiện lợi thế" ở mức p < 0.05 hoặc Δ ≥ 0.02.
- **Motivation**: F-003/F-005: số gốc là một split + ngưỡng; câu hỏi tổng quát hoá cho lĩnh vực.
- **Intuition**: với n_test ≈ 110, SD của AUROC ≈ 0.04; chọn max trên k cấu hình kéo kỳ vọng lên ~SD·√(2 ln k).
- **Mechanism**: winner's curse + garden of forking paths.
- **Contribution**: γ độc lập (con số + công cụ), động cơ cho B9.
- **Related work**: L-008, L-075, L-020, L-021, L-087.
- **Novelty risk**: M (meta-science chung đã có; định lượng cho QML tabular thì chưa thấy).
- **Feasibility**: cao (~5–10 CPU-h; mô hình rẻ, nhiều split).
- **Failure conditions**: tỉ lệ FP thấp (< 10%) — vẫn là kết quả (protocol ít tệ hơn nghĩ).
- **Reviewer objections**: "chọn protocol 'tệ' làm bù nhìn" → lấy protocol từ chính các paper trong I-38.

### I-43 ⟂ — Mô hình inflation do loại "ca khó" theo test set (RQ-25)
- **Problem**: F-007: loại 18 dòng theo lỗi phân loại test của paper khác; đang là cấu hình chính (D-024).
- **Gap**: GAP-08 chỉ là quan sát.
- **Core idea**: mô phỏng loại k ca có xác suất sai cao (theo mô hình tham chiếu khác) trước split; đo ΔAUROC theo k, prevalence, độ khó; so với drop18 thực (E011–E013: +0.01…+0.04).
- **Motivation**: trình bày trung thực D-024 cần một ước lượng inflation có cơ sở.
- **Intuition**: loại ca âm khó làm tăng tách lớp gần biên ⇒ AUROC tăng gần tuyến tính theo k ở k nhỏ.
- **Mechanism**: selection on the outcome-dependent hardness.
- **Contribution**: integrity note + công cụ (γ phụ).
- **Related work**: L-020, L-028f, L-073.
- **Novelty risk**: M.
- **Feasibility**: rất cao (< 3 CPU-h).
- **Failure conditions**: inflation phụ thuộc mô hình tới mức không tổng quát.
- **Reviewer objections**: "chỉ một dataset" → mô phỏng trên dataset uy tín đã giữ + synthetic.

### I-44 ⟂ — Hồ sơ cấu trúc của target lâm sàng (RQ-22)
- **Problem**: vì sao dataset lâm sàng "refuse" tương tác (E020)?
- **Gap**: L-038 §8 lập luận; chưa có đo hệ thống.
- **Core idea**: với mỗi dataset uy tín đã giữ: tỉ phần phương sai logit theo bậc (fANOVA trên mô hình tốt nhất), độ đơn điệu của shape function EBM, phổ (năng lượng theo tần số) của shape function, độ cong; so với 13 family synthetic → đặt dataset thật trên "bản đồ cấu trúc".
- **Motivation**: biến kết quả âm (T2) thành hiểu biết: dữ liệu lâm sàng là "monotone-additive, tần số thấp".
- **Intuition**: biến xét nghiệm thường có quan hệ liều–đáp ứng đơn điệu; tương tác bậc cao cần n lớn để thấy.
- **Mechanism**: —
- **Contribution**: hiện tượng học + công cụ sàng lọc (B11) — γ.
- **Related work**: L-038, L-010, L-012, L-082.
- **Novelty risk**: M.
- **Feasibility**: cao (~3–5 CPU-h, mô hình cổ điển).
- **Failure conditions**: quá ít dataset uy tín ⇒ thiếu tổng quát (hiện development chỉ có DS-08 + thay thế chờ duyệt).
- **Reviewer objections**: "fANOVA trên mô hình ước lượng, không phải hàm thật" → nêu giới hạn; kiểm trên synthetic có ground truth.

### I-45 ⟂ — Trần nhãn ILPD: giới hạn thông tin hay mô hình? (RQ-23)
- **Problem**: mọi lớp mô hình kẹt ở AUROC ~0.75–0.77 (F-004, E013, E020).
- **Gap**: L-086 báo cáo LR 0.754 nhưng không phân tích trần.
- **Core idea**: (i) đồng thuận đa mô hình (nếu các lớp rất khác nhau cho cùng trần và dự đoán tương quan cao ⇒ trần do dữ liệu); (ii) learning curve ngoại suy; (iii) mô hình label-noise (tỉ lệ lật nhãn ước lượng).
- **Motivation**: nếu trần do nhãn ("expert" label), ILPD không thể là nơi chứng minh phương pháp — hỗ trợ T2 và trình bày γ.
- **Intuition**: learning curve phẳng từ n ≈ 200 ⇒ giới hạn thông tin.
- **Mechanism**: —
- **Contribution**: γ phụ.
- **Related work**: L-086, L-024 (nhãn sai trong benchmark, nội dung `[UNVERIFIED]`).
- **Novelty risk**: M.
- **Feasibility**: rất cao (< 3 CPU-h).
- **Failure conditions**: không phân biệt được hai giải thích.
- **Reviewer objections**: "không có ground truth nhãn" → chỉ claim "tương thích với".

### I-46 ⟂ — Ràng buộc đơn điệu lâm sàng cho KAN/additive ở n nhỏ
- **Problem**: ở n nhỏ, shape function học được nhiễu; tri thức lâm sàng (vd. bilirubin ↑ ⇒ rủi ro ↑) chưa được dùng.
- **Gap**: L-082 KAAM additive lâm sàng không có ràng buộc đơn điệu.
- **Core idea**: KAN additive có ràng buộc đơn điệu theo dấu khai báo trước (từ tri thức, không từ dữ liệu); so EBM, LR.
- **Motivation**: nếu I-44 cho thấy target đơn điệu–additive, đây là inductive bias đúng.
- **Intuition**: giảm phương sai mà không tăng bias nếu ràng buộc đúng.
- **Mechanism**: shape constraint.
- **Contribution**: phương pháp diễn giải nhỏ (ngoài RQ\*).
- **Related work**: L-082, L-014, L-012.
- **Novelty risk**: H (monotone GAM là kinh điển).
- **Feasibility**: cao.
- **Failure conditions**: không hơn EBM.
- **Reviewer objections**: "đã biết" → **ưu tiên thấp**, chỉ làm nếu I-44 mạnh.

### I-47 ⟂ — Chuyển giao cấu trúc tương tác qua cohort (domain shift)
- **Problem**: prompt §9: tương tác ổn định qua domain có generalize tốt hơn?
- **Gap**: cần nhiều cohort cùng biến.
- **Core idea**: synthetic với shift có kiểm soát (đổi phân phối x, giữ/đổi đồ thị); dữ liệu thật chỉ nếu dataset thay thế có cohort chia sẻ biến.
- **Contribution**: tiềm năng cao nhưng phụ thuộc dữ liệu.
- **Related work**: L-016.
- **Novelty risk**: M.
- **Feasibility**: **thấp** với bộ dataset hiện tại (DS-08/DS-04/DS-14 không chia sẻ biến; dataset thay thế chưa duyệt).
- **Failure conditions**: không có cặp cohort phù hợp.
- **Reviewer objections**: "chỉ synthetic" → **parked** (ranking §4). *(Intuition: đồ thị bất biến ⇒ mô hình có cấu trúc ít bị shift ảnh hưởng.)*

### I-48 ⟂ — Đánh giá theo net benefit (decision curve) thay vì AUROC cho small-n lâm sàng
- **Problem**: AUROC không phản ánh lợi ích lâm sàng ở ngưỡng hợp lý.
- **Core idea**: decision-curve analysis cho các mô hình trên confirmatory datasets (báo cáo phụ, không đổi primary metric — PREREG khoá AUROC).
- **Contribution**: báo cáo bổ sung (TRIPOD+AI, L-022).
- **Novelty risk**: L. **Feasibility**: rất cao. **Failure**: mọi mô hình trùng nhau.
- **Reviewer objections**: "không phải câu hỏi nghiên cứu" → chỉ là thành phần báo cáo P11 (ranking §4). *(Mechanism/intuition: không áp dụng.)*

### I-49 ⟂ — Kế toán chi phí tính toán: mô phỏng PQC vs twin cho cùng hiệu năng
- **Problem**: claim "hiệu quả tham số" của QML bỏ qua chi phí mô phỏng 2^m và số shots trên phần cứng.
- **Core idea**: báo cáo CPU-giờ, số đánh giá mạch, ước lượng shots cần cho sai số gradient — so với twin.
- **Contribution**: hàng "efficiency" trong bảng P11 (prereg metric 7).
- **Novelty risk**: L. **Feasibility**: rất cao (đã log `fit_seconds`).
- **Failure conditions / Reviewer objections**: "hiển nhiên" → thành phần báo cáo, không là đóng góp riêng.

### I-50 ⟂ (bán-divergent) — Định lý support tương tự cho mô hình cổ điển message-passing trên đồ thị feature
- **Problem**: Thm C có thật sự "lượng tử" không?
- **Gap**: chưa ai nêu tương tự cổ điển một cách tường minh.
- **Core idea**: chứng minh rằng mô hình cổ điển "r vòng message passing trên G với readout cộng" có ANOVA support đúng bằng graph ball B_G(j, r) (generic) — tức Thm C là tính chất của **kiến trúc cục bộ trên đồ thị**, không của cơ học lượng tử.
- **Motivation**: củng cố β: "lý thuyết của mạch có twin cổ điển ở mức định lý".
- **Intuition**: receptive field của GNN = ball bán kính r.
- **Mechanism**: —
- **Contribution**: proposition ngắn có giá trị diễn giải cao trong paper (đóng phản biện "quantum-specific").
- **Related work**: L-037, L-098 (light-cone); không có literature GNN trong registry ⇒ cần tìm kiếm `[UNVERIFIED]` trước khi claim novelty.
- **Novelty risk**: H (gần như chắc đã là folklore GNN).
- **Feasibility**: cao (lý thuyết ngắn).
- **Failure conditions**: đã có trong literature GNN — khi đó trích dẫn và dùng làm lập luận.
- **Reviewer objections**: "hiển nhiên" → đúng; dùng như remark, không như đóng góp.

### I-51 ⟂ — TabPFN như prior small-n: "còn gì để học" trên dataset lâm sàng?
- **Problem**: foundation model tabular (L-011) có thể là trần thực tế ở n nhỏ.
- **Core idea**: thêm TabPFN (nếu license/CPU cho phép, P2.4) làm baseline; phân tích fANOVA của nó (tương tác nó dùng).
- **Contribution**: baseline mạnh (B3) + hiện tượng học phụ.
- **Related work**: L-011, L-010.
- **Novelty risk**: L. **Feasibility**: trung bình (CPU inference chậm ở n lớn; kiểm license).
- **Failure conditions**: không chạy được trên CPU đủ nhanh.
- **Reviewer objections**: "baseline chuẩn mà thiếu" → nên có dù không là ý tưởng nghiên cứu (ranking: thành phần protocol).

### I-52 ⟂ — Phân rã phương sai kết quả theo nguồn (seed mô hình, fold, split, siêu tham số) như chuẩn báo cáo
- **Problem**: báo cáo một con số che giấu nguồn bất định.
- **Core idea**: random-effects decomposition cho mọi so sánh chính (đã có dữ liệu E011–E013).
- **Contribution**: thành phần báo cáo (γ), hỗ trợ I-42.
- **Related work**: L-023, L-021.
- **Novelty risk**: L. **Feasibility**: rất cao.
- **Failure / objections**: "không mới" → gộp vào I-42 (ranking §4).

### I-53 ⟂ (bán-divergent) — "Synthetic twin" của dataset lâm sàng: generator hiệu chỉnh theo hồ sơ cấu trúc
- **Problem**: synthetic bị chê không thực tế; dữ liệu thật không có ground truth.
- **Gap**: chưa có cầu nối có kiểm soát.
- **Core idea**: dùng hồ sơ cấu trúc (I-44: tỉ phần bậc, đơn điệu, phổ, tương quan, prevalence, n) để đặt tham số generator `benchmarks/synthetic` ⇒ task có ground truth "giống" từng dataset; chạy cùng so sánh PQC/twin/EBM; kiểm định "dự đoán trên synthetic twin khớp xếp hạng trên dữ liệu thật".
- **Motivation**: T2: T-INT chủ yếu synthetic — cần lý do để tin synthetic đại diện.
- **Intuition**: nếu xếp hạng mô hình chỉ phụ thuộc hồ sơ cấu trúc, synthetic twin tiên đoán được dữ liệu thật.
- **Mechanism**: —
- **Contribution**: phương pháp đánh giá (γ) có thể dùng ngoài QML.
- **Related work**: L-038, L-010.
- **Novelty risk**: M.
- **Feasibility**: trung bình (~10 CPU-h; phụ thuộc I-44).
- **Failure conditions**: xếp hạng trên synthetic twin không khớp thật ⇒ hồ sơ cấu trúc thiếu yếu tố.
- **Reviewer objections**: "hiệu chỉnh trên dữ liệu thật rồi so trên chính nó là vòng tròn" → hiệu chỉnh chỉ dùng thống kê mô tả của **train/exploratory**, không dùng kết quả so sánh mô hình; không áp dụng cho confirmatory trước G3.

---

## Phụ lục — ghi chú scratch P5 (không đăng ký)
- `ideas/scratch/parity3_fourier_twin.py` (+ `_output.txt`): twin Fourier tensor chỉ trên 3 feature của hyperedge thật, K ∈ {1, 2}, C chọn trên val split của E040; seed 0–4. AUROC test: n = 200: 0.914 (K = 1, 2); n = 1000: 0.945–0.946. pqc_matched (E040): 0.887 / 0.941.
- `ideas/scratch/parity3_fourier_twin_full.py` (+ `_output.txt`): twin công bằng hơn (Fourier main effects trên **mọi** feature + tensor trên hyperedge), K = 1: 0.890 (n = 200), 0.939 (n = 1000); Δ so với pqc_matched theo seed: n = 200 [+0.004, +0.025, +0.025, +0.016, −0.051] (TB +0.004); n = 1000 [−0.005, +0.004, −0.002, −0.005, −0.004] (TB −0.002).
- Diễn giải thận trọng: 5 seed exploratory, oracle support (như pqc_matched), không kiểm định; chỉ dùng để xếp ưu tiên (I-15, H-P11). Cần chạy lại như experiment đăng ký trên seed 0–9 (hoặc seed mới 5–9 để có tập "held-out trong exploratory").
