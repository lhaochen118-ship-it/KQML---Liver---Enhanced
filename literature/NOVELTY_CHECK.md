# P3.4 — Novelty Check có điều kiện (Prop-1, Conj-2, RQ\*, ý tưởng topology từ đồ thị tương tác)

| | |
|---|---|
| Ngày | 2026-12-09 |
| Phạm vi tìm kiếm | arXiv API, OpenAlex, Crossref, DataCite, web search (1 lượt "extended"), WebFetch toàn văn có mục tiêu (4 bài) |
| Giới hạn | Không có Google Scholar/Semantic Scholar; không snowballing đầy đủ; nhiều bài chỉ đọc abstract. Verdict "novel" luôn hiểu là **novel-as-far-as-searched** |
| Nguồn ID | các mã L-xxx tham chiếu `literature/LITERATURE_REGISTRY.md` (tất cả đã xác minh metadata; mức đọc ghi trong registry) |

Quy ước: **[Fact]** = điều đọc được trong nguồn (mức truy cập ghi kèm); **[Interp]** = diễn giải của agent; **[UNVERIFIED]** = chưa kiểm chứng.

## 0. Tóm tắt verdict

| Mục | Verdict | Công trình gần nhất (1–3) | Khoảng trống còn lại (nếu có) |
|---|---|---|---|
| Prop-1a: PQC 1 qubit, r cổng mã hoá Pauli trên scalar z → trig poly bậc ≤ r | **known** | L-004 Schuld–Sweke–Meyer 2021; L-030 Yu et al. 2022; L-053 Jiang et al. 2025 (Thm 2.2a) | — |
| Prop-1b: KQML-Liver (bản chạy) = KAN + Fourier link bậc 14; dequantize chính xác bằng 29 hệ số | **known (toán học)**; quan sát riêng về KQML-Liver là mới nhưng là hệ quả trực tiếp → giá trị = audit/motivation, không phải contribution lý thuyết | L-004; L-053 (1-qubit DR làm activation trong KAN, tự nhận "quantum-inspired", mô phỏng cổ điển hiệu quả); L-039 Neural Fourier Surrogates | Không còn gap lý thuyết; chỉ còn kiểm chứng thực nghiệm H-S01 (replication-level) |
| Prop-1c (câu hỏi mở): tập hệ số đạt được với 13 RY + 2 RX trainable | **partially known** | L-030 (quan hệ chính xác tham số ↔ hệ số; chỉ RY trainable → hệ số thực/hàm chẵn; ràng buộc parity) | áp dụng cụ thể cho chuỗi cổng KQML (bài tập nhỏ) |
| Conj-2: ANOVA term S ≠ 0 ⇒ S ⊆ backward light-cone | **partially known** (chiều "cần" gần như hiển nhiên từ causality) | L-037 Oh et al. 2026 (support {n}∪N(n), \|ω_x\| ≤ \|L∩V_x\|, 1 vòng entangling); L-038 Mancilla & Tagliani 2026 (functional ANOVA + interaction order + joint frequency ↔ multi-qubit encoding); L-004/L-031 (phổ Fourier đa biến) | phát biểu ANOVA đầy đủ cho re-uploading nhiều lớp + light-cone "đại số" (cổng giao hoán không mở rộng cone) + **chiều đủ/genericity** + hệ quả thiết kế |
| RQ\* | **partially known** — nửa "lớp hàm" phần lớn đã có câu trả lời tổng quát; nửa "interaction-specific + thiết kế topology" còn mở | L-038; L-058/L-059 Wakaura (QKAN: lợi ích = implicit regularization; tái tạo cổ điển được ở độ chính xác đạt được); L-008 Bowles et al. 2024 | interaction (ANOVA) contribution của PQC *bên trong hybrid KAN* so với surrogate cổ điển khớp cấu trúc tương tác, small-n clinical tabular |
| Ý tưởng: topology entanglement suy từ đồ thị tương tác ước lượng | **partially known / novel-as-far-as-searched ở dạng cụ thể** | L-050/L-051 Kurt 2026 (controlled gates theo tương quan/MI giữa feature; benchmark: không thắng nhất quán); L-038 (chọn tập S có joint frequency để mã hoá đa qubit); L-037 (quy tắc đặt cổng cho đồ thị cho trước) | dùng đồ thị **tương tác của target** (ANOVA/H-statistic, ước lượng trong train fold) để đặt **entangler graph/light-cone** của mạch variational, có đối chứng GA2M/surrogate cùng tập tương tác — chưa thấy |

**Hệ quả cho kế hoạch (trigger T1)** [Interp]: không có câu hỏi lõi nào bị trả lời trọn vẹn, nhưng (i) Prop-1 không thể là đóng góp lý thuyết; (ii) Conj-2 chiều "cần" sẽ bị reviewer coi là hiển nhiên — đóng góp phải nằm ở chiều "đủ"/genericity + light-cone đại số + kiểm chứng; (iii) RQ\* phải được định vị rõ so với L-038 (Fourier Wall) và L-058/L-059 (QKAN dequantization); (iv) bằng chứng hiện có (L-008, L-051, L-058, L-059) làm prior của H-S05 nghiêng về **kết quả âm** → thiết kế nghiên cứu sao cho kết quả âm vẫn công bố được (ví dụ: "surrogate cổ điển khớp cấu trúc tương tác giải thích toàn bộ lợi ích").

---

## 1. Prop-1 (theory/THEORY_NOTES.md)

**Phát biểu (tóm tắt).** Mạch 1 qubit, r cổng `RX(z)` xen kẽ unitary trainable độc lập với z, quan sát Z ⇒ g(z) = c₀ + Σ_{k≤r}(a_k cos kz + b_k sin kz). KQML-Liver (r = 14) là ŷ = σ(w·g(f(x)) + b) với f là KAN.

**Công trình gần nhất.**
- L-004 Schuld, Sweke, Meyer, PRA 103, 032430 (2021) — [Fact, abstract] mô hình PQC là partial Fourier series, phổ do generator encoding quyết định, hệ số do phần trainable. Trường hợp r lần mã hoá Pauli trên 1 biến cho tần số nguyên |k| ≤ r là ví dụ chuẩn trong bài này [Fact theo hiểu biết nền về bài; chi tiết ví dụ trong thân bài chưa đọc lại — đọc toàn văn trước khi trích dẫn].
- L-030 Yu, Yao, Li, Wang, NeurIPS 2022 — [Fact, full targeted] Theorem 4: QNN 1 qubit (encoding RZ(x), trainable RY & RZ) xấp xỉ mọi hàm đơn biến bình phương khả tích với giá trị trong [−1, 1]; Proposition 2 / Lemma 1: chỉ RY trainable → hệ số Fourier thực → chỉ hàm chẵn; ràng buộc parity "P và Q có parity L mod 2"; hạn chế với hàm đa biến (bậc tự do tăng tuyến tính theo số lớp).
- L-029 Pérez-Salinas et al., PRA 104, 012405 (2021) — [Fact, abstract] 1 qubit re-uploading là universal approximant, chứng minh qua Fourier series và UAT.
- L-053 Jiang et al. (DARUAN/QKAN), arXiv:2509.14026 — [Fact, full targeted] Theorem 2.2(a): "For every choice of trainable unitary parameters, f_A(x) ∈ span{e^{inx}: n = −r,…,r}"; đặt DARUAN làm activation trên cạnh KAN; so sánh với FourierKAN/GeometricFourierKAN; nói rõ mạch 1 qubit "efficiently simulable", lợi thế là "quantum-inspired".
- L-054 QuIRK (abstract): thay B-spline bằng mô hình DR 1 qubit, "classically tractable".
- L-039 Neural Fourier Surrogates (abstract): surrogate cổ điển học hệ số trên cùng support Fourier với QNN re-uploading; thử trên tabular benchmark → tương đương QNN.

**Verdict.**
- Prop-1a: **known**. [Interp] Là hệ quả trực tiếp của L-004, phát biểu tường minh trong L-030/L-053.
- Prop-1b: **known về toán học**. Quan sát "mô hình KQML-Liver đã công bố có module lượng tử chỉ là link function lượng giác bậc 14 trên scalar KAN output" là **mới về sự kiện** (L-073 công bố 11-2026; không tìm thấy công trình phân tích nó — chưa tìm citing works có hệ thống [UNVERIFIED]) nhưng **tầm thường về lý thuyết**. Nên dùng làm *finding của audit* (F-001) và động lực, không claim là theorem mới.
- Prop-1c (câu hỏi mở trong THEORY_NOTES): **partially known** — L-030 cung cấp công cụ (tương ứng tham số ↔ hệ số; hạn chế khi trainable chỉ 1 trục). [Interp] Với KQML: encoding RX + trainable RY tương đương (đổi cơ sở) encoding RZ + trainable RY của L-030 → nghi vấn bị ràng buộc parity/hàm chẵn; 2 cổng RX trainable giao hoán với RX encoding nên chỉ dịch pha z → z + θ, có thể phá đối xứng. Cần kiểm tra số (rẻ) — không đủ làm contribution.
- H-S01 (thay PQC bằng Fourier link cùng bậc): phương pháp đối chứng đã có tiền lệ (L-039, L-053 vs FourierKAN) → kết quả trên KQML là **replication-level**.

## 2. Conj-2 (light-cone bound cho ANOVA interaction terms)

**Phát biểu (tóm tắt).** PQC m qubit, feature x_i chỉ mã hoá trên qubit i, lớp entangling theo đồ thị G, quan sát cục bộ Z_j ⇒ thành phần functional ANOVA f_S của ⟨Z_j⟩ chỉ ≠ 0 nếu S ⊆ backward light-cone(j; G, depth).

**Công trình gần nhất.**
- L-037 Oh et al., arXiv:2609.35489 (2026) — [Fact, full targeted] Proposition 2: mỗi "plane" tần số ω cần ≥ |ω| qubit active, "Higher frequencies therefore require mixed multi-qubit Pauli strings"; Lemma 2: một vòng entangling giới hạn tần số đạt được ≤ deg(n)+1; Appendix D.6 (remark): khi x và t mã hoá trên tập qubit rời V_x, V_t, đạt được mọi vector với |ω_x| ≤ |L∩V_x|, |ω_t| ≤ |L∩V_t|, L = {n} ∪ N(n). Bài **không** dùng thuật ngữ light-cone, **không** nói về ANOVA/interaction/tabular, chỉ phân tích 1 lớp encoding (re-uploading ngoài phạm vi), đồ thị = phần cứng (không chọn từ dữ liệu).
- L-038 Mancilla & Tagliani, arXiv:2607.15815 (2026) — [Fact, full targeted] dùng functional ANOVA g(φ) = Σ_S g_S(φ_S); interaction order = |S| lớn nhất có thành phần ≠ 0; advantage đòi hỏi order ≥ 3 với "genuinely joint frequency"; mã hoá một tập feature S bằng phép quay đa qubit "adds the joint frequency" — đó là nơi "entanglement earns its keep"; **không** bàn light-cone/connectivity.
- L-004, L-031 (abstract): phổ Fourier đa biến của PQC; L-031 chỉ ra mô hình 1 qudit hạn chế cho chuỗi Fourier đa chiều.
- L-047 Farhi et al. 2014 (abstract) — ứng viên trích dẫn kinh điển cho locality/light-cone của kỳ vọng cục bộ trong mạch nông [chi tiết trong thân bài: UNVERIFIED]. L-046 (QCNN: chỉ dùng thông tin low-bodyness), L-048 (light-cone ⇒ băng thông Fourier hữu hạn theo tham số) — cùng họ lập luận causal-cone.
- L-085 Sobol′ 2001, L-016 Hooker 2007 (metadata): ANOVA decomposition. [Interp] Với input độc lập phân phối đều trên torus, f_S = tổng các số hạng Fourier có support đúng bằng S (kết quả cổ điển của phân tích Fourier/ANOVA) → Conj-2 ⇔ phát biểu về support của vector tần số.

**Phân tích [Interp].**
1. Chiều "cần" (S ⊄ light-cone ⇒ f_S = 0) gần như hiển nhiên: nếu x_i nằm ngoài backward light-cone của j thì ⟨Z_j⟩ không phụ thuộc x_i, nên mọi f_S chứa i bằng 0 (với input độc lập; với input phụ thuộc theo ANOVA tổng quát của Hooker cần kiểm tra lại nhưng lập luận tương tự áp dụng vì các thành phần chỉ dùng marginal). → Không đủ làm theorem chính.
2. Điểm có thể mới: (a) **light-cone "đại số"** — cone hiệu dụng phụ thuộc quan hệ giao hoán (ví dụ entangler CZ giao hoán với quan sát Z và encoding RZ không mở rộng support trong Heisenberg picture), không chỉ đồ thị G; (b) **chiều đủ / genericity**: với tham số generic, *mọi* S ⊆ cone (thoả ràng buộc bậc theo số lần re-upload) có f_S ≠ 0 — L-037 có lập luận generic-nonzero cho tần số (Corollary 1) nhưng không cho tập feature và không cho nhiều lớp; (c) bậc tương tác cực đại và số thành phần theo (G, depth, re-upload) — cận định lượng cho chi phí surrogate (liên quan Th4); (d) ánh xạ sang interaction structure của tabular + kiểm định trên synthetic có ground truth.
3. Rủi ro novelty: L-037 (09-2026) đã có trường hợp 1 lớp ở dạng tần số; một bản mở rộng của L-037 hoặc L-038 có thể chiếm phần (b)–(c). Cần snowballing hai bài này trước P6.

**Verdict: partially known.** Remaining gap = phát biểu và chứng minh ANOVA-level cho mạch nhiều lớp re-uploading, light-cone đại số, chiều đủ/genericity, và hệ quả thiết kế; định vị là "lemma + hệ quả thiết kế + kiểm chứng", không phải "định lý mới về light-cone".

## 3. RQ\*

**Câu hỏi.** Trong hybrid KAN–PQC cho tabular ít mẫu, module lượng tử đóng góp lớp hàm/inductive bias gì (đặc biệt về feature interaction) mà thành phần cổ điển cùng ngân sách không tái tạo được; topology entanglement có thể thiết kế từ cấu trúc tương tác không?

**Đã biết [Fact, mức abstract trừ khi ghi khác].**
- PQC = Fourier series theo encoding (L-004) → surrogate/dequantization cổ điển: L-006, L-007, L-040 (điều kiện cần & đủ cho RFF), L-041, L-042, L-043; trên tabular: L-039 (NFS ≈ QNN re-uploading ≈ baseline cổ điển).
- Benchmark: L-008 — classical out-of-the-box thắng QML trên các tác vụ nhỏ; bỏ entanglement thường "as good or better". L-074 (có ILPD), L-075, L-076, L-077: không có/không quy được lợi thế cho phần lượng tử khi baseline được tune.
- Tabular-specific: L-038 [full targeted] — điều kiện cấu trúc (off-grid, interaction order ≥ 3, tần số cao, feature gần độc lập, phổ dày) để có advantage; twin cổ điển khớp support (GAM/GA2M tần số học được, JOINT với k-way joint cosine); public tabular datasets "refuse" advantage.
- Hybrid/quantum KAN: L-053 (DARUAN: lợi thế "quantum-inspired", mô phỏng cổ điển); L-058 (VQKAN: không phân biệt được với QNN cùng tham số; thua regressor cổ điển ở 4 qubit; ở 10 điểm huấn luyện thắng regressor không regularize nhưng kernel ridge (LOOCV) bắt kịp → "implicit regularisation of a low-capacity model … not an expressivity advantage"); L-059 (QKAN tái tạo được bằng TN bond dimension thấp ở độ chính xác đạt được); L-057 (classical KAN chính xác hơn EVQKAN).

**Chưa thấy (novel-as-far-as-searched).**
1. Phân tích **interaction (ANOVA) contribution của PQC khi đặt *bên trong* hybrid KAN** — nơi KAN tự tạo tương tác (qua tổng/hợp các hàm đơn biến) — so với surrogate cổ điển khớp *cùng* tập tương tác và cùng ngân sách tham số.
2. Small-n clinical tabular + synthetic suite có ground-truth interaction để tách implicit regularization (L-058) khỏi expressivity.
3. Thiết kế topology từ interaction graph (mục 4).

**Verdict: partially known.** [Interp] Nửa "lớp hàm là gì" đã có câu trả lời tổng quát (Fourier series với phổ do encoding quyết định; trong nhiều regime tái tạo cổ điển được). Với KQML-Liver câu trả lời là tầm thường (Prop-1). Phần còn mở hẹp hơn: đặc trưng *interaction-structure* (Conj-2 + chiều đủ) và câu hỏi thiết kế. Đề xuất viết lại RQ\* cụ thể: "Khi nào (n, cấu trúc tương tác, topology) PQC trong hybrid KAN cho lợi ích sample-efficiency mà GA2M/Fourier-surrogate với cùng tập tương tác và cùng số tham số không đạt được?" — và chấp nhận trước rằng câu trả lời có thể là "không bao giờ trong regime thử nghiệm".

## 4. Ý tưởng: topology entanglement suy từ đồ thị tương tác ước lượng (I-xx / H-S05)

**Công trình gần nhất.**
- L-050 Kurt, arXiv:2606.21570 (2026) — [Fact, abstract] CAQFM: phụ thuộc giữa feature (Pearson, Spearman, Kendall, MI, distance correlation) vượt ngưỡng → controlled gates trong feature map của VQC.
- L-051 Kurt, Front. Quantum Sci. Technol. 5:1991584 (2026) — [Fact, abstract] 5 feature map dựa trên phụ thuộc + Angle/ZZ với 3 topology kết nối, 5 dataset (500 mẫu): không map nào thắng nhất quán; lợi ích số học không thành ưu thế có ý nghĩa thống kê so với Angle-RY hoặc SVM RBF (Holm).
- L-052 Seong & Kim (2026, abstract): chỉnh tương quan feature cho khớp cấu trúc entanglement (chiều ngược).
- L-038 (full targeted): chọn tập S có joint frequency (periodogram scan, phía cổ điển JOINT) và mã hoá S bằng phép quay đa qubit; không có thủ tục ước lượng tương tác để chọn topology mạch variational.
- L-037 (full targeted): quy tắc đặt cổng cho đồ thị tương tác **phần cứng** cho trước để đạt hệ số Fourier mục tiêu; phần data-driven chỉ là DFT của target (1 chiều).
- L-049 Havlíček et al. 2019 (abstract): ZZ feature map dùng số hạng cặp cố định (không chọn từ dữ liệu).

**Phân biệt quan trọng [Interp].** Các công trình tìm thấy dùng **phụ thuộc giữa các input** (correlation/MI) — khác với **interaction của hàm mục tiêu** (thành phần ANOVA f_S của E[y|x]). Hai khái niệm độc lập: feature có thể tương quan mạnh mà không tương tác trong target, và ngược lại. Ý tưởng của dự án (đồ thị từ EBM pairwise gain / H-statistic / ANOVA ước lượng trong train fold → entangler graph/light-cone) **chưa thấy** trong phạm vi tìm kiếm.

**Verdict: partially known (họ ý tưởng "cấu trúc dữ liệu → kết nối mạch" đã có), novel-as-far-as-searched ở dạng "target-interaction graph → entangler graph + đối chứng surrogate cùng tập tương tác".** Prior thực nghiệm (L-051, L-008) nghiêng về không có lợi ích; đối chứng bắt buộc: GA2M/EBM và Fourier-surrogate với **cùng** tập tương tác (I-09), topology ngẫu nhiên cùng số cạnh, all-to-all.

## 5. Ghi chú thêm cho hypotheses (không yêu cầu nhưng liên quan)
- H-S03 (spectral bias PQC): **partially known** — L-032 (re-uploading: thành phần tần số cao triệt tiêu, đạo hàm bị chặn), L-034 (spectral bias do redundancy; entanglement thấp làm chậm hội tụ), L-095 (frequency principle cho QNN), L-033 (vanishing expressivity). Gap: so sánh với Fourier layer cổ điển có init/regularization khớp phổ (alternative của H-S03) — chưa thấy.
- H-S01: xem mục 1 (replication-level).

## 6. Truy vấn đã chạy (tất cả ngày 2026-12-09)

Log đầy đủ (kể cả lượt của agent trước, cùng ngày): `literature/search_raw/querylog.tsv`. Truy vấn trực tiếp phục vụ novelty:

| Nguồn | Truy vấn | Kết quả |
|---|---|---|
| arXiv | `abs:"data re-uploading" AND abs:Fourier`; `ti:"quantum Fourier models"`; `abs:"re-uploading" AND abs:frequenc AND abs:gradient`; `abs:"spectral bias" AND abs:quantum AND abs:circuit`; `abs:"frequency spectrum" AND abs:"quantum machine learning"` (agent trước) | 9; 5; 2; 6; 6 |
| arXiv | `abs:"classical surrogate" AND abs:"quantum machine learning"`; `ti:"random Fourier features" AND abs:quantum`; `abs:dequantiz AND abs:"variational quantum" AND abs:"machine learning"` (agent trước) | 5; 6; 1 |
| arXiv | `abs:"light cone" AND abs:"quantum neural network"`; `abs:"light-cone" AND abs:"feature" AND abs:"parameterized quantum circuit"`; `abs:entanglement AND abs:"feature interactions" AND abs:quantum`; `abs:ANOVA AND abs:quantum AND abs:circuit`; `abs:"interaction order" AND abs:quantum`; `abs:"locality" AND abs:"Fourier" AND abs:"parametrized quantum circuits"`; `abs:"correlation" AND abs:"qubit" AND abs:"feature" AND abs:"entanglement structure" AND abs:classif` (agent trước) | 2; 1; 7; 2; 25; 1; 1 |
| arXiv | `abs:"light cone" AND abs:Fourier AND abs:quantum` | 10 (1 liên quan: L-048) |
| arXiv | `abs:"causal cone" AND (abs:"quantum neural network" OR abs:"variational")` | 12 (không liên quan trực tiếp) |
| arXiv | `abs:"functional ANOVA" AND abs:quantum` | 1 (hyperparameter importance — không liên quan) |
| arXiv | `abs:ANOVA AND abs:"quantum kernel"` | 1 (không liên quan) |
| arXiv | `abs:"Fourier coefficients" AND abs:entanglement AND abs:"multivariate"` | 0 |
| arXiv | `abs:"feature interactions" AND abs:"parameterized quantum circuit"` | 1 |
| arXiv | `abs:"entangling" AND abs:"feature correlation"` | 10 (L-052) |
| arXiv | `abs:"mutual information" AND abs:"ansatz" AND abs:"entangl" AND abs:classif` | 0 |
| arXiv | `abs:"correlation matrix" AND abs:entangl AND abs:"feature map"` | 0 |
| arXiv | `abs:"interaction graph" AND abs:"quantum machine learning"` | 0 |
| arXiv | `ti:"correlation aware" AND abs:quantum` | 3 (L-050) |
| arXiv | `abs:"entanglement" AND abs:"data-driven" AND abs:"ansatz" AND abs:"classification"`; `abs:"qubit connectivity" AND abs:"feature" AND abs:"quantum machine learning"`; `abs:"Shapley" AND abs:"quantum circuit" AND abs:"interaction"`; `abs:"entanglement" AND abs:"inductive bias" AND abs:"quantum neural network"`; `abs:"pairwise" AND abs:"feature map" AND abs:"quantum kernel" AND abs:"graph"` | 0 cả 5 |
| arXiv | `abs:"additive" AND abs:"quantum neural network" AND abs:"Fourier"`; `abs:"interaction" AND abs:"Fourier" AND abs:"re-uploading" AND abs:"multivariate"`; `abs:"entanglement" AND abs:"necessary" AND abs:"quantum machine learning" AND abs:"tabular"` | 6; 0; 0 |
| arXiv | `abs:"Kolmogorov-Arnold" AND abs:"variational quantum circuit"`; `abs:"Kolmogorov-Arnold" AND abs:"quantum" AND (abs:diabetes OR abs:cancer OR abs:heart OR abs:clinical OR abs:medical)`; `abs:QKAN` | 2; 4; 9 |
| OpenAlex | "entanglement topology feature interaction graph quantum circuit tabular classification"; "quantum circuit light cone feature interaction order functional ANOVA" | 100 (L-051 + 1 QSVM "data-driven entanglement" không liên quan sâu); 311 (nhiễu, không liên quan) |
| Web search (extended) | "variational quantum classifier entanglement topology chosen from feature correlation or mutual information graph tabular data" | dẫn tới L-050; không thấy bài dựng entangler graph từ đồ thị MI/interaction |
| WebFetch (full targeted) | arxiv.org/html/2609.35489 (2 lượt), arxiv.org/html/2607.15815, arxiv.org/html/2509.14026, ar5iv 2205.07848 | xem mục 1–4 |
| arXiv id-list | 2607.15815, 2609.35489, 2610.00841, 2205.07848, 2102.04032, 2302.03389, 2411.03450, 2403.09417, 2311.10822, 2506.22555, 2611.01314, 2509.14026, 2510.08650, 1411.4028, 2408.12739, 1911.04974, 1804.11326, 2302.01365, 2606.21570, 2608.04379 | abstract đầy đủ: `search_raw/p34_key_abstracts.txt` |

Truy vấn chưa chạy (nên làm ở vòng sau): Semantic Scholar citing-works của L-037, L-038, L-053, L-004 (snowballing); "Heisenberg picture support" + "Fourier"; "quantum additive model"; tìm các bài 2019–2023 về "data-driven ansatz" bằng Google Scholar.
