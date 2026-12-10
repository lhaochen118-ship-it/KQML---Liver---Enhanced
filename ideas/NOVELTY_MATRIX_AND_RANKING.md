# Novelty Matrix, Idea Ranking & Candidate Directions — P5 vòng 1 (P5.3)

> **Cập nhật 2026-12-10:** file này viết ngày 2026-12-09 (trước E041–E050, review lý thuyết, D-028/D-029); trạng thái trong file có thể lỗi thời (vd. RQ-13..RQ-17 đã được E043/E045–E047 trả lời; Conj T\* đã proved dưới A1–A6; development = DS-08/17/18/19). Trạng thái cập nhật từng RQ/I-xx/CD: `handoff/PHU_LUC_DAY_DU.md` mục A–C; findings mới nhất: `findings/FINDINGS_REGISTRY.md` (tới F-015).

| | |
|---|---|
| Ngày | 2026-12-09 |
| Đầu vào | `ideas/IDEA_BANK.md` (I-01..I-53), `ideas/RQ_REGISTRY.md`, `literature/LITERATURE_REGISTRY.md`, `literature/NOVELTY_CHECK.md`, `literature/NOVELTY_CHECK_THEORY_2026-12-09.md`, `literature/DEEP_READ_SYNTHESIS.md` |
| Phạm vi novelty | **novel-as-far-as-searched** theo registry hiện có (99 mục; 12 đọc toàn văn P3.3 + L-035/L-036/L-097 cho lý thuyết). Không có tìm kiếm mới ở P5. Ý tưởng chưa có đối chiếu literature trong registry được ghi `[UNVERIFIED]` ở cột verdict. |
| Ràng buộc dữ liệu | chỉ synthetic + DS-01 ILPD (exploratory) + "development datasets" / "confirmatory datasets" theo phân vùng cập nhật (người dùng 2026-12-09: chỉ dataset uy tín; DS-03/05/07/09/11/12/13/15 bị loại). Không hướng nào dựa vào dataset đã loại. |

---

## 1. Novelty matrix

Cụm literature (cột): **QF1** link/PQC 1 biến = trig poly (L-004, L-029, L-030, L-053) · **DQ** classical surrogate / RFF (L-006, L-007, L-039, L-040, L-041) · **TN** dequantization tensor network (L-043, L-059) · **LC** support / light-cone / selection rules (L-033, L-035, L-036, L-037, L-098) · **FW** Fourier wall + twin GAM/GA2M/JOINT (L-038) · **TOP** topology từ dữ liệu (L-050, L-051, L-099) · **CB** benchmark/contrarian/attribution (L-008, L-058, L-074, L-075, L-077) · **SB** spectral bias (L-032, L-034, L-095) · **IA** fANOVA / GA2M / KA unit / mult. node (L-002, L-012, L-083, L-084) · **INT** integrity / thống kê (L-020, L-021, L-023, L-086, L-087).

Ký hiệu: ● lõi ý tưởng đã có trong cụm đó · ◐ một phần / thiết lập khác · ○ không thấy · — không liên quan. Verdict: **K** known · **PK** partially known (khoảng trống rõ) · **N** novel-as-far-as-searched · **U** chưa đối chiếu đủ `[UNVERIFIED]`.

| Idea | QF1 | DQ | TN | LC | FW | TOP | CB | SB | IA | INT | Verdict | Phần còn lại có thể claim |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| I-01 ladder | ◐ | ● | ○ | — | ◐ | — | ◐ | — | — | — | PK | thang lồng nhau + nấc parity (F-009) |
| I-08 spectral bias | ◐ | — | — | — | — | — | — | ● | — | — | PK→K | control init khớp phổ trong hybrid |
| I-11 parity FourierLink + control dof | ● (lớp hàm) | ◐ | — | — | — | — | ◐ (L-058) | — | — | — | N (control) | tách "số bậc tự do" vs "hình dạng đa tạp" |
| I-12 PQC-as-prior | ◐ | ◐ | — | ◐ (L-033) | — | — | ◐ (L-058) | ◐ | — | — | PK | MAP với prior khớp phổ |
| I-13 init khớp hàm | ◐ | — | — | — | — | — | — | ◐ | — | — | PK (U) | tách tham số hoá khỏi điểm xuất phát |
| I-14 head-swap latent | ● (L-030 §4) | ◐ | — | — | — | — | ◐ (L-008) | — | — | — | K (kiểm soát) | không claim; dùng như control |
| I-02 interaction-structured entanglement | — | — | — | ◐ (L-037) | ◐ | ◐ (input-graph) | — | — | — | — | PK | đồ thị **của target** (đã là arm của I-15/I-22) |
| I-15 reachable-support twin | — | ● (tinh thần) | ◐ | ◐ (support) | ◐ (twin GA2M/JOINT) | — | ◐ | — | ◐ | — | **PK** | twin suy trực tiếp từ reachable set ANOVA của mạch nhiều lớp, so với PQC topology theo target, mọi bậc |
| I-16 đồ thị không oracle | — | — | — | — | — | ◐ (τ không rõ) | — | — | ● (FAST/H) | ◐ | PK | "giá của oracle" theo lớp mô hình |
| I-17 ball-cover design | — | — | — | ◐ (L-037 placement) | — | ◐ (L-099) | — | — | — | — | N (U) | bài toán phủ hyperedge bằng graph ball + ràng buộc GF(2) |
| I-18 audit-driven repair | — | — | — | ◐ (L-035 p.8, L-036) | — | — | — | — | — | — | N | hệ quả học của zero cấu trúc |
| I-19 all2all decomposition | — | — | — | ◐ | ◐ (encoding vs variational) | — | ◐ | — | — | — | PK (U) | đồng luân topology bằng CPhase(γ) |
| I-20 low-rank twin | — | ◐ | ● (MPS/TN) | — | — | ◐ (L-099 rank-một) | — | — | ◐ (KA unit) | — | PK | theo đồ thị tương tác target + ANOVA |
| I-21 Fourier-wall map | — | ◐ (L-040 điều kiện) | ◐ | — | ● (lập luận) | — | — | — | — | — | PK | quét có kiểm soát + twin low-rank + n-sweep |
| I-22 n-sweep budget bằng nhau | — | — | — | — | — | — | ● (L-058 Fig.4) | — | — | ◐ | K (thiết kế) | bằng chứng, không novelty |
| I-23 entanglement trained (B12) | — | — | ● (L-059) | — | — | — | — | — | — | — | PK | có kiểm soát support |
| I-24 vị trí entangler | — | — | — | ● (L-037 Lemma 2) | ● | — | — | — | — | — | K | unit test |
| I-25 PQC làm detector | — | — | — | — | — | — | ◐ | — | ● (NID/FAST tốt hơn) | — | K (âm) | — |
| I-26 interventional vs conditional | — | — | — | — | — | ◐ | — | — | ● (L-016, L-084) | — | PK | hệ quả cho topology |
| I-27 ngân sách qubit | — | — | — | ◐ | — | — | — | — | — | — | PK (U) | graph-aware selection cho light-cone |
| I-03 main + residual | — | — | — | — | ◐ | — | — | — | ● (purification) | — | PK | áp vào hybrid, residual PQC vs twin |
| I-04 PQC edge KAN | ● (L-053, L-054) | ● | ● (L-059) | — | — | — | ● | — | — | — | **K** | — |
| I-09 Fourier-KAN cấu trúc | ◐ | ◐ | — | — | — | — | — | — | ● (L-002 mult. node) | — | PK→K | chọn cấu trúc từ đồ thị target |
| I-28 separable KAN–PQC | ◐ (L-053) | — | — | ◐ | — | — | — | — | — | — | N (U) | hybrid KAN–PQC giữ ANOVA theo feature |
| I-29 LCAM | — | — | — | ◐ (lấy cảm hứng) | ◐ (JOINT) | — | — | — | ◐ (L-083) | — | PK (U) | neighborhood từ lý thuyết + đồ thị target |
| I-30 heredity | — | — | — | — | — | — | — | — | ● | — | K | — |
| I-31 control cùng bậc | — | — | — | — | ● | — | — | — | ● | — | K (công cụ) | — |
| I-32 structure-first trainability | — | — | — | ◐ | — | ◐ (L-099) | — | — | — | — | PK (U) | chi phí mạch, không phải lợi thế |
| I-05 Thm C / Prop P2 | ◐ | — | — | ◐ (L-037 1 vòng; L-036 path bound) | — | — | — | — | — | — | **N** (Thm C, P2; theo D-025) | chiều đủ L > 1; vật cản GF(2) theo đồ thị |
| I-33 audit tool | — | — | — | ◐ (L-035 thuật toán mũ) | ◐ | — | — | — | — | — | PK | audit đa thức theo đồ thị + twin tự động |
| I-34 hạng Jacobian | ◐ (F-009, 1 qubit) | — | — | — | — | — | — | — | — | — | PK (U) | nhiều qubit, so với chiều twin |
| I-35 phản ví dụ Conj T\* | — | — | — | ◐ (L-036 thực nghiệm 203/204) | — | — | — | — | — | — | PK | tìm kiếm đối kháng có hướng |
| I-36 cận generalization | — | ◐ (L-041) | — | ◐ (L-036 ceiling) | — | — | — | — | — | — | U | — |
| I-06 synthetic benchmark | — | — | — | — | ◐ | — | ◐ | — | — | — | PK | ground truth ANOVA cho hybrid KAN–PQC |
| I-10 protocol | — | — | — | — | — | — | ◐ | — | — | ● | K/PK | — |
| I-37 certify-before-claim | — | ◐ | — | ◐ | ◐ | — | ◐ (L-077) | — | — | ◐ | PK | gói tự động suy control từ mạch |
| I-38 meta-audit QK | — | — | — | — | — | — | ◐ (L-077 domain khác) | — | — | ◐ | PK | QK lâm sàng |
| I-39 ILPD inflation | — | — | — | — | — | — | — | — | — | ● (L-086, L-087) | K | — |
| I-07 faithfulness | — | — | — | — | — | — | — | — | ◐ | — | U | — |
| I-40 ổn định recovery | — | — | — | — | — | — | — | — | ◐ | — | PK (U) | — |
| I-41 calibration | — | — | — | — | — | — | — | — | — | ◐ (L-081) | K | — |
| ⟂ I-42 FP-rate advantage | — | — | — | — | — | — | ◐ (L-008, L-075) | — | — | ◐ | **PK** | con số + mô phỏng cấu hình cho QML tabular |
| ⟂ I-43 inflation hard-case | — | — | — | — | — | — | — | — | — | ◐ (L-020) | PK (U) | mô hình định lượng cho tiêu chí kiểu L-028f |
| ⟂ I-44 hồ sơ cấu trúc target | — | — | — | — | ◐ (lập luận §8) | — | ◐ (L-010) | — | ◐ | — | PK | đo hệ thống trên dataset uy tín |
| ⟂ I-45 trần nhãn ILPD | — | — | — | — | — | — | — | — | — | ◐ (L-086) | U | — |
| ⟂ I-46 đơn điệu lâm sàng | — | — | — | — | — | — | — | — | ● | — | K | — |
| ⟂ I-47 transport cohort | — | — | — | — | — | — | — | — | ◐ | — | U | — |
| ⟂ I-48 decision curve | — | — | — | — | — | — | — | — | — | ● (L-022) | K | — |
| ⟂ I-49 chi phí tính toán | — | — | — | — | — | — | ◐ | — | — | — | K | — |
| ⟂ I-50 analog GNN của Thm C | — | — | — | ◐ | — | — | — | — | — | — | U (gần chắc folklore) | remark |
| ⟂ I-51 TabPFN | — | — | — | — | — | — | ◐ | — | — | — | K (baseline L-011) | — |
| ⟂ I-52 phân rã phương sai | — | — | — | — | — | — | — | — | — | ● | K | — |
| ⟂ I-53 synthetic twin của dataset | — | — | — | — | ◐ | — | — | — | — | — | PK (U) | hiệu chỉnh generator theo hồ sơ cấu trúc |

Nhận xét đối kháng: không ý tưởng nào có verdict N ở mức **đóng góp chính** một mình; N chỉ ở mức lemma (I-05), control (I-11), design rule (I-17, I-18), kiến trúc cầu nối (I-28, chưa đối chiếu đủ). Giá trị công bố nằm ở **tổ hợp** (I-15 + I-21 + I-05/I-33 + I-42) — nhất quán F-008.

---

## 2. Ranking: value × feasibility × information gain

Thang 1–5. **V** (value): giá trị khoa học **kể cả khi kết quả âm**. **F** (feasibility): compute + rủi ro cài đặt + dữ liệu có sẵn (phân vùng mới). **G** (information gain): khả năng thay đổi quyết định G2 / phân biệt giả thuyết cạnh tranh. Score = V·F·G (tối đa 125). Kịch bản = kịch bản G2 mà ý tưởng phục vụ.

| Hạng | Idea | V | F | G | Score | Kịch bản | Ghi chú |
|---|---|---|---|---|---|---|---|
| 1 | I-15 reachable-support twin | 5 | 5 | 5 | 125 | β/γ (quyết định α) | scratch parity3 đã cho tín hiệu ≈ |
| 2 | ⟂ I-42 FP-rate advantage | 5 | 5 | 4 | 100 | γ (độc lập kết quả PQC) | rẻ, có giá trị lĩnh vực |
| 3 | I-21 Fourier-wall map | 5 | 3 | 5 | 75 | α window / β | cửa sổ α trung thực duy nhất |
| 3 | I-22 n-sweep budget bằng nhau | 5 | 3 | 5 | 75 | mọi | test pre-register H-S05 |
| 5 | I-11 parity FourierLink + dof control | 4 | 4 | 4 | 64 | β/γ | đóng RQ\*-1q |
| 5 | I-16 đồ thị không oracle | 4 | 4 | 4 | 64 | mọi | bắt buộc G2-α(i) |
| 5 | I-19 all2all decomposition | 4 | 4 | 4 | 64 | β | cơ chế "topology matters" |
| 5 | I-34 hạng Jacobian | 4 | 4 | 4 | 64 | β | tiên đoán cho I-21 |
| 5 | ⟂ I-44 hồ sơ cấu trúc target | 4 | 4 | 4 | 64 | γ | giải thích T2 |
| 10 | I-35 phản ví dụ Conj T\* | 3 | 5 | 4 | 60 | β (lý thuyết) | rẻ, bắt buộc trước claim |
| 10 | I-37 certify-before-claim | 5 | 4 | 3 | 60 | γ | gói đóng góp |
| 12 | I-20 low-rank twin | 4 | 3 | 4 | 48 | β | phản biện cho I-21 |
| 12 | I-33 audit tool | 4 | 4 | 3 | 48 | β/γ | B7 |
| 12 | ⟂ I-53 synthetic twin dataset | 4 | 3 | 4 | 48 | γ | phụ thuộc I-44 |
| 15 | I-01 ladder | 3 | 5 | 3 | 45 | γ | phần lớn đã làm (E012) |
| 15 | I-12 PQC-as-prior | 3 | 5 | 3 | 45 | β | |
| 15 | I-18 audit-driven repair | 3 | 5 | 3 | 45 | β | RQ-19 |
| 15 | ⟂ I-43 inflation hard-case | 3 | 5 | 3 | 45 | γ | integrity D-024 |
| 15 | ⟂ I-45 trần nhãn ILPD | 3 | 5 | 3 | 45 | γ | |
| 20 | I-05 Thm C / P2 | 3 | 4 | 3 | 36 | β | chờ review D-022 |
| 20 | I-27 ngân sách qubit | 3 | 4 | 3 | 36 | β | |
| 20 | I-29 LCAM | 3 | 4 | 3 | 36 | β (method) | chỉ sau G2 |
| 20 | I-32 structure-first | 3 | 4 | 3 | 36 | β | phụ thuộc I-19 |
| 24 | I-13 init khớp hàm | 3 | 5 | 2 | 30 | β | |
| 24 | I-06, I-10, I-38 | 3 | 5 | 2 | 30 | γ | thành phần của I-37 |
| 24 | I-31 control cùng bậc | 3 | 5 | 2 | 30 | — | công cụ (gộp I-15/I-37) |
| 28 | I-03 main + residual | 3 | 3 | 3 | 27 | α/β method | sau G2 |
| 28 | I-28 separable KAN–PQC | 3 | 3 | 3 | 27 | α/β | cầu nối hybrid |
| 30 | I-17 ball-cover design | 3 | 4 | 2 | 24 | β | |
| 30 | ⟂ I-50 analog GNN | 3 | 4 | 2 | 24 | β (remark) | |
| 32 | I-08 spectral bias | 2 | 5 | 2 | 20 | β | gộp vào I-12 |
| 32 | I-14 head-swap | 2 | 5 | 2 | 20 | γ | control của I-11 |
| 32 | I-23 entanglement trained | 2 | 5 | 2 | 20 | γ | hậu xử lý |
| 32 | I-30 heredity | 2 | 5 | 2 | 20 | — | thành phần I-16 |
| 32 | I-40 ổn định recovery | 2 | 5 | 2 | 20 | γ | metric phụ |
| 37 | I-09 Fourier-KAN cấu trúc | 3 | 3 | 2 | 18 | β method | sau G2 |
| 38 | I-07 faithfulness | 2 | 4 | 2 | 16 | γ | ưu tiên thấp (T2) |
| 38 | I-26 interventional/conditional | 2 | 4 | 2 | 16 | γ | |
| 40 | I-02 interaction-structured entanglement | 2 | 3 | 2 | 12 | — | đã thành arm của I-15/I-22 |
| 40 | ⟂ I-51 TabPFN | 2 | 3 | 2 | 12 | — | baseline (B3) |
| 42 | ⟂ I-48 decision curve; ⟂ I-49 chi phí | 2 | 5 | 1 | 10 | — | thành phần báo cáo P11 |
| 44 | ⟂ I-47 transport cohort | 3 | 1 | 3 | 9 | — | parked (thiếu dữ liệu) |
| 45 | I-36 cận generalization; ⟂ I-46 đơn điệu | 2 | 2–4 | 1–2 | 8 | — | thấp |
| 47 | I-24 vị trí entangler; I-25 detector; I-39 ILPD inflation; I-41 calibration; ⟂ I-52 phân rã phương sai | 1 | 5 | 1 | 5 | — | gộp/loại (§4) |
| 52 | I-04 PQC edge KAN | 1 | 4 | 1 | 4 | — | loại (known) |

---

## 3. Candidate research directions (≤ 10 → **9**)

Mỗi hướng gom ý tưởng có cùng thí nghiệm/đóng góp. Xếp theo (điểm ý tưởng lõi) × (khả năng quyết định G2) × (giá trị khi âm). Giả thuyết tương ứng: `hypotheses/HYPOTHESES_P5_ROUND1.md`; thứ tự kiểm chứng: `ideas/PRIORITY_AND_DEPENDENCIES.md`.

| Hạng | Hướng | Ý tưởng | Câu hỏi | Đóng góp nếu đúng / nếu sai | Kịch bản | Hypotheses |
|---|---|---|---|---|---|---|
| **1** | **CD-1 Reachable-support twin certification** — mọi lợi ích của PQC topology khớp được tái tạo bởi twin cổ điển cùng support và cùng bậc, ở mọi bậc tương tác | I-15, I-31, I-33, (I-20) | RQ-13, RQ-03 | Đúng: kết quả trung tâm β/γ, tổng quát hoá F-011 sang bậc ≥ 3 / Sai: định vị chính xác ô PQC > twin (khởi đầu α hẹp) | β/γ (quyết định α) | H-P09, H-P10, H-P11 |
| **2** | **CD-2 Topology không oracle + n-sweep (test pre-register H-S05)** | I-16, I-22, I-30, I-02 | RQ-14, RQ-03 | Đúng (PQC không hơn): G2 β/γ có bằng chứng đủ 10 seed / Sai: tiêu chí α(i) | mọi | H-P12, H-P13, H-P14 |
| **3** | **CD-3 Fourier-wall regime + low-rank twin + đếm bậc tự do** | I-21, I-20, I-34 | RQ-15, RQ-17, RQ-04 | Không có cửa sổ: kết luận âm có điều kiện rõ, đóng lập luận L-038 cho hybrid / Có cửa sổ: α synthetic-only, đặc tả hẹp | α window / β | H-P15, H-P16, H-P17 |
| 4 | **CD-7 ⟂ Meta-science của claim QML tabular** — FP-rate, inflation hard-case, certify-before-claim, meta-audit | I-42, I-43, I-37, I-38, I-10, I-52 | RQ-24, RQ-25, RQ-20, RQ-12 | Đóng góp γ độc lập với kết quả PQC | γ | H-P22, H-P23 |
| 5 | **CD-5 Đóng RQ\*-1q có kiểm soát** — parity FourierLink, control dof, prior khớp phổ, init khớp hàm | I-11, I-12, I-13, I-14, I-01, I-08 | RQ-01, RQ-16 | Đóng RQ\*-1q với cơ chế / tìm được prior có ích (β nhỏ) | β/γ | H-P01, H-P02, H-P03 |
| 6 | **CD-6 Lý thuyết support + vật cản, kiểm chứng đối kháng và hệ quả học** | I-05, I-35, I-18, I-33, (I-50 remark) | RQ-02, RQ-19 | Lemma + design rule có hệ quả thực nghiệm / refuted → negative result | β | H-P04, H-P05, H-P06 |
| 7 | **CD-4 Cơ chế của "topology matters"** — phương sai vs tối ưu hoá vs vật cản; structure-first; entanglement | I-19, I-32, I-23, I-24 | RQ-18 | Phân biệt inductive bias với thủ thuật tối ưu hoá | β | H-P07, H-P08 |
| 8 | **CD-8 ⟂ Cấu trúc của target lâm sàng + trần nhãn + synthetic twin của dataset** | I-44, I-45, I-53 | RQ-22, RQ-23 | Giải thích T2; cầu nối synthetic ↔ thật | γ | H-P19, H-P20, H-P21 |
| 9 | **CD-9 Phương pháp có điều kiện (chỉ mở sau G2)** — LCAM, separable KAN–PQC, KAN-main + residual, Fourier-KAN cấu trúc | I-29, I-28, I-03, I-09, I-27 | RQ-21, RQ-08 | β method nếu vượt EBM ở ≥ 1 metric phụ; nếu không → γ | β (α nếu CD-1/3 dương) | H-P18 |

Ghi chú phân bổ: CD-1, CD-2, CD-7 là "bảo hiểm" của dự án — cho kết quả công bố được ở mọi kịch bản. CD-3 là nơi duy nhất α còn khả dĩ; được giữ dù prior âm vì information gain cao và chi phí vừa phải. CD-9 không chạy trước G2 (Master Plan: G2 trước P8).

---

## 4. Ý tưởng bị loại / gộp / tạm dừng và lý do

| Idea | Quyết định | Lý do (bằng chứng) |
|---|---|---|
| I-04 PQC làm edge function KAN có điều khiển phổ | **Loại** | Known: L-053 (DARUAN, tự nhận "quantum-inspired"), L-054, L-058, L-059 (tái tạo cổ điển); Prop-1 ⇒ mỗi edge = trig poly 1 biến. Phần còn giá trị (prior) gộp vào I-12. |
| I-25 PQC all2all làm detector tương tác | **Loại** | Đã có bằng chứng âm: E040 AP 0.10–0.73 vs ebm_auto 1.0 (n = 1000). Ghi như dòng kết quả âm trong I-37. |
| I-24 Vị trí entangler (encoding vs variational) | **Gộp** vào I-33 (unit test của audit) | L-037 Lemma 2 + L-038 đã có; tiên đoán lý thuyết chính xác ⇒ không phải câu hỏi mở. |
| I-39 Bảng inflation ILPD | **Gộp** vào I-38 | L-086, L-087 đã làm phần lớn; P3.6 đã có bảng. |
| I-52 Phân rã phương sai | **Gộp** vào I-42 | Là thành phần phân tích, không phải câu hỏi riêng. |
| I-31 Control cùng bậc | **Gộp** vào I-15/I-37 | Công cụ; đã là yêu cầu PREREG §3.3. |
| I-30 Heredity | **Gộp** vào I-16 | Kinh điển; chỉ là một estimator đồ thị (có adversarial case xor/parity3 nơi nó phải thất bại). |
| I-02 Interaction-structured entanglement (seed) | **Gộp** thành arm của I-15/I-22 | Sau F-011 không còn là phương pháp α độc lập; giữ như arm "PQC khớp". |
| I-08 Spectral bias | **Gộp** vào I-12 (CD-5) | Cùng thí nghiệm (phổ ở init + init khớp phổ); novelty risk M–H (L-032/L-034/L-095). |
| I-41 Calibration (H-S08) | **Hạ ưu tiên** (exploratory, ngoài claim) | Không liên quan G2; PREREG xếp H-S08 exploratory. |
| I-07 Faithfulness diễn giải gốc | **Hạ ưu tiên** | T2: liver là case study; giá trị chỉ cho phần audit; PF-05 chưa có script gốc. |
| I-36 Cận generalization qua trần biên độ | **Hạ ưu tiên** | Rủi ro cao ra cận lỏng vô nghĩa; không cần cho G2. |
| I-46 Ràng buộc đơn điệu lâm sàng | **Hạ ưu tiên** (chỉ làm nếu I-44 cho thấy target đơn điệu mạnh) | Monotone GAM kinh điển. |
| I-47 Transport cấu trúc qua cohort | **Parked** | Không có cặp cohort uy tín chia sẻ biến trong phân vùng hiện tại; xem lại khi dataset thay thế được duyệt. |
| I-48 Decision curve, I-49 chi phí, I-51 TabPFN | **Chuyển thành thành phần báo cáo/baseline** (P11) | Không phải câu hỏi nghiên cứu; I-49 đã nằm trong metric 7 của PREREG; I-51 = B3 nếu license/CPU cho phép. |
| I-50 Analog GNN của Thm C | **Giữ như remark** trong CD-6 | Gần chắc folklore; cần tìm literature GNN `[UNVERIFIED]` trước khi viết. |
| Các ý tưởng không đưa vào bank (đã cân nhắc, loại ngay) | — | (a) "Tăng số qubit/độ sâu để cải thiện AUROC" — hypothesis nông (Master Prompt §9); (b) quantum kernel (L-049) trên ILPD — ngoài trục hybrid KAN–PQC, L-074 đã cho kết quả âm có ILPD; (c) chạy trên phần cứng lượng tử — D-011 (chỉ simulator); (d) dùng DS-15 như ca "có tín hiệu tương tác" — dataset đã bị loại (chỉ thị người dùng); (e) data augmentation/generative QML — ngoài phạm vi, không có gap trong registry; (f) mọi biến thể đổi tên của I-15 (twin RFF, twin spline...) — gộp làm arm của I-15/I-20. |
