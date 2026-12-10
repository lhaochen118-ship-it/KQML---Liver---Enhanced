# G2 — Mechanism / Scenario Gate review (2026-12-10)

Tiêu chí: `docs/PREREGISTRATION.md` §6 (khoá, ưu tiên) + `docs/RESEARCH_DECISION_GATES.md` §G2. Người đánh giá: phiên chính (agent), Skeptic pass ở cuối. Quyết định ghi D-034.
Mọi bằng chứng dưới đây là **thăm dò** (synthetic seed 0–9, ILPD drop18) hoặc **development** (DS-08, DS-17, DS-18, DS-19). Vùng confirmatory (DS-04, DS-14, DS-16, synthetic 1000–1019) chưa bị chạm.

## 1. Bằng chứng Stage II

| Thí nghiệm | Câu hỏi | Kết quả | Finding |
|---|---|---|---|
| E040 | PQC topology khớp vs không khớp/none/all2all (oracle) | khớp ≫ không khớp (+0.08…+0.44) **trong họ PQC** | F-011 |
| E041, E043 | Mô hình cổ điển cùng cấu trúc (EBM cùng cặp, Fourier twin cùng (hyper)cạnh, HGB giới hạn) | ≥ PQC khớp ở 13/14 ô, kể cả parity3 bậc 3 | F-011 |
| E042 | Tuning PQC (L × lr) có đóng khoảng cách? | không; PQC tuned ≤ twin, < EBM cùng cặp | F-011 |
| E045 | Topology học từ train (không oracle), n ∈ {100, 400, 1600}, 7 family, 10 seed; quy tắc khai báo trước | **0/21** ô α; PQC < bar cổ điển tốt nhất 21/21 | F-012 |
| E046 | Twin trên reachable support (light cone) của đồ thị học | thu hẹp ngoại lệ parity3 (n=400: 0.629 vs PQC 0.671; n=1600: 0.545 vs 0.547); HGB 0.678/0.901 ≥ PQC | F-012 |
| E047 | "Fourier wall" (bậc k = 2..5) | PQC > twin đầy đủ chỉ ở product_k5 n=800; CP low-rank (cùng cỡ tham số) ≥ PQC ở đúng ô đó; 0 ô PQC > mọi cổ điển | F-013 |
| E044 | RQ\*-1q trên dữ liệu thật: PQC 1 qubit vs FourierLink đầy đủ/parity/MAP vs KAN-only, n-sweep, 5 dataset | PQC ≈ FourierLink (\|Δ\| ≤ 0.052, 0/60 khác biệt); không trigger H-P02; prior phổ không tác dụng; KAN-only tốt nhất 20/20 ô | F-014 |
| Lý thuyết (X-1, X-2) | Reachable-term / light cone | Thm T, Thm C, tính chặt symplectic proved; Thm T\* dưới A1–A6; chiều ngược P2 cần W₀ | D-031, D-033 |

## 2. Đánh giá từng kịch bản

### α — **không đạt**
- (i) synthetic: không family/n nào PQC topology khớp vượt surrogate tốt nhất cùng cấu trúc và bậc với Δ ≥ δ_S và p_Holm < 0.05 — oracle (E043: twin ≥ PQC 13/14), không oracle (E045: 0/21), bậc cao (E047: CP ≥ PQC). Sample-efficiency ≤ 1/1.5: không ô nào (E045, H-P13).
- (ii) không áp dụng vì (i) không đạt (hiệu ứng "khớp ≫ không khớp" có thật nhưng twin cổ điển có y hệt).
- (iii) dữ liệu thật: PQC không có lợi thế ở primary hay metric phụ so với baseline cùng kiến trúc (E044: kém KAN-only 20/20 ô).

### β — **đạt (có điều kiện, ghi rõ bên dưới)**
- "Mọi lợi ích quan sát được của PQC được surrogate tái tạo": mọi lợi ích PQC đã thấy — (1) khớp ≫ không khớp, (2) parity3 PQC > EBM, (3) product_k5 PQC > twin đầy đủ — đều bị một surrogate cổ điển cùng cấu trúc **tái tạo hoặc vượt** (twin cùng (hyper)cạnh; twin trên reachable support; CP low-rank). Trên dữ liệu thật không có lợi ích PQC nào để tái tạo (E044).
- Điều kiện/khác biệt so với chữ của tiêu chí: β viết "TOST equivalence margin δ_S". Ở phần lớn ô surrogate **vượt** PQC (mạnh hơn tương đương); TOST hình thức chưa được kiểm từng ô. Một ô còn lại chưa được twin *cùng cấu trúc* tái tạo đầy đủ: parity3, đồ thị học, n=400 (PQC 0.671 vs twin_cone 0.629, Δ +0.042; contrast khai báo trước PQC − max(twin_learned, EBM) = +0.166, p_Holm 0.40, không ý nghĩa) — HGB không ràng buộc (0.678) ≥ PQC. Trên dữ liệu thật TOST ±0.02 không đạt vì power (F-014).
- "Có insight công bố được": có — (a) chứng nhận twin (CD-1): surrogate cổ điển cùng cấu trúc tái tạo mọi lợi ích của PQC topology khớp, kể cả bậc cao (F-011, F-013); (b) lý thuyết reachable-term chính xác (Thm T/T\*/C, tính chặt symplectic) làm công cụ thiết kế surrogate; (c) audit KQML-Liver: link 1 qubit = họ con parity ~14 chiều của FourierLink (F-009), bỏ được và còn có hại nhẹ trên 5 dataset (F-010, F-014); protocol leakage 18 dòng (F-007).

### γ — **không chọn**
- Tiêu chí γ yêu cầu không variant KAN/hybrid/quantum-inspired nào vượt EBM/GA2M ở primary/secondary. Variant quantum-inspired (Fourier twin trên (hyper)cạnh / reachable support) **vượt EBM** khi tương tác bậc ≥ 3: parity3 oracle n=400 twin 0.929 vs EBM 0.511 (E045); learned n=400 twin_cone 0.629 vs EBM 0.505. Do đó γ không thoả đúng chữ. Trên dữ liệu thật (tín hiệu tương tác yếu, H-S06) chưa có bằng chứng variant nào vượt EBM — đây là rủi ro chính của β (xem §4).

## 3. Quyết định
**Kịch bản β** (D-034). Contribution theo Master Plan §1: lý thuyết/phân tích dequantization của hybrid KAN–PQC + phương pháp quantum-inspired cổ điển. Hệ quả cho P8 (Method Design & Screening):
1. Bỏ M-α1, M-α2 (không còn cơ sở α). Giữ **M-β1** (Fourier/interaction-structured KAN cổ điển — twin trên reachable support, có biến thể CP low-rank cho bậc cao) và **M-β2** (KAN + lớp tương tác ANOVA ràng buộc + chọn tương tác thưa), + M-x nếu có cơ sở.
2. Baseline bắt buộc khi screening: EBM/GA2M, HGB, LR, KAN-only (F-014 cho thấy KAN-only mạnh hơn mọi biến thể có link).
3. Screening (PREREG §6): loại ứng viên thua baseline mạnh nhất > δ_R trên ≥ 2/3 dataset development mà không có lợi thế phụ.
4. Claim lý thuyết chỉ dùng phạm vi đã review (độ đo đều, W₀; D-031).

## 4. Skeptic
- *"β được chọn vì α thất bại, không vì β thành công?"* — Một nửa đúng: tiêu chí β chủ yếu là "PQC không có gì surrogate không làm được", vốn dễ đạt khi PQC yếu. Phần β thực sự cần chứng minh là **giá trị của surrogate/phương pháp quantum-inspired** trên dữ liệu thật — chưa có. Nếu P8 không tìm được ứng viên vượt hoặc ngang EBM/HGB với lợi thế phụ trên development, phải xét lại γ (benchmark + audit + negative result) ở cuối P8.
- *"Ngoại lệ parity3 n=400 bị bỏ qua?"* — Không: ghi rõ ở §2 và F-012; không ý nghĩa, và mô hình cổ điển không ràng buộc ≥ PQC. Nếu cần chứng nhận twin chặt (cho paper), chạy TOST δ_S ở ô này với nhiều seed hơn (seed exploratory 10–19) — đưa vào kế hoạch P9, không ảnh hưởng quyết định G2.
- *"E044 'không kết luận' về hình thức"* — Đúng; RQ\*-1q đóng về thực chất, không về hình thức. Paper phải nói "không phát hiện khác biệt; tương đương ±0.02 chưa chứng minh được với 25 fold".
- *"Tất cả synthetic là family do chính dự án thiết kế"* — Rủi ro đã biết (G1 F4); đối trọng: quy tắc khai báo trước, seed held-out, và kết quả âm cho PQC (không có động cơ chọn family có lợi cho phía cổ điển).
- *"Tuning không cân bằng"* — E042 (tuning PQC rộng hơn) không đổi kết luận; E044 dùng ngân sách bằng nhau giữa link arm; KAN-only có ít cấu hình hơn nhưng vẫn thắng.

## 5. Việc tiếp theo
P8 vòng 1: đặc tả toán M-β1/M-β2 (+ M-x), prototype, screening trên ILPD drop18 + development theo PREREG §6; giữ vùng confirmatory khoá tới G3.
