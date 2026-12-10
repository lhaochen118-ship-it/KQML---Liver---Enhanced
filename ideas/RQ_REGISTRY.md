# RQ Registry — P5 vòng 1 (Scientific Question Registry + Research Problem Map)

> **Cập nhật 2026-12-10:** file này viết ngày 2026-12-09 (trước E041–E050, review lý thuyết, D-028/D-029); trạng thái trong file có thể lỗi thời (vd. RQ-13..RQ-17 đã được E043/E045–E047 trả lời; Conj T\* đã proved dưới A1–A6; development = DS-08/17/18/19). Trạng thái cập nhật từng RQ/I-xx/CD: `handoff/PHU_LUC_DAY_DU.md` mục A–C; findings mới nhất: `findings/FINDINGS_REGISTRY.md` (tới F-015).

| | |
|---|---|
| Ngày | 2026-12-09 |
| Phase | P5.1 (vòng đầu, sau G1 — D-027, trigger T2) |
| Nguồn | seed `research_questions/RESEARCH_QUESTIONS.md` (RQ-01..RQ-12, **giữ nguyên ID**), `research_gaps/RESEARCH_GAP_MAP.md` (GAP-01..GAP-08), F-001..F-011, H-S01..H-S08, D-020..D-027, `literature/DEEP_READ_SYNTHESIS.md`, `literature/NOVELTY_CHECK*.md` |
| Ràng buộc dữ liệu | Phân vùng theo `docs/PREREGISTRATION.md` §2 **đã cập nhật theo chỉ thị người dùng (2026-12-09, qua phiên chính)**: chỉ dataset uy tín. Giữ: DS-01 ILPD drop18 (exploratory, đối tượng nghiên cứu), DS-08 Cleveland (development), DS-04 Mayo PBC + DS-14 Heart Failure (confirmatory), DS-02 HCV + DS-10 WDBC (sanity). **Bị loại khỏi mọi vùng**: DS-03, DS-05, DS-07, DS-09, DS-11, DS-12, DS-13, DS-15. Dataset thay thế (cohort/RCT bình duyệt) đang được thẩm định, chưa gán vùng ⇒ tài liệu này chỉ nói "development datasets" / "confirmatory datasets". Synthetic vẫn là test bed chính của T-INT. |
| Trạng thái RQ | `open` (chưa có bằng chứng), `partially answered`, `nearly closed`, `closed (finding)`, `reframed`, `parked` |

> Quy ước: mọi câu "đã biết" trích literature ID có trong `literature/LITERATURE_REGISTRY.md`; không có citation ngoài registry. Mọi khẳng định thực nghiệm trỏ tới F-xxx/Exxx. Dòng **[Scratch]** = tính toán nhanh của P5 trong `ideas/scratch/`, **không** phải experiment đăng ký, chỉ dùng để xếp ưu tiên.

---

## 0. Câu hỏi trung tâm sau G1

**RQ\*** (Master Plan §1) được tách (D-020):
- **RQ\*-1q** — link 1 qubit của KQML-Liver (bản đã chạy) đóng góp gì ngoài một trig-poly link bậc 14 có ràng buộc parity (F-001, F-009)? Trạng thái: **nearly closed** (F-010: bỏ/thay PQC không mất AUROC; KQML < LR). Còn lại: alternative "implicit regularization ở n rất nhỏ" (L-058) chưa loại trừ → RQ-01, RQ-16.
- **RQ\*-mq** — với pre-layer tách theo feature + PQC nhiều qubit re-uploading nhiều lớp, entangler theo đồ thị G: (i) tập ANOVA term khả đạt là gì (lý thuyết, Thm C / Prop P2 chờ review — D-022, D-025); (ii) chọn G từ đồ thị tương tác **của target** có lợi gì so với **twin cổ điển cùng support và cùng bậc**? Trạng thái: **partially answered, prior âm** (F-011: EBM cùng cặp ≥ PQC khớp trên mọi family bậc 2; parity3 chờ E041). [Scratch] Fourier twin cổ điển trên support của hyperedge thật cho parity3 đạt AUROC ≥ PQC khớp (xem RQ-13).

## 1. Research Problem Map (tóm tắt)

```mermaid
flowchart LR
  subgraph AUDIT["Vấn đề A — audit KQML-Liver (RQ*-1q)"]
    RQ01[RQ-01 link 1q vs FourierLink] --> RQ16[RQ-16 implicit regularization / prior]
    RQ06[RQ-06 inflation protocol] --> RQ20[RQ-20 meta-audit QK lâm sàng]
    RQ05[RQ-05 faithfulness diễn giải] 
    RQ09[RQ-09 calibration]
  end
  subgraph STRUCT["Vấn đề B — cấu trúc tương tác (RQ*-mq)"]
    RQ02[RQ-02 ANOVA support] --> RQ19[RQ-19 zero lý thuyết có quan trọng khi học?]
    RQ02 --> RQ13[RQ-13 twin trên support khả đạt]
    RQ03[RQ-03 topology khớp] --> RQ14[RQ-14 học đồ thị không oracle]
    RQ03 --> RQ18[RQ-18 all2all: tối ưu hay phương sai?]
    RQ13 --> RQ15[RQ-15 Fourier-wall regime]
    RQ15 --> RQ17[RQ-17 low-rank / entanglement-rank twin]
    RQ04[RQ-04 chi phí dequantize] --> RQ15
  end
  subgraph METHOD["Vấn đề C — mô hình/diễn giải"]
    RQ08[RQ-08 main + residual identifiability]
    RQ11[RQ-11 PQC làm edge KAN]
    RQ21[RQ-21 light-cone additive model cổ điển]
    RQ10[RQ-10 Pareto]
  end
  subgraph DIV["Vấn đề D — divergent (ngoài trục RQ*)"]
    RQ22[RQ-22 cấu trúc của target lâm sàng] 
    RQ23[RQ-23 trần nhãn ILPD]
    RQ24[RQ-24 tỉ lệ dương tính giả 'advantage']
    RQ25[RQ-25 loại ca khó theo test set]
  end
  RQ07[RQ-07 tương tác dữ liệu thật] --> RQ22
  RQ12[RQ-12 protocol chuẩn] --> RQ24
  RQ13 --> RQ12
```

## 2. Registry

Cột: **Vấn đề** — điều chưa biết; **Vì sao quan trọng**; **Công trình hiện tại chưa giải quyết gì** (literature ID); **Hiểu biết thu được** (kể cả khi phương pháp thất bại); **Bằng chứng cần**; **Liên kết** (finding/gap/hypothesis); **Trạng thái**.

### A. Seed (giữ ID, cập nhật sau G1)

| ID | Câu hỏi | Vì sao quan trọng | Chưa giải quyết | Hiểu biết thu được | Bằng chứng cần | Liên kết | Trạng thái |
|---|---|---|---|---|---|---|---|
| RQ-01 | Link PQC 1 qubit sau KAN khác gì KAN + FourierLink cổ điển cùng bậc, ngoài tham số hoá (spectral bias, động lực tối ưu, regularization ngầm)? | Quyết định đóng RQ\*-1q một cách có kiểm soát | L-053/L-058 dùng control yếu (FourierKAN không regularize, KRR post hoc); chưa ai so với FourierLink **ràng buộc parity** (F-009) theo n-sweep | Hoặc đóng hẳn ("link 1 qubit = trig poly parity-constrained"), hoặc cô lập được một prior có ích ở n nhỏ | B1 (FourierLink bậc 14 tune L2 + bản parity-constrained) × B8 n-sweep, development + ILPD | F-001, F-009, F-010, H-S01, GAP-01 | nearly closed |
| RQ-02 | Với m qubit, encoding tách theo feature + đồ thị entanglement + độ sâu quyết định tập ANOVA term khả đạt thế nào? | Cơ sở "reachable-term audit" (B7) để thiết kế topology | L-037 chỉ 1 vòng (App. F); L-035/L-036 cho cận theo path, không đặc trưng theo đồ thị mức ANOVA | Thm C (support = graph ball, generic) + Prop P2 (vật cản GF(2)) — nếu qua review | review độc lập (D-022), kiểm số mạch ngoài lưới E030 | E030, E032, Conj-2, H-S04, GAP-07 | partially answered (proof viết, chưa review) |
| RQ-03 | Topology khớp đồ thị tương tác thật có cải thiện sample efficiency/interaction recovery so với topology tuỳ ý **và** so với surrogate cổ điển cùng cấu trúc? | Tiêu chí α (G2) | L-050/L-051: topology theo tương quan **input**, không thắng nhất quán; không ai dùng đồ thị **của target** + twin cùng support | Nếu âm: "lợi ích là cấu trúc, không lượng tử" (F-011) được củng cố thành kết quả công bố được | E040 → n-sweep, không oracle, ≥ 10 seed, twin cùng bậc | F-011, H-S05, GAP-02 | partially answered (âm trên bậc 2, thăm dò) |
| RQ-04 | Chi phí dequantize hybrid KAN–PQC tăng thế nào theo m, số lần re-upload, kích thước support; có regime tabular ít mẫu nào mà surrogate kém hiệu quả về mẫu? | Điều kiện cần cho bất kỳ lợi thế nào | L-038 lập luận "Fourier wall" (order ≥ 3, phổ joint dày) nhưng không trong hybrid KAN; L-040 cho điều kiện RFF | Bản đồ regime + lý do định lượng | Th4 + quét (order, K, \|S\|, n) | GAP-01, L-038, L-040 | open → tách RQ-15 |
| RQ-05 | Diễn giải trên feature gốc khi input là PCA/FA/LDA + `x·cos x` có trung thực không? | Claim interpretability của bản gốc | Chưa tìm kiếm hệ thống (GAP-05) | Kiểm tra faithfulness tái sử dụng được cho pipeline có projection | deletion/insertion, so EBM/SHAP-LR | H-S07, GAP-05 | open (ưu tiên thấp, T2) |
| RQ-06 | Bao nhiêu phần hiệu năng báo cáo của ILPD/QML-liver đến từ protocol (split, ngưỡng, loại dòng, resampling)? | Độ tin cậy lĩnh vực | L-086/L-087 cho từng yếu tố riêng | Định lượng phân rã cho KQML (đã có) + literature | E010–E013 (xong), P3.6 | F-002, F-003, F-007, F-010, H-S02, GAP-04, GAP-08 | closed cho KQML (finding); literature: partially |
| RQ-07 | Tín hiệu tương tác thật trong dữ liệu xét nghiệm gan có tồn tại và ổn định qua dataset không? | Phạm vi T-INT trên dữ liệu thật | — | E020: không dataset liver nào có tín hiệu tương tác rõ (H-S06). Ca duy nhất có tín hiệu (DS-15) **đã bị loại** khỏi mọi vùng ⇒ hiện **không** có dataset thật nào có bằng chứng tương tác | lặp lại screening trên dataset thay thế khi được duyệt (chỉ mô tả) | H-S06, E020, T2 | partially answered (âm) → reframed thành RQ-22 |
| RQ-08 | Tách KAN main effects + module residual interaction có cải thiện identifiability của tương tác so với KAN 2 tầng tự do? | Interpretability có cơ sở | L-084 (purification fANOVA) chưa áp vào hybrid KAN | Quy tắc thiết kế có hoặc không giá trị | synthetic ground truth, recovery AP | GAP-06, I-03 | open |
| RQ-09 | Class weighting + focal loss ở n nhỏ ảnh hưởng calibration/ngưỡng thế nào? | Reliability | L-081 (focal không giúp KAN) | Mô tả, ưu tiên thấp | ECE/Brier theo epoch | H-S08, F-006 | open (exploratory, thấp) |
| RQ-10 | Kiến trúc nào trên Pareto (AUROC, interpretability, params/qubits) cho tabular y sinh ít mẫu? | Practical value | — | Bảng Pareto confirmatory | P11 | — | parked đến P11 |
| RQ-11 | PQC như edge function trong KAN có inductive bias khác Fourier-KAN cổ điển không? | Quantum-KAN thế hệ mới | L-053 (DARUAN ≈ "quantum-inspired"), L-058/L-059 (tái tạo cổ điển) | Gần như đã trả lời âm trong literature ⇒ chỉ đáng làm nếu nối với RQ-16 | — | GAP-01 | reframed → gộp vào RQ-16 |
| RQ-12 | Có thể biến khung (dequantization ladder + twin cùng support + reachable-term audit + thống kê) thành giao thức chuẩn cho hybrid QML tabular? | Đóng góp γ | L-008, L-038, L-077 có từng mảnh | Protocol + checklist + phần mềm | P4 (xong) + áp dụng lên KQML và 1–2 QK khác | B1–B12, GAP-03/04 | partially answered (protocol đóng băng) |

### B. Mới (P5 vòng 1)

| ID | Câu hỏi | Vì sao quan trọng | Chưa giải quyết | Hiểu biết thu được (kể cả khi âm) | Bằng chứng cần | Liên kết | Trạng thái |
|---|---|---|---|---|---|---|---|
| RQ-13 | Một **twin cổ điển trên support khả đạt** (Fourier/tensor-product logistic trên các tập feature trong reachable set của mạch; GA2M/JOINT trên cùng tập) có tái tạo **toàn bộ** lợi ích của PQC topology khớp, ở **mọi bậc** tương tác (kể cả bậc 3 thuần) không? | Đây là câu hỏi quyết định β/γ: nếu twin luôn đủ, đóng góp là "certificate" chứ không phải lợi thế | L-038 có twin GAM/GA2M/JOINT nhưng không gắn với reachable set của một mạch cụ thể; L-039 surrogate học tần số, không khớp support theo đồ thị | Nếu đúng: kết luận mạnh, tổng quát "support quyết định, mạch không"; nếu sai: chỉ ra chính xác vùng mạch hơn twin | twin oracle + twin học trong inner CV vs PQC khớp, mọi family E040, seed 0–9 | F-011, E040, E041, B4/B5 | open; [Scratch] parity3: Fourier twin (3 feature hyperedge, K = 1–2) − pqc_matched = +0.028 (n = 200, 4/5 seed dương), +0.003…+0.005 (n = 1000) |
| RQ-14 | Đồ thị tương tác (cặp **và** hyperedge) có học được đủ tốt trong inner CV ở n nhỏ không, và sai số ước lượng đồ thị lan truyền thế nào vào mô hình thiết kế theo topology (lượng tử hay cổ điển)? | G2-α yêu cầu báo cáo không oracle; mọi lợi ích oracle đều có thể biến mất | L-050 chọn ngưỡng không rõ thủ tục; chưa ai đo "giá của oracle" | Đường cong "chất lượng đồ thị → AUROC" cho từng lớp mô hình; nếu PQC nhạy hơn twin với cạnh sai thì đó là bất lợi đo được | FAST/H-statistic/twin-L1 trong inner CV; precision/recall đồ thị; ΔAUROC oracle − learned | E040 (ebm_auto AP 1.0 ở n = 1000), H-S05 | open |
| RQ-15 | Có regime (bậc tương tác k, tần số K, kích thước support \|S\|, n) mà số tham số/mẫu cần cho twin tăng như (2K+1)^\|S\| trong khi PQC tăng tuyến tính, và lợi thế mẫu của PQC xuất hiện thật (Fourier wall)? | Cửa sổ α trung thực duy nhất còn lại | L-038 nêu lập luận và tiên đoán "dataset y tế refuse"; chưa có kiểm tra có kiểm soát trong hybrid với n-sweep và twin low-rank | Bản đồ regime: nếu không có cửa sổ ⇒ kết luận âm có điều kiện rõ; nếu có ⇒ đặc tả hẹp, synthetic-only | quét có kiểm soát + twin đầy đủ + twin low-rank (RQ-17) | L-038, L-040, RQ-04 | open |
| RQ-16 | Tham số hoá PQC (đa tạp hệ số độ đo 0, F-009; phân rã biên độ theo tần số, O-001) có tạo **prior** khác với Fourier link cùng support không, và prior đó có tái tạo được bằng regularization cổ điển (spectral decay, parity) không? | Alternative (a) duy nhất còn sống của H-S01 | L-058 (implicit regularization, control KRR post hoc), L-032/L-034/L-095 (spectral bias, abstract) — chưa so với Fourier prior **khớp phổ** | Nếu tái tạo được: đóng RQ\*-1q hoàn toàn; nếu không: một inductive bias cụ thể có thể mô tả | so sánh phân phối hàm ở init + sau train; Fourier với decay khớp; n-sweep | H-S01, H-S03, O-001, F-009 | open |
| RQ-17 | PQC đã train có hệ số Fourier dạng tensor **hạng thấp** theo cấu trúc đồ thị (L-099: không entangle ⇒ rank-một), và một twin cổ điển low-rank (CP/TT/MPS) cùng cấu trúc có khép được mọi khoảng cách còn lại (kể cả trong RQ-15)? | Phản biện mạnh nhất cho mọi claim "Fourier wall" | L-043 (VQML ⊂ MPS), L-059 (QKAN tái tạo bằng TN) — chưa theo đồ thị tương tác của target, chưa trên ANOVA | Nếu đúng: dequantization có cấu trúc, đóng cửa sổ α; nếu sai: đo được "entanglement rank" cần thiết | ước lượng rank của tensor hệ số; twin CP/TT cùng tham số | L-043, L-059, L-099, B12 | open |
| RQ-18 | Vì sao PQC all-to-all (support ⊇ support khớp) kém PQC khớp (E040: −0.08…−0.25)? Do **phương sai** (lớp hàm lớn hơn), **tối ưu hoá** (landscape/gradient), hay **vật cản cấu trúc** (term bị triệt tiêu / pha trộn)? | Phân biệt cơ chế: nếu là tối ưu hoá thì "topology học được" có thể là thủ thuật huấn luyện, không phải inductive bias | L-009/L-045 (barren plateau) chung chung; chưa ai tách 3 nguyên nhân ở regime tabular nhỏ | Cơ chế của "topology matters" | twin all-pairs cùng support (phương sai), khởi tạo từ nghiệm khớp + đo gradient (tối ưu hoá), audit B7 | E040, F-011 | open |
| RQ-19 | Các zero lý thuyết (term triệt tiêu theo Prop P2 / Thm T) có **quan trọng khi học** không: topology mà audit dự đoán triệt tiêu term mục tiêu có học kém tương ứng? | Biến lý thuyết kỹ thuật thành design rule có giá trị thực nghiệm | L-035 p.8 ghi nhận tần số mất không giải thích được; L-036 selection rules không đo hệ quả học | Nếu có: đóng góp lý thuyết + thực nghiệm khép kín; nếu không: lý thuyết chỉ mô tả | thí nghiệm có kiểm soát: target đặt đúng vào term bị triệt tiêu (ring-4) vs không | E030, D-022, D-025, B7 | open |
| RQ-20 | Trong literature Quantum-KAN/QML lâm sàng, bao nhiêu claim có đủ control (B1–B12) và bao nhiêu sẽ không sống sót dưới twin/dequantization? | Đóng góp γ ở cấp lĩnh vực | L-077 làm "attribution audit" cho intrusion detection; chưa cho QK lâm sàng | Bảng audit có hệ thống (meta-research) | rà soát văn bản (không chạy lại) cho L-053, L-063, L-071, L-028e, L-028f, L-073 | GAP-04, L-077 | open |
| RQ-21 | Từ cấu trúc readout Σ_j w_j⟨Z_j⟩ (mỗi số hạng phụ thuộc graph ball B_G(j, r)), có thể suy ra một **họ mô hình cổ điển diễn giải được** ("light-cone additive model": tổng các hàm trên các ball của đồ thị) cạnh tranh với GA2M và PQC? | Kênh β: quantum-inspired → cổ điển có ích | L-083 (KA unit có ANOVA đóng, bậc 3–6), L-002 (multiplication nodes) gần nhưng không theo đồ thị | Mô hình cổ điển mới hoặc chứng cứ rằng GA2M/JOINT đã đủ | spec + so với EBM/JOINT/PQC trên synthetic có cấu trúc lân cận | Thm C, L-083, L-002 | open |

### C. Divergent pass (bắt buộc) — **ngoài trục RQ\***

Các câu hỏi dưới đây **không** hỏi về đóng góp của module lượng tử. Chúng được sinh bằng *mechanism inversion* ("vì sao dữ liệu lâm sàng không cần tương tác?"), *failure-driven* ("vì sao mọi mô hình kẹt ở AUROC ~0.77 trên ILPD?") và *meta-science* ("protocol thông dụng sinh 'advantage' giả bao nhiêu lần?").

| ID | Câu hỏi | Vì sao quan trọng | Chưa giải quyết | Hiểu biết thu được | Bằng chứng cần | Liên kết | Trạng thái |
|---|---|---|---|---|---|---|---|
| RQ-22 | Target lâm sàng trên dataset uy tín đã giữ có cấu trúc gì (additive? đơn điệu? tần số thấp? tỉ phần tương tác?) — và cấu trúc đó dự đoán được lớp mô hình nào thắng? | Giải thích *vì sao* E020 không thấy tương tác; định vị mọi mô hình tương tác (lượng tử hay không) | L-038 §8 tiên đoán "refuse" bằng lập luận; L-010 cho tree vs DL; chưa có đo cấu trúc target lâm sàng theo ANOVA + đơn điệu + phổ | "Structural profile" của dataset lâm sàng — tái sử dụng làm sàng lọc B11 | EBM shape (đơn điệu, phổ), tỉ phần pair/3-way, so với synthetic | E020, H-S06, RQ-07 | open |
| RQ-23 | Trần AUROC ~0.75–0.77 của ILPD (F-004; E020 mọi lớp mô hình trong ±0.03) do giới hạn thông tin/nhãn (label validity "expert") hay do mô hình? | Xác định ILPD có thể là nơi chứng minh *bất kỳ* phương pháp nào không | L-086 cho LR 0.754 nhưng không phân tích trần | Nếu trần do nhãn: mọi claim tăng AUROC lớn trên ILPD là nghi vấn (hỗ trợ γ) | đồng thuận mô hình đa lớp, ước lượng Bayes-error/label-noise, learning curve | F-004, F-002, GAP-04 | open |
| RQ-24 | Với protocol phổ biến trong paper QML tabular (1 split, n ≈ 500, nhiều cấu hình, chọn trên test), tỉ lệ "phát hiện lợi thế lượng tử" **dương tính giả** khi hai mô hình thật sự tương đương là bao nhiêu? | Lượng hoá vấn đề lĩnh vực; đóng góp γ độc lập kết quả của PQC | L-008, L-075 (edge bám sai số baseline), L-087 (SMOTE) — chưa có mô phỏng tỉ lệ FP có cấu hình | Con số + công cụ; bằng chứng cho protocol B9 | mô phỏng trên ILPD/synthetic với hai mô hình tương đương đã biết (vd. C00 vs C01, F-010) | F-010, F-003, L-008, L-075 | open |
| RQ-25 | Loại "ca khó" dựa trên lỗi phân loại ở test set (F-007) thổi phồng metric bao nhiêu, theo hàm của độ khó và tỉ lệ loại, và có phát hiện được từ dữ liệu công bố không? | Integrity; liên quan trực tiếp tới cấu hình drop18 đang là chính (D-024) | GAP-08 mới chỉ là quan sát | Công thức/mô phỏng inflation + quy tắc phát hiện; hỗ trợ trình bày trung thực D-024 | mô phỏng loại k ca khó; đối chiếu drop18 vs keep18 (đã có E011–E013) | F-002, F-007, D-024, GAP-08 | open |

## 3. Danh sách ưu tiên (đầu vào cho Idea Bank và Hypotheses)

Ưu tiên theo (giá trị khi kết quả âm) × (khả năng thay đổi quyết định G2) × (chi phí):
1. **RQ-13** (twin trên support khả đạt, mọi bậc) — quyết định β vs γ; rẻ (cổ điển); scratch đã cho tín hiệu.
2. **RQ-14 + RQ-03** (không oracle + n-sweep) — thí nghiệm pre-register của H-S05.
3. **RQ-15 + RQ-17** (Fourier wall + low-rank twin) — cửa sổ α trung thực duy nhất; có cả khả năng đóng nó.
4. **RQ-01 + RQ-16** (đóng RQ\*-1q với B1 parity + prior) — cần cho audit paper.
5. **RQ-02 + RQ-19** (lý thuyết + zero có quan trọng không) — chờ review D-022.
6. **RQ-24, RQ-22** (divergent, γ độc lập kết quả PQC).
7. RQ-18, RQ-21, RQ-12/RQ-20, RQ-08, RQ-23, RQ-25; thấp: RQ-05, RQ-09, RQ-10, RQ-11.

Tổng: **25 RQ** (12 seed giữ ID, trong đó RQ-11 reframed; 9 mới trên trục RQ\*; 4 divergent ngoài trục) + RQ\*-1q/RQ\*-mq.
