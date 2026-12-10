# Hypotheses P5 — vòng 1 (P5.4): H-P01..H-P24, đủ 20 trường

| | |
|---|---|
| Ngày | 2026-12-09 |
| Trạng thái | ban đầu: tất cả chưa kiểm chứng; **cập nhật 2026-12-10**: xem dòng "Trạng thái 2026-12-…" dưới từng hypothesis (H-P06, H-P08, H-P17, H-P20, H-P21, H-P22, H-P24 vẫn chưa kiểm). "[Scratch]" = tín hiệu sơ bộ, không phải bằng chứng |
| Quan hệ với registry | ID mới H-P01..; tinh chỉnh H-S01 (→ H-P01..P03), H-S03 (→ H-P24), H-S04 (→ H-P04..P06), H-S05 (→ H-P09..P17), H-S06 (→ H-P19..P21). H-S02/H-S07/H-S08 không tinh chỉnh ở vòng này. Phiên chính quyết định việc nhập vào `hypotheses/HYPOTHESIS_REGISTRY.md`. |
| Khung khoá | `docs/PREREGISTRATION.md` v1.0: primary AUROC; margin **δ_S = 0.01** (synthetic, test 5000), **δ_R = 0.02** (thực), **ΔAP 0.05** (TOST) / **0.10** (SESOI α), sample efficiency **≤ 1/1.5**; Holm theo họ; paired t qua seed (≥ 10) + paired bootstrap CI; Nadeau–Bengio trên dữ liệu thật; ngân sách tuning bằng nhau; B1–B12; reachable-term audit trước train (B7); đối chứng cổ điển **cùng bậc** (§3.3). |
| Dữ liệu (cập nhật 2026-12-09) | Synthetic: exploratory seed **0–9** (E040/E041 đã dùng 0–4 ⇒ đề xuất seed **5–9** làm "tái lập trong vùng exploratory" cho mọi giả thuyết sinh từ E040), confirmatory seed **1000–1019** chỉ sau G3. Thực: DS-01 ILPD drop18 (exploratory); "development datasets" (hiện DS-08 Cleveland + dataset thay thế đang thẩm định); "confirmatory datasets" (chỉ sau G3). **Không** dùng DS-03/05/07/09/11/12/13/15 (đã loại). Sanity (DS-02, DS-10) không dùng cho claim. |
| Chi phí tham chiếu | E040: PQC 8–10 qubit, L = 2, không tune ≈ 20 s/fit (n = 200), ≈ 90 s (n = 1000), ~0.09 s × n; EBM 5–60 s; twin tuyến tính < 5 s; KQML 1 qubit (E011/E012) vài phút/fit. Statevector ≤ 10–12 qubit. Pool: local 4 lõi + Kaggle CPU (16 tài khoản, D-023). |

## 0. Cấp cơ chế và giả thuyết cạnh tranh

| Cấp cơ chế | Giả thuyết | Cạnh tranh trực tiếp |
|---|---|---|
| M1 Lớp hàm / representability (lý thuyết) | H-P04, H-P05, H-P06 | H-P05 vs phản ví dụ (đối xứng frame, L-036); H-P06 vs "optimizer bù" |
| M2 Tham số hoá / regularization ngầm / prior (1 qubit) | H-P01, H-P02, H-P03 | H-P01 (không có lợi ích) vs H-P02 (số bậc tự do) vs H-P03 (hình dạng prior) |
| M3 Tối ưu hoá vs phương sai | H-P07, H-P08 | H-P07 (phương sai) vs H-P08 (tối ưu hoá) |
| M4 Inductive bias cấu trúc vs đặc thù lượng tử | H-P09, H-P10, H-P11 | H-P09/H-P11 (support giải thích hết) vs H-P10 (có phần lượng tử) |
| M5 Học cấu trúc / sample efficiency | H-P12, H-P13, H-P14 | H-P12 (PQC nhạy lỗi đồ thị hơn) vs null; H-P13 (không lợi thế mẫu) vs α sample-efficiency |
| M6 Scaling dung lượng / entanglement-rank (Fourier wall) | H-P15, H-P16, H-P17 | H-P15 (PQC > twin đầy đủ khi k lớn) vs H-P16 (twin low-rank khép khoảng cách) vs H-P17 (entanglement không giải thích ngoài support) |
| M7 Phổ / tần số | H-P24 | ngân sách tần số (biểu diễn) vs spectral bias của PQC |
| M8 Kiến trúc hybrid | H-P18 | lợi ích từ phân rã ANOVA vs từ module lượng tử |
| M9 Cấu trúc dữ liệu lâm sàng (domain) | H-P19, H-P20, H-P21 | "target additive–đơn điệu" vs "tương tác có nhưng không phát hiện được ở n này"; trần do nhãn vs do mô hình |
| M10 Đánh giá / meta-science | H-P22, H-P23 | protocol thông dụng sinh FP cao vs thấp; inflation đặc thù mô hình vs đồng đều |

→ **10 cấp cơ chế**, mỗi cấp có giả thuyết cạnh tranh (yêu cầu ≥ 6).

Trường: (1) ID · (2) RQ · (3) Phát biểu · (4) Cơ sở lý thuyết · (5) Cơ chế dự kiến · (6) Giả định · (7) Alternative hypotheses · (8) Null · (9) Experimental prediction · (10) Setup · (11) Baselines & controls · (12) Dataset · (13) Metrics · (14) Tiêu chí xác nhận · (15) Tiêu chí bác bỏ · (16) Confounders · (17) Tài nguyên · (18) Implication nếu đúng · (19) Implication nếu sai · (20) Hypothesis tiếp theo.

---

## M2 — Tham số hoá / prior của link 1 qubit (RQ\*-1q; tinh chỉnh H-S01)

### H-P01 — Link 1 qubit không mang lợi ích ở bất kỳ n nào
- **Trạng thái 2026-12-10 (E044, F-014): không kết luận** — không bác bỏ (0/60 \|Δ\| > δ_R có ý nghĩa), không xác nhận (TOST ±0.02 không đạt: nửa độ rộng CI 90% NB ≥ 0.023).
1. **ID**: H-P01 (tinh chỉnh H-S01; idea I-11, I-01).
2. **RQ**: RQ-01, RQ\*-1q.
3. **Phát biểu**: Với cùng KAN, ở mọi n ∈ {50, 100, 200, full} (subsample trong outer-train), AUROC của PQC 1 qubit, FourierLink ràng buộc parity (cos φ·E + sin φ·O) và FourierLink đầy đủ bậc 14 (tune L2) tương đương nhau trong ±δ_R.
4. **Cơ sở lý thuyết**: Prop-1 (L-004, L-053), F-009 (PQC ⊂ FourierLink, ~14 bậc tự do).
5. **Cơ chế**: cả ba là link 1 biến trên latent z; khác biệt lớp hàm bị KAN hấp thụ; ở n nhỏ, phương sai bị KAN (hàng trăm tham số) chi phối, không phải link (≤ 29 tham số).
6. **Giả định**: tuning L2 của FourierLink trong inner CV; ngân sách tuning bằng nhau; KAN giống nhau.
7. **Alternatives**: H-P02 (số bậc tự do nhỏ của PQC ổn định hơn ở n nhỏ); H-P03 (prior phổ của PQC có ích); PQC kém hơn do tối ưu hoá (C00 `last` < C02, F-010).
8. **Null** (cho phép thử tương đương): |ΔAUROC| ≥ δ_R ở ít nhất một n.
9. **Prediction**: 90% CI của ΔAUROC (PQC − FourierLink, mỗi biến thể) nằm trong (−0.02, +0.02) ở n ≥ 200; ở n ≤ 100 CI có thể rộng hơn margin (không kết luận được — phải báo cáo).
10. **Setup**: outer 5×5 (PREREG §3.1), subsample phân tầng 3 seed/fold cho n ∈ {50, 100, 200}; early stopping theo inner val; ngưỡng không liên quan (AUROC).
11. **Baselines & controls**: B1 (FourierLink đầy đủ + parity), B2 (KAN + linear head; head-swap I-14), B3 (LR, EBM, SVM-RBF), control dof H-P02 arm.
12. **Dataset**: DS-01 ILPD drop18 (exploratory) + development datasets.
13. **Metrics**: AUROC (chính); Brier; số epoch tới val tốt nhất.
14. **Xác nhận**: TOST ±δ_R đạt (90% CI trong ±0.02) cho PQC vs mỗi FourierLink ở mọi n mà CI đủ hẹp, trên ILPD **và** ≥ 1 development dataset; báo cáo các n có CI quá rộng là "không kết luận".
15. **Bác bỏ**: ở bất kỳ n nào, |Δ| > δ_R với p_Holm < 0.05 (họ: 3 contrast × 4 n × dataset).
16. **Confounders**: ngân sách tuning khác nhau; FourierLink chưa có bound đầu ra (PQC ∈ [−1, 1]); số epoch; KAN init khác giữa arm (dùng cùng seed).
17. **Tài nguyên**: ~3 arm × 25 fold × 4 n × ~3 subsample × 2 dataset ≈ 1 800 fit × ~1 phút ≈ **30 CPU-h** (Kaggle pool).
18. **Nếu đúng**: RQ\*-1q đóng có kiểm soát; mục audit trong paper: "link 1 qubit = trig-poly parity-constrained, không có lợi ích thống kê" (γ).
19. **Nếu sai**: có lợi ích (hoặc bất lợi) ở n nhỏ ⇒ chuyển sang phân biệt H-P02/H-P03.
20. **Tiếp theo**: H-P02, H-P03 (chỉ khi H-P01 bị bác bỏ ở n nhỏ); nếu đúng → không đầu tư thêm vào RQ\*-1q.

### H-P02 — Nếu PQC 1 qubit có lợi ở n nhỏ, đó là do số bậc tự do (~14), không do hình dạng đa tạp
- **Trạng thái 2026-12-10: không kích hoạt** (E044: không có PQC − Full > δ_R ở n ≤ 100) ⇒ không chạy arm Random14/Deg7.
1. **ID**: H-P02 (cạnh tranh H-P03; idea I-11).
2. **RQ**: RQ-16, RQ-01.
3. **Phát biểu**: Ở n ≤ 100, khoảng cách (PQC − FourierLink đầy đủ) được tái tạo (TOST ±δ_R) bởi FourierLink giới hạn trên không gian con ngẫu nhiên 14 chiều (hoặc bậc ≤ 7), nhưng không bởi FourierLink parity tự do (29–30 hệ số).
4. **Cơ sở**: F-009 (≤ 14 tham số; đa tạp độ đo 0); lý thuyết dung lượng: phương sai ∝ số bậc tự do / n.
5. **Cơ chế**: giảm phương sai thuần tuý theo số chiều.
6. **Giả định**: H-P01 bị bác bỏ ở n nhỏ (nếu không, H-P02 vô đối tượng); không gian con ngẫu nhiên không loại bỏ tần số thiết yếu.
7. **Alternatives**: H-P03 (hình dạng prior); lợi ích do bound [−1, 1] của output PQC.
8. **Null**: random-14 không khác FourierLink đầy đủ.
9. **Prediction**: Δ(PQC − Full) ≈ Δ(Random14 − Full) ≈ Δ(Deg7 − Full) > 0 ở n = 50–100; Δ(Parity − Full) ≈ 0.
10. **Setup**: như H-P01, thêm 2 arm (Random14 — 5 subspace seed; Deg7).
11. **Baselines/controls**: FourierLink full (tham chiếu); arm bound output (tanh(FourierLink)) để tách hiệu ứng bound.
12. **Dataset**: như H-P01.
13. **Metrics**: AUROC; log-loss.
14. **Xác nhận**: TOST ±δ_R giữa PQC và Random14/Deg7 đạt ở n ≤ 100 **và** PQC − Full > 0 với p_Holm < 0.05.
15. **Bác bỏ**: PQC − Random14 > δ_R (p_Holm < 0.05) ⇒ số chiều không đủ giải thích.
16. **Confounders**: chọn subspace may rủi; bound đầu ra; tuning L2 không đủ mịn.
17. **Tài nguyên**: +~20 CPU-h (chỉ chạy nếu H-P01 bị bác bỏ).
18. **Nếu đúng**: "regularization ngầm" của PQC = giảm số chiều, tái tạo trivially (β, đóng RQ-16).
19. **Nếu sai**: cần H-P03.
20. **Tiếp theo**: H-P03; nếu cả hai sai → nghiên cứu động lực tối ưu (I-13).

### H-P03 — Prior phổ của PQC (phương sai hệ số giảm theo tần số) được tái tạo bởi FourierLink MAP với prior khớp phổ
- **Trạng thái 2026-12-10 (E044): chưa xác nhận** — PQC − MAP không ý nghĩa nhưng TOST không đạt; MAP ≈ MAP-Σ xáo trộn ⇒ prior phổ không có tác dụng đo được (phần 'MAP − shuffled > 0' không được hỗ trợ).
1. **ID**: H-P03 (cạnh tranh H-P02; idea I-12, I-08; liên quan H-S03).
2. **RQ**: RQ-16.
3. **Phát biểu**: FourierLink với penalty Σ_k c_k²/Σ_k, Σ_k = Var_θ[c_k(θ)] ước lượng Monte-Carlo từ PQC ngẫu nhiên, đạt AUROC tương đương PQC (±δ_R) ở mọi n và tốt hơn FourierLink L2 đồng nhất ở n nhỏ nếu PQC tốt hơn.
4. **Cơ sở**: O-001 (biên độ giảm theo k ở init); L-033 (redundancy tần số); L-095, L-032 (spectral bias QNN).
5. **Cơ chế**: prior Gaussian khớp moment bậc hai của prior PQC đủ để tái tạo inductive bias.
6. **Giả định**: Σ_k ổn định theo phân phối init; phần phi-Gaussian của prior (đa tạp F-009) không quan trọng.
7. **Alternatives**: H-P02; lợi ích từ cấu trúc đa tạp phi-Gaussian (khi đó cần mô hình cổ điển = chính PQC 1 qubit mô phỏng, vốn cũng cổ điển).
8. **Null**: MAP khớp phổ khác PQC > δ_R.
9. **Prediction**: Σ_k giảm nhanh theo k (O-001); MAP khớp phổ ≈ PQC ở mọi n.
10. **Setup**: (i) Monte-Carlo 10⁴ θ ~ init của KQML → Σ_k; (ii) như H-P01 + arm MAP.
11. **Baselines/controls**: FourierLink L2 đồng nhất; MAP với Σ_k xáo trộn (control: đúng hình phổ hay chỉ độ lớn tổng).
12. **Dataset**: như H-P01; + target 1-D có phổ kiểm soát (không dữ liệu thật) cho phần cơ chế.
13. **Metrics**: AUROC; khoảng cách L2 giữa link học được; tốc độ học theo tần số (H-S03).
14. **Xác nhận**: TOST ±δ_R (MAP vs PQC) ở mọi n; và MAP − Shuffled-Σ > 0 khi PQC − L2 > 0.
15. **Bác bỏ**: PQC − MAP > δ_R với p_Holm < 0.05 ở ≥ 1 n.
16. **Confounders**: init KQML là cụ thể (không ngẫu nhiên đều); Σ_k sau train khác ở init.
17. **Tài nguyên**: Monte-Carlo < 0.5 CPU-h; arm thêm ~10 CPU-h.
18. **Nếu đúng**: dequantization ở mức prior (β), tổng quát hơn "cùng lớp hàm".
19. **Nếu sai**: prior PQC có cấu trúc bậc cao hơn đáng mô tả (nhưng vẫn mô phỏng cổ điển được — 1 qubit).
20. **Tiếp theo**: mở rộng sang m qubit: prior của tensor hệ số (liên hệ H-P16).

---

## M1 — Lớp hàm / representability (lý thuyết; tinh chỉnh H-S04)

### H-P04 — Support mức feature của re-uploading nhiều lớp với CZ = graph ball (Thm C) đúng ngoài lưới E030
- **Trạng thái 2026-12-10 (tổng hợp chuyển giao):** **xác nhận** (600/600 cấu hình mới, m ≤ 10, L ≤ 4) — bằng chứng: X-2, theory/.
1. **ID**: H-P04 (I-05, I-33).
2. **RQ**: RQ-02.
3. **Phát biểu**: Với θ ngẫu nhiên (generic), ⟨Z_j⟩ của mạch feature-separable, L ∈ {1..4} lớp, CZ trên đồ thị G bất kỳ (m ≤ 10), phụ thuộc **đúng** các feature trong B_G(j, r) (r = L có readout Rot, L − 1 nếu không).
4. **Cơ sở**: Thm N, Cor N1, Thm C (`theory/CONJ2_MULTILAYER.md`, proved\*, chưa review — D-022); L-037 Cor.1 (1 vòng).
5. **Cơ chế**: lan truyền support Heisenberg + witness Clifford + analyticity.
6. **Giả định**: chứng minh đúng; Rot tổng quát (không phải cổng giao hoán đặc biệt).
7. **Alternatives**: tồn tại đồ thị/độ sâu mà một feature trong ball **không** xuất hiện (generic) — phản ví dụ cho Thm C.
8. **Null**: không áp dụng (giả thuyết toán, kiểm bằng phản ví dụ).
9. **Prediction**: 0 vi phạm cả hai chiều trên ≥ 500 cấu hình mới (đồ thị ngẫu nhiên Erdős–Rényi, cây, lưới, L ≤ 4, m ≤ 10).
10. **Setup**: DFT/variance-based Sobol trên lưới hoặc Monte-Carlo cho từng feature; 3 θ/cấu hình; ngưỡng 1e−12.
11. **Baselines/controls**: cấu hình đã biết (E030); cổng CNOT (Prop S: cone tuần tự không chặt) như control khác cổng.
12. **Dataset**: không dữ liệu.
13. **Metrics**: số vi phạm (cần, đủ); độ lớn nhỏ nhất của Sobol index trong ball.
14. **Xác nhận**: 0 vi phạm; Sobol min trong ball > 1e−8 ở mọi cấu hình.
15. **Bác bỏ**: ≥ 1 cấu hình có feature trong ball với chỉ số Sobol ≡ 0 (ổn định qua 3 θ) ⇒ Thm C sai như phát biểu → ghi refuted, không vá (Decision Gates).
16. **Confounders**: sai số số học gần 0; lưới DFT không đủ (tần số ≤ L mỗi feature ⇒ lưới 2L+1 là chính xác).
17. **Tài nguyên**: < **3 CPU-h**.
18. **Nếu đúng**: lemma có bằng chứng số mạnh, dùng cho audit B7 và twin I-15.
19. **Nếu sai**: sửa phạm vi claim lý thuyết; audit chỉ dùng chiều cần.
20. **Tiếp theo**: H-P05 (mức term).

### H-P05 — Conj T\*: mọi term mức ANOVA S ≠ ∅ khả đạt theo parity là ≠ 0 generic, trừ khi có đối xứng frame (L-036) hoặc vật cản GF(2) (Prop P2)
- **Trạng thái 2026-12-10 (tổng hợp chuyển giao):** **proved dưới A1–A6** (1073/1073 kiểm số) — bằng chứng: X-2.
1. **ID**: H-P05 (I-35).
2. **RQ**: RQ-02, RQ-19.
3. **Phát biểu**: Tìm kiếm đối kháng có hướng trên (G, L, cổng, readout) không tìm được term S ≠ ∅ bị triệt tiêu generic mà không giải thích được bằng (a) đối xứng frame time-reversal/reflection (L-036) hoặc (b) tiêu chuẩn GF(2) của Prop P2.
4. **Cơ sở**: Lem P (known, L-035/L-036), Thm T, Conj T\* (2280/2280 + 150/150), L-036 (path bound exact 203/204; ngoại lệ reflection).
5. **Cơ chế**: mọi zero "ẩn" là đối xứng hoặc parity.
6. **Giả định**: đặc trưng được đối xứng frame bằng checker GF(2) kiểu L-036 (cài lại theo mô tả).
7. **Alternatives**: tồn tại họ zero thứ ba (giao thoa đại số không đối xứng).
8. **Null**: —(giả thuyết toán).
9. **Prediction**: mọi zero tìm thấy rơi vào (a) hoặc (b).
10. **Setup**: tìm kiếm có trọng số: đồ thị có N(0) độc lập/chẵn, cấu hình CZ/H (họ ngoại lệ của L-036), CNOT; m ≤ 8, L ≤ 3; mỗi cấu hình 3 θ.
11. **Baselines/controls**: lấy mẫu ngẫu nhiên đều (để so tỉ lệ zero với tìm kiếm có hướng).
12. **Dataset**: không.
13. **Metrics**: số zero; phân loại (a)/(b)/không giải thích.
14. **Xác nhận**: 0 zero không giải thích trên ≥ 1 000 cấu hình có hướng.
15. **Bác bỏ**: ≥ 1 zero ổn định không giải thích ⇒ Conj T\* refuted như phát biểu (negative result).
16. **Confounders**: checker frame cài sai; ngưỡng số.
17. **Tài nguyên**: < **5 CPU-h**.
18. **Nếu đúng**: phát biểu Conj T\* hiệu chỉnh (loại trừ đối xứng) có bằng chứng mạnh; audit chặt.
19. **Nếu sai**: một cơ chế triệt tiêu mới — có thể là phát hiện lý thuyết riêng.
20. **Tiếp theo**: H-P06 (zero có quan trọng khi học?).

### H-P06 — Zero cấu trúc dự đoán được trần học: topology bị cản trở mất đúng phần phương sai của term bị triệt tiêu
1. **ID**: H-P06 (I-18; cạnh tranh: "optimizer bù").
2. **RQ**: RQ-19.
3. **Phát biểu**: Với target có tỉ phần phương sai logit v trên một term mà Prop P2 dự đoán ≡ 0 cho topology G_bad (vd. main effect của qubit đối diện trên ring-4, CZ, L = 2), PQC(G_bad) đạt AUROC thấp hơn PQC(G_fix) (cùng ball, audit sạch) ≥ δ_S, và khoảng cách tăng đơn điệu theo v.
4. **Cơ sở**: Prop P2/Cor P2′ (novel-as-far-as-searched, D-025); E030 ngoại lệ ring-4.
5. **Cơ chế**: không gian giả thuyết thiếu đúng term đó; các term khác không tương quan (ANOVA trực giao dưới phân phối tích).
6. **Giả định**: feature độc lập (ANOVA trực giao); readout Σ_j w_j⟨Z_j⟩ (term có thể khả đạt qua qubit khác!).
7. **Alternatives**: readout nhiều qubit cho phép term bị cản ở ⟨Z_0⟩ xuất hiện qua ⟨Z_k⟩ khác ⇒ không có hiệu ứng (đây là confound lớn nhất); optimizer bù qua term tương quan khi feature tương quan.
8. **Null**: AUROC(G_bad) = AUROC(G_fix).
9. **Prediction**: với readout chỉ ⟨Z_0⟩: Δ ≈ trần lý thuyết tính từ v; với readout Σ_j: Δ ≈ 0 trừ khi term bị cản ở mọi qubit.
10. **Setup**: synthetic tự dựng (generator `benchmarks/synthetic` explicit terms), m = 4–6, v ∈ {0, 0.1, 0.3, 0.5}, n ∈ {200, 1000}, seed 0–9.
11. **Baselines/controls**: twin trên reachable set của G_bad (phải mất cùng phần) và G_fix; oracle Bayes AUROC.
12. **Dataset**: synthetic exploratory (seed 0–9).
13. **Metrics**: AUROC; phần phương sai term phục hồi (fANOVA của mô hình).
14. **Xác nhận**: Δ(G_fix − G_bad) ≥ δ_S, p_Holm < 0.05 qua 10 seed ở v ≥ 0.3 với readout ⟨Z_0⟩, và tương quan dương Δ–v.
15. **Bác bỏ**: TOST ±δ_S đạt ở v = 0.5 với readout ⟨Z_0⟩ ⇒ zero không quan trọng (optimizer/term khác bù).
16. **Confounders**: G_fix khác G_bad về số cạnh/support thừa; tối ưu hoá khó hơn ở một trong hai.
17. **Tài nguyên**: m ≤ 6 rẻ: ~4 v × 2 n × 10 seed × 4 arm × ~10 s ≈ **1–2 CPU-h**.
18. **Nếu đúng**: Prop P2 có hệ quả thực nghiệm → design rule B7 có giá trị (β, đóng góp phụ khép kín).
19. **Nếu sai**: lý thuyết chỉ mô tả; audit B7 chỉ cần mức feature (H-P04).
20. **Tiếp theo**: kiểm Prop P2 với readout Σ_j (đặc trưng "term bị cản ở mọi qubit").

---

## M3 — Tối ưu hoá vs phương sai (RQ-18)

### H-P07 — Thâm hụt của PQC all-to-all so với PQC khớp là do phương sai (không gian giả thuyết lớn), không do tối ưu hoá
- **Trạng thái 2026-12-10 (tổng hợp chuyển giao):** **chưa kiểm trực tiếp** (E040: all2all −0.08…−0.25 so với khớp) — bằng chứng: E040.
1. **ID**: H-P07 (cạnh tranh H-P08; I-19).
2. **RQ**: RQ-18.
3. **Phát biểu**: Twin cổ điển trên reachable set của all2all chịu thâm hụt so với twin khớp ≥ 70% thâm hụt tương ứng của PQC (cùng family, n, seed).
4. **Cơ sở**: E040 (pqc_all2all − pqc_matched −0.08…−0.25; ebm_matched − ebm_mismatched +0.12…+0.36); lý thuyết học thống kê (số đặc trưng ↑ ⇒ phương sai ↑).
5. **Cơ chế**: support thừa ⇒ ước lượng nhiễu các term không có thật.
6. **Giả định**: twin với ridge tune trên inner val là "mô hình phương sai-tối ưu" của support đó.
7. **Alternatives**: H-P08 (tối ưu hoá); vật cản cấu trúc (audit all2all có triệt tiêu term mục tiêu ở L = 2?) — kiểm bằng B7 trước.
8. **Null**: tỉ lệ thâm hụt twin/PQC < 0.3 (thâm hụt chủ yếu đặc thù PQC).
9. **Prediction**: tỉ lệ ∈ [0.7, 1.3] ở n = 200; giảm khi n tăng (phương sai giảm).
10. **Setup**: lại các family E040 có tương tác (chain, star, pairwise_sparse_low, xor_pairwise, parity3) × n ∈ {200, 1000} × seed 0–9; twin oracle-matched và twin all2all (có thể cần group-lasso vì số đặc trưng lớn ở d = 10, L = 2: ball = mọi feature ⇒ (2·2+1)^10 — **không khả thi đầy đủ** ⇒ dùng twin bậc ≤ 3 trên all2all làm xấp xỉ, ghi rõ).
11. **Baselines/controls**: EBM auto (bậc 2, chọn cặp); HGB.
12. **Dataset**: synthetic exploratory seed 0–9 (5–9 = tái lập E040).
13. **Metrics**: AUROC; tỉ lệ thâm hụt.
14. **Xác nhận**: trung vị tỉ lệ (qua family × n) ≥ 0.7 với bootstrap CI dưới > 0.5.
15. **Bác bỏ**: CI trên của tỉ lệ < 0.3.
16. **Confounders**: twin all2all bị cắt bậc (không cùng support đầy đủ) — báo cáo như giới hạn; tuning PQC (E040 không tune).
17. **Tài nguyên**: twin < 3 CPU-h; PQC seed 5–9 ≈ 4 CPU-h (dùng chung với H-P09).
18. **Nếu đúng**: "topology matters" = chọn không gian giả thuyết (inductive bias), giống mọi mô hình cổ điển (củng cố F-011).
19. **Nếu sai**: có thành phần tối ưu hoá đặc thù PQC ⇒ H-P08.
20. **Tiếp theo**: H-P08; nếu phương sai: không đầu tư "topology học được" như thủ thuật tối ưu.

### H-P08 — Thâm hụt của all2all chủ yếu do tối ưu hoá (landscape), có thể khắc phục bằng khởi tạo/huấn luyện
1. **ID**: H-P08 (cạnh tranh H-P07; I-19, I-32).
2. **RQ**: RQ-18.
3. **Phát biểu**: PQC với CPhase(γ) trên mọi cạnh, khởi tạo γ = π trên cạnh thật và γ = 0 trên cạnh thừa (bắt đầu tại lớp khớp), sau huấn luyện giữ AUROC trong δ_S của pqc_matched; trong khi khởi tạo ngẫu nhiên γ cho thâm hụt như E040; và chuẩn gradient ở init của all2all nhỏ hơn matched ≥ 2 lần.
4. **Cơ sở**: L-009, L-045 (landscape); E040 (all2all ngang matched ở parity3 n = 1000).
5. **Cơ chế**: điểm xuất phát/landscape, không phải lớp hàm.
6. **Giả định**: CPhase(γ) nội suy liên tục giữa topology; 10 qubit đủ thấy hiệu ứng gradient.
7. **Alternatives**: H-P07; cả hai cùng góp phần.
8. **Null**: khởi tạo khớp vẫn trôi về thâm hụt như ngẫu nhiên (⇒ không phải tối ưu hoá).
9. **Prediction**: nếu H-P07 đúng, init khớp cũng **suy giảm** (do overfit cạnh thừa) ⇒ hai giả thuyết cho dự đoán ngược nhau ở arm này — thí nghiệm phân biệt.
10. **Setup**: như H-P07; arm: all2all-random, all2all-init-matched, matched, +L1 trên γ (pruning).
11. **Baselines/controls**: twin (H-P07); pqc_none.
12. **Dataset**: synthetic exploratory seed 0–9.
13. **Metrics**: AUROC; ‖∇‖ ở init; γ cuối trên cạnh thừa.
14. **Xác nhận**: (all2all-init-matched − matched) trong ±δ_S (TOST) **và** (all2all-init-matched − all2all-random) ≥ δ_S, p_Holm < 0.05.
15. **Bác bỏ**: all2all-init-matched − matched < −δ_S (p_Holm < 0.05) ⇒ thâm hụt không phải do điểm xuất phát.
16. **Confounders**: early stopping trên val nhỏ; CPhase có thêm tham số (so với CZ).
17. **Tài nguyên**: 4 arm × 5 family × 2 n × 10 seed × ~55 s ≈ **6 CPU-h**.
18. **Nếu đúng**: "structure-first" (I-32) là thủ thuật huấn luyện hữu ích cho QML (engineering, không phải lợi thế).
19. **Nếu sai**: củng cố H-P07 ⇒ topology = inductive bias thuần.
20. **Tiếp theo**: nếu đúng, H về chi phí mạch (số CZ, số đánh giá) của pipeline structure-first; nếu sai, bỏ I-32.

---

## M4 — Inductive bias cấu trúc vs đặc thù lượng tử (RQ-13; tinh chỉnh H-S05)

### H-P09 — Twin cổ điển cùng support (oracle và học) non-inferior với PQC khớp trên mọi family bậc 2
- **Trạng thái 2026-12-10 (tổng hợp chuyển giao):** **hỗ trợ** (twin ≥ PQC; EBM cùng cặp ≥ PQC) — bằng chứng: E040, E043, E045.
1. **ID**: H-P09 (I-15; tổng quát F-011 từ EBM sang Fourier twin).
2. **RQ**: RQ-13, RQ-03.
3. **Phát biểu**: Trên chain, star, pairwise_sparse_low/high, xor_pairwise, dense_weak, correlated_pairwise (n ∈ {200, 1000}), twin Fourier trên reachable set của G (oracle G và G học trong inner CV) đạt AUROC ≥ PQC cùng G − δ_S (non-inferiority), và recovery AP ≥ PQC − 0.05.
4. **Cơ sở**: Thm N/C (lớp hàm PQC ⊂ span đặc trưng twin); F-011.
5. **Cơ chế**: twin = bao tuyến tính của lớp hàm PQC + ridge; với bậc 2 số đặc trưng nhỏ (≤ C(d,2)·25).
6. **Giả định**: tần số twin = tập tần số khả đạt (|ω_q| ≤ L, scaling a cố định hoặc tune trong lưới).
7. **Alternatives**: H-P10 (PQC có prior/cấu trúc mà twin tuyến tính không có).
8. **Null** (non-inferiority): PQC − twin > δ_S.
9. **Prediction**: twin ≥ PQC ở mọi ô (như EBM ở E040); bằng hoặc tốt hơn EBM matched ở family tần số cao.
10. **Setup**: E040 setup (split, test 5000, `data_seed = 100000 + seed`), seed 0–9; PQC: E040 cho seed 0–4 + chạy mới 5–9; twin: ridge-logistic, C chọn trên val. (Phiên chính đã đăng ký và đang chạy E043 `fourier_twin` seed 0–9 và E042 `pqc_tuning_gap` seed 5–9 — phủ phần oracle; phần còn thiếu: twin trên G học trong inner CV.)
11. **Baselines/controls**: EBM matched, EBM auto, HGB, HGB matched (E041), LR; reachable-term audit trước train (B7).
12. **Dataset**: synthetic exploratory seed 0–9 (claim G2); confirmatory 1000–1019 chỉ sau G3.
13. **Metrics**: AUROC; AP/recall@|E| (fanova_mc, thang logit); số tham số.
14. **Xác nhận**: one-sided 95% CI dưới của (twin − PQC) > −δ_S trên mọi family × n (Holm trong họ), cho cả twin oracle và twin học.
15. **Bác bỏ**: ≥ 1 ô với PQC − twin > δ_S, p_Holm < 0.05 ⇒ chuyển sang H-P10.
16. **Confounders**: PQC không tune (E040) — bất lợi cho PQC ⇒ thêm tuning nhỏ (lr ∈ {0.02, 0.05, 0.1}) bằng ngân sách với twin (C-grid 8 giá trị); twin dùng scaling tần số cố định π/2.
17. **Tài nguyên**: twin ≈ **2 CPU-h**; PQC seed 5–9 (4 arm × 7 family × 2 n × 5 seed) ≈ **5 CPU-h**; tuning ×3 ⇒ ~15 CPU-h.
18. **Nếu đúng**: kết quả trung tâm β/γ: lợi ích topology là lợi ích support, tái tạo cổ điển hoàn toàn ở bậc 2.
19. **Nếu sai**: ô PQC > twin là đối tượng α (cần H-P10 + n-sweep).
20. **Tiếp theo**: H-P11 (bậc 3), H-P15/16 (support lớn).

### H-P10 — (cạnh tranh, α) Tồn tại family synthetic mà PQC khớp vượt twin tốt nhất cùng support và cùng bậc
- **Trạng thái 2026-12-10 (tổng hợp chuyển giao):** **không hỗ trợ** (0 ô sau Holm, kể cả Fourier wall khi có CP) — bằng chứng: E043, E045–E047.
1. **ID**: H-P10 (cạnh tranh H-P09/H-P11; đại diện cho α(i) trong G2).
2. **RQ**: RQ-13, RQ\*-mq.
3. **Phát biểu**: Trên ≥ 1 family trong bộ 13 family + family Fourier-wall (H-P15), PQC topology khớp vượt **max**(twin Fourier, twin low-rank, EBM/GA2M matched, HGB matched, LCAM) với ΔAUROC ≥ δ_S **hoặc** ΔAP ≥ 0.10, p_Holm < 0.05 qua ≥ 10 seed.
4. **Cơ sở**: L-038 (lợi thế khả dĩ chỉ ở order ≥ 3, phổ joint dày); L-031 (bậc tự do đa biến).
5. **Cơ chế**: tham số hoá PQC nén tensor hệ số theo cách twin tuyến tính không làm được ở n nhỏ.
6. **Giả định**: bộ control đủ mạnh; ngân sách bằng nhau.
7. **Alternatives**: H-P09/H-P11/H-P16 (mọi lợi ích bị twin/low-rank hấp thụ).
8. **Null**: không family nào thoả.
9. **Prediction (prior)**: **âm** — F-011, scratch parity3, L-058/L-059. Ghi trước để không bị diễn giải lại.
10. **Setup**: hợp nhất kết quả H-P09, H-P11, H-P13, H-P15–H-P17 (không thí nghiệm riêng).
11. **Baselines/controls**: toàn bộ B4/B5/B6 + I-31.
12. **Dataset**: synthetic exploratory seed 0–9 (G2); xác nhận confirmatory seed 1000–1019 sau G3.
13. **Metrics**: AUROC, AP, sample-efficiency ratio.
14. **Xác nhận**: tiêu chí α(i) PREREG §6 + (ii) lợi thế mất khi topology không khớp.
15. **Bác bỏ**: mọi family: twin/control tốt nhất ≥ PQC − δ_S (TOST hoặc non-inferiority).
16. **Confounders**: chọn family sau khi thấy kết quả (garden of forking paths) — danh sách family và control khoá **trước** khi chạy (addendum hoặc decision log).
17. **Tài nguyên**: không thêm (hợp nhất).
18. **Nếu đúng**: kịch bản α (hẹp, synthetic) → P8 với M-α1 trên family đó + kiểm development.
19. **Nếu sai**: β (nếu insight lý thuyết đủ) hoặc γ.
20. **Tiếp theo**: nếu đúng: điều kiện dữ liệu cho ô thắng; kiểm hồ sơ cấu trúc dataset thật có nằm trong ô đó không (H-P21).

### H-P11 — Ngoại lệ parity3 của E040 là confound bậc: twin cùng hyperedge ≈ PQC khớp
- **Trạng thái 2026-12-10 (tổng hợp chuyển giao):** **hỗ trợ** (twin cùng hyperedge 0.914 vs PQC 0.887, n=200) — bằng chứng: E041, E043.
1. **ID**: H-P11 (I-15, I-31; phụ thuộc E041).
2. **RQ**: RQ-13.
3. **Phát biểu**: Trên parity3 (và mixed_messy với 1 hyperedge), twin Fourier "main effects mọi feature + tensor trên hyperedge" và HGB giới hạn feature hyperedge (E041) tương đương PQC khớp (tam giác) trong ±δ_S.
4. **Cơ sở**: Thm C (ball của tam giác chứa 3 feature); PREREG §3.3 (đối chứng cùng bậc).
5. **Cơ chế**: lợi thế +0.38/+0.44 của PQC so với EBM ở E040 là do EBM không có term bậc 3.
6. **Giả định**: oracle hyperedge (như pqc_matched); bản học hyperedge xét ở H-P14.
7. **Alternatives**: PQC có lợi thế ở bậc 3 (một phần của H-P10).
8. **Null** (TOST): |PQC − twin| ≥ δ_S.
9. **Prediction**: TOST đạt ở n = 1000; ở n = 200 CI có thể rộng hơn δ_S. **[Scratch, 5 seed 0–4, không đăng ký]**: twin − pqc_matched = +0.004 (n = 200; theo seed +0.004, +0.025, +0.025, +0.016, −0.051) và −0.002 (n = 1000; −0.005…+0.004).
10. **Setup**: E040 parity3 + mixed_messy, n ∈ {200, 1000}, seed 0–9; scratch đã cho seed 0–4.
11. **Baselines/controls**: E041 hgb_matched, hgb, mlp; twin chỉ trên hyperedge (bỏ mains); EBM (bậc 2, control âm).
12. **Dataset**: synthetic exploratory seed 0–9.
13. **Metrics**: AUROC; triple recovery (`triple_recovery`).
14. **Xác nhận**: 90% CI của (PQC − twin) trong (−0.01, +0.01) ở n = 1000 (10 seed), và không có hướng PQC > twin có ý nghĩa ở n = 200.
15. **Bác bỏ**: PQC − twin ≥ δ_S, p_Holm < 0.05 ở ≥ 1 n.
16. **Confounders**: twin dùng K = 1 (đủ cho tích sign mượt?), scaling π/2; PQC không tune.
17. **Tài nguyên**: twin < 0.5 CPU-h; PQC seed 5–9 trong ngân sách H-P09.
18. **Nếu đúng**: ngoại lệ duy nhất của F-011 bị loại ⇒ F-011 tổng quát cho bậc ≤ 3 (D-027 điều kiện xem lại **không** kích hoạt).
19. **Nếu sai**: mở nhánh α cho hyperedge (D-027 điều kiện xem lại).
20. **Tiếp theo**: H-P14 (học hyperedge không oracle), H-P15 (k > 3).

---

## M5 — Học cấu trúc không oracle / sample efficiency (RQ-14, RQ-03; tinh chỉnh H-S05)

### H-P12 — PQC nhạy với lỗi ước lượng đồ thị hơn twin/EBM ("giá của oracle" lớn hơn)
- **Trạng thái 2026-12-10 (tổng hợp chuyển giao):** **không hỗ trợ**: "giá oracle" (oracle − learned) của twin ≥ của PQC ở phần lớn ô (vd. chain n=400: twin 0.073 vs PQC 0.021; parity3 n=400: 0.427 vs 0.255); ngược lại ở pairwise_sparse_low, star n=400 — bằng chứng: E045.
1. **ID**: H-P12 (I-16).
2. **RQ**: RQ-14.
3. **Phát biểu**: Ở n ≤ 200, Δ_oracle = AUROC(oracle G) − AUROC(G học trong inner CV) của PQC lớn hơn của twin/EBM ít nhất δ_S.
4. **Cơ sở**: E040: all2all (cạnh thừa) hại PQC nhiều; mismatched gần pqc_none; EBM chỉ thêm term cộng (cạnh thừa = term nhỏ bị shrink).
5. **Cơ chế**: cạnh sai trong PQC thay đổi toàn bộ hàm của ball (không cộng tính), trong khi trong GA2M/twin cạnh sai chỉ thêm term bị regularize.
6. **Giả định**: cùng G học cho mọi mô hình; estimator đồ thị như I-16.
7. **Alternatives**: hai lớp nhạy như nhau (lỗi đồ thị tác động đều).
8. **Null**: Δ_oracle(PQC) − Δ_oracle(twin) ≤ 0.
9. **Prediction**: chênh lệch ≥ δ_S ở n ≤ 200, biến mất ở n ≥ 800 (đồ thị học tốt, E040: ebm_auto AP 1.0 ở n = 1000).
10. **Setup**: lồng trong n-sweep H-P13 (cùng chạy).
11. **Baselines/controls**: G ngẫu nhiên cùng số cạnh (cận dưới); G theo tương quan input (B6, L-050 kiểu).
12. **Dataset**: synthetic exploratory seed 0–9.
13. **Metrics**: AUROC; precision/recall đồ thị; Δ_oracle.
14. **Xác nhận**: chênh lệch ≥ δ_S, p_Holm < 0.05 ở ≥ 2 family tại n ≤ 200.
15. **Bác bỏ**: TOST ±δ_S cho chênh lệch ở mọi family/n.
16. **Confounders**: chất lượng đồ thị khác nhau giữa estimator; cạnh thừa vs cạnh thiếu có tác động khác nhau (báo cáo tách).
17. **Tài nguyên**: trong H-P13.
18. **Nếu đúng**: bất lợi thực tế đo được của PQC topology-designed (γ).
19. **Nếu sai**: lỗi đồ thị là chi phí chung, không riêng PQC.
20. **Tiếp theo**: chọn G "bảo thủ" (ít cạnh) cho PQC; đo trade-off.

### H-P13 — Không có lợi thế sample efficiency: PQC (G học) không cần ≤ 1/1.5 số mẫu của twin/EBM (G học) để đạt cùng AUROC ở bất kỳ n nào
- **Trạng thái 2026-12-10: được hỗ trợ (thăm dò, synthetic)** — E045/E046: 0/21 ô PQC_learned vượt bar cổ điển (F-012).
1. **ID**: H-P13 (I-22; test pre-register H-S05 phần sample efficiency).
2. **RQ**: RQ-03, RQ-14.
3. **Phát biểu**: Trên chain, star, pairwise_sparse_low, xor_pairwise, parity3, mixed_messy, small_n_pairwise, n ∈ {50, 100, 200, 400, 800, 1600}, đường cong học của PQC (G học) nằm dưới hoặc trong δ_S của twin/EBM (G học) ở mọi n.
4. **Cơ sở**: F-011; L-058 Fig.4 (lợi thế n nhỏ biến mất khi n ≥ 20 với KRR LOOCV); H-P09.
5. **Cơ chế**: cùng support ⇒ cùng tốc độ học; twin lồi ổn định hơn ở n nhỏ.
6. **Giả định**: ngân sách tuning bằng nhau (đề xuất 3–8 cấu hình/mô hình cho Stage II; PREREG mặc định 20 cho confirmatory — ghi lệch này trong decision log trước khi chạy).
7. **Alternatives**: PQC hiệu quả mẫu hơn ở n ≤ 100 (prior PQC, như H-P02 ở bản 1 qubit).
8. **Null** (α): ∃ n với tỉ lệ mẫu ≤ 1/1.5.
9. **Prediction**: tỉ lệ n_PQC/n_twin để đạt AUROC mục tiêu ≥ 1 ở mọi family.
10. **Setup**: prefix-nested n; test 5000; val 20% của n (tối thiểu 10); arm PQC {learned, oracle, mismatched, all2all}, cổ điển {twin learned/oracle, EBM auto/matched, HGB, LR}.
11. **Baselines/controls**: B4, B5, B6, B7 (audit trước train), B8.
12. **Dataset**: synthetic exploratory seed 0–9 (G2); confirmatory 1000–1019 sau G3.
13. **Metrics**: AUROC theo n; tỉ lệ sample efficiency (nội suy log-n); AP.
14. **Xác nhận** (H-P13 đúng = âm cho α): tại mọi family, không n nào có PQC − max(twin, EBM) ≥ δ_S với p_Holm < 0.05, và tỉ lệ mẫu > 1/1.5.
15. **Bác bỏ**: ≥ 1 family có tỉ lệ ≤ 1/1.5 hoặc ΔAUROC ≥ δ_S (p_Holm < 0.05) ⇒ α(i) ứng viên → kiểm α(ii) (mất khi không khớp).
16. **Confounders**: val quá nhỏ ở n = 50 (early stop nhiễu) — dùng số epoch cố định cho n ≤ 100 (khai báo trước); PQC không hội tụ.
17. **Tài nguyên**: PQC: 4 arm × 7 family × 10 seed × Σn (≈ 285 s/arm-seed-family) ≈ **22 CPU-h** không tune; × 3 cấu hình ≈ **66 CPU-h**; cổ điển ≈ 10 CPU-h. Kaggle pool.
18. **Nếu đúng**: bằng chứng G2 β/γ chính thức cho RQ\*-mq.
19. **Nếu sai**: α khả dĩ trên family đó → H-P10 + development check.
20. **Tiếp theo**: nếu đúng: CD-1 viết thành kết quả chính; nếu sai: H-P15–H-P17 trên family thắng.

### H-P14 — Ở n ≤ 400, hyperedge (bậc 3) không học được trong inner CV với recall ≥ 0.5 bởi bất kỳ estimator nào ⇒ mọi lợi thế bậc 3 thực tế bị chặn
- **Trạng thái 2026-12-10 (tổng hợp chuyển giao):** **hỗ trợ với FAST** (parity3 recall đồ thị 0.07–0.13); chưa thử estimator khác — bằng chứng: E045.
1. **ID**: H-P14 (I-16).
2. **RQ**: RQ-14, RQ-15.
3. **Phát biểu**: Trên parity3 và mixed_messy, recall@|H| của hyperedge ước lượng trong inner CV (H³ trên HGB, twin bậc 3 group-lasso, EBM residual test) < 0.5 ở n ≤ 400 và ≥ 0.9 ở n = 1600.
4. **Cơ sở**: parity3 không có tín hiệu bậc ≤ 2 (thiết kế family); E040: pqc_all2all chỉ khôi phục parity3 ở n = 1000.
5. **Cơ chế**: số hyperedge ứng viên C(d,3) lớn; tín hiệu chỉ hiện ở bậc 3 ⇒ cần n lớn.
6. **Giả định**: d = 8–10.
7. **Alternatives**: estimator mạnh (HGB H³) đã đủ ở n = 400.
8. **Null**: recall ≥ 0.5 ở n = 400.
9. **Prediction**: ngưỡng phát hiện ~n = 800 (parity3); mixed_messy có heredity (hyperedge chứa cạnh) dễ hơn.
10. **Setup**: trong H-P13; thêm bước ước lượng hyperedge.
11. **Baselines/controls**: chọn ngẫu nhiên (chance recall = 1/C(d,3)).
12. **Dataset**: synthetic exploratory seed 0–9.
13. **Metrics**: recall@|H|, AP của hyperedge; AUROC downstream.
14. **Xác nhận**: recall trung bình < 0.5 ở n ≤ 400 với CI trên < 0.6.
15. **Bác bỏ**: recall ≥ 0.5 ở n ≤ 400 cho ≥ 1 estimator.
16. **Confounders**: estimator chọn bằng chính dữ liệu test (cấm; chỉ inner CV).
17. **Tài nguyên**: < **3 CPU-h** (cổ điển).
18. **Nếu đúng**: ngay cả khi PQC biểu diễn tốt bậc 3, lợi ích bị chặn bởi bước học cấu trúc ở n nhỏ (giới hạn thực tế cho α bậc cao).
19. **Nếu sai**: topology bậc 3 không oracle khả thi ⇒ H-P11 bản learned có ý nghĩa.
20. **Tiếp theo**: PQC all2all như estimator hyperedge (I-25 đã âm ở bậc 2 — kiểm lại riêng bậc 3?).

---

## M6 — Scaling dung lượng / entanglement-rank ("Fourier wall"; RQ-15, RQ-17)

### H-P15 — Khi kích thước hyperedge k tăng, twin Fourier đầy đủ suy giảm nhanh hơn PQC ở n cố định
- **Trạng thái 2026-12-10 (tổng hợp chuyển giao):** **hỗ trợ một phần**: đúng ở product (k5 n=800: twin 0.715 vs PQC 0.768) và additive_k ≥ 4; **sai** ở highrank (twin ≥ PQC mọi k) — bằng chứng: E047.
1. **ID**: H-P15 (I-21; đại diện lập luận L-038).
2. **RQ**: RQ-15, RQ-04.
3. **Phát biểu**: Với target tích k nhân tử tần số K = 1–2 trên hyperedge kích thước k ∈ {2, 3, 4, 5} (d = 10, n ∈ {200, 800}), PQC (topology phủ hyperedge, audit sạch) vượt twin Fourier đầy đủ (số đặc trưng (2K+1)^k) với ΔAUROC ≥ δ_S tại k ≥ 4.
4. **Cơ sở**: đếm đặc trưng twin (2K+1)^k vs tham số PQC O(k·L); L-038 (phổ joint dày); I-34.
5. **Cơ chế**: phương sai twin ∝ (2K+1)^k / n.
6. **Giả định**: PQC huấn luyện được ở k ≤ 5 (không barren ở 10 qubit, L ≤ 3).
7. **Alternatives**: H-P16 (low-rank twin khép khoảng cách); PQC cũng suy giảm do tối ưu hoá.
8. **Null**: PQC − twin đầy đủ ≤ 0 ở mọi k.
9. **Prediction**: crossover ở k ≈ 4 (n = 200), k ≈ 5 (n = 800).
10. **Setup**: family mới "product_k" (exploratory; tham số khai báo trước; không dùng seed confirmatory); seed 0–9.
11. **Baselines/controls**: twin đầy đủ (ridge), twin low-rank (H-P16), HGB matched, MLP, LCAM (I-29); **adversarial**: target tổng các nhân tử (additive) cùng k — nơi twin/EBM phải thắng.
12. **Dataset**: synthetic exploratory seed 0–9.
13. **Metrics**: AUROC; số tham số; thời gian.
14. **Xác nhận**: PQC − twin đầy đủ ≥ δ_S, p_Holm < 0.05 ở k ≥ 4 (≥ 1 n).
15. **Bác bỏ**: twin đầy đủ ≥ PQC − δ_S ở mọi k (non-inferiority).
16. **Confounders**: family thiết kế ưu ái PQC — khai báo cả adversarial; target tích là rank-một (ưu ái low-rank twin, cố ý — để kiểm H-P16).
17. **Tài nguyên**: 4 k × 2 n × 10 seed × (PQC ~3 cấu hình) ≈ 240 fit × ~60 s × 3 ≈ **12 CPU-h** + twin/HGB ~5 CPU-h.
18. **Nếu đúng**: tồn tại cửa sổ "Fourier wall" so với twin **ngây thơ** — chỉ có giá trị nếu H-P16 sai.
19. **Nếu sai**: ngay cả twin ngây thơ đủ ⇒ lập luận L-038 không áp dụng ở regime này (γ/β).
20. **Tiếp theo**: H-P16 (bắt buộc trước bất kỳ claim nào).

### H-P16 — Twin low-rank (CP rank ≤ 2 trên mỗi ball / TT) tương đương PQC ở mọi k
- **Trạng thái 2026-12-10 (tổng hợp chuyển giao):** **hỗ trợ (mạnh hơn: CP ≥ PQC)** — vd. product_k5 n=800 cp_r2 0.805 vs 0.768; highrank_k4 n=800 cp_r4 0.827 vs 0.784 — bằng chứng: E047.
1. **ID**: H-P16 (cạnh tranh H-P15; I-20).
2. **RQ**: RQ-17.
3. **Phát biểu**: Trong thiết lập H-P15, twin CP rank R ≤ 2 (tham số O(R·k·K)) đạt AUROC tương đương PQC (TOST ±δ_S) ở mọi k, kể cả khi twin đầy đủ thua.
4. **Cơ sở**: L-099 (không entangle ⇒ rank-một), L-043/L-059 (MPS dequantization), entanglement thấp trong mạch thưa (L-059).
5. **Cơ chế**: PQC với entangler thưa có tensor hệ số hạng thấp; low-rank twin có cùng inductive bias "tích hàm 1 biến".
6. **Giả định**: tối ưu CP không lồi giải được với vài init (ngân sách bằng PQC).
7. **Alternatives**: H-P15 + PQC có rank cao hơn hiệu dụng (cần R lớn ⇒ twin mất lợi thế tham số).
8. **Null** (TOST): |PQC − lowrank| ≥ δ_S.
9. **Prediction**: rank hiệu dụng của tensor hệ số PQC đã train ≤ 2 (SVD theo bipartition).
10. **Setup**: như H-P15 + đo rank PQC (DFT trên lưới (2L+1)^k ≤ 7^5 = 16 807 điểm — khả thi).
11. **Baselines/controls**: twin đầy đủ; twin rank-một; R ∈ {1, 2, 4}.
12. **Dataset**: synthetic exploratory seed 0–9 (+ target rank-cao adversarial: tổng 2 tích độc lập trên cùng hyperedge).
13. **Metrics**: AUROC; rank hiệu dụng; số tham số.
14. **Xác nhận**: TOST ±δ_S đạt ở mọi k ∈ {2..5} và n.
15. **Bác bỏ**: PQC − lowrank(R ≤ 4) ≥ δ_S, p_Holm < 0.05 ở ≥ 1 k.
16. **Confounders**: target tích rank-một ưu ái low-rank — bắt buộc chạy target rank-cao.
17. **Tài nguyên**: ~**6 CPU-h** (cổ điển + phân tích rank).
18. **Nếu đúng**: cửa sổ Fourier wall đóng bởi dequantization có cấu trúc (β mạnh).
19. **Nếu sai**: cửa sổ α tồn tại trên target rank-cao — đặc tả hẹp, cần H-P17 và development check.
20. **Tiếp theo**: H-P17; liên hệ hồ sơ cấu trúc dataset thật (H-P19: target thật có rank cao không? — dự kiến không).

### H-P17 — Entanglement của mạch đã train không giải thích ΔAUROC (PQC − twin) sau khi kiểm soát support
1. **ID**: H-P17 (I-23; cấp đặc thù lượng tử).
2. **RQ**: RQ-17, RQ\*-mq.
3. **Phát biểu**: Trong các ô (family, k, n, G) của H-P09/H-P15, tương quan hạng giữa entanglement trung bình theo dữ liệu (entropy bipartition / OSEE, B12) và ΔAUROC(PQC − twin cùng support) có |ρ| < 0.3; giảm góc CPhase (can thiệp entanglement) không làm thay đổi Δ ngoài δ_S khi support giữ nguyên.
4. **Cơ sở**: L-059 (entanglement thấp ở QKAN); Thm C (support chỉ phụ thuộc đồ thị, không độ lớn entanglement, khi generic).
5. **Cơ chế**: entanglement chỉ là phương tiện tạo support; khi support cố định, lượng entanglement không mang thông tin dự đoán.
6. **Giả định**: CPhase(γ) với γ ≠ 0, π vẫn generic (support không đổi).
7. **Alternatives**: entanglement mạnh tương ứng với tương tác mạnh hơn được học (có tương quan dương).
8. **Null**: |ρ| ≥ 0.3 hoặc can thiệp thay đổi Δ ≥ δ_S.
9. **Prediction**: ρ ≈ 0; can thiệp γ ∈ {π, π/2, π/4} cho Δ trong ±δ_S.
10. **Setup**: hậu xử lý mô hình đã train + 1 lượt can thiệp CPhase.
11. **Baselines/controls**: pqc_none (entanglement 0).
12. **Dataset**: synthetic exploratory seed 0–9.
13. **Metrics**: entropy bipartition, OSEE; ΔAUROC.
14. **Xác nhận**: |ρ| < 0.3 (bootstrap CI chứa 0) **và** TOST ±δ_S cho can thiệp.
15. **Bác bỏ**: |ρ| ≥ 0.5 với CI loại 0, hoặc can thiệp làm Δ thay đổi ≥ δ_S (p_Holm < 0.05).
16. **Confounders**: entanglement tương quan với độ lớn tương tác của target (family khác nhau) — phân tích trong family.
17. **Tài nguyên**: ~**3 CPU-h**.
18. **Nếu đúng**: trả lời phản biện "entanglement captures interactions": không ngoài support (γ/β).
19. **Nếu sai**: có cơ chế lượng tử ngoài support đáng nghiên cứu (đối tượng α).
20. **Tiếp theo**: nếu sai: thiết kế family có tương tác mạnh/yếu để kiểm entanglement theo liều.

---

## M7 — Phổ / tần số (tinh chỉnh H-S03)

### H-P24 — Trên tương tác tần số cao, thâm hụt của PQC là do ngân sách tần số (biểu diễn), không do spectral bias riêng của PQC
1. **ID**: H-P24 (I-08, I-12; tinh chỉnh H-S03).
2. **RQ**: RQ-16, RQ-01 (bản nhiều qubit).
3. **Phát biểu**: Trên pairwise_sparse_high (nhân tử cos kπx, k = 3..6), PQC khớp L = 2 và twin cùng tập tần số (|ω_q| ≤ 2) có thâm hụt như nhau (TOST ±δ_S) so với twin tần số đủ (|ω_q| ≤ 6); tăng L (hoặc scaling encoding học được) thu hẹp thâm hụt của PQC tương ứng twin cùng tần số.
4. **Cơ sở**: Prop-1/L-004 (tần số ≤ số lần encoding); L-094 (trainable frequency); L-032/L-095 (spectral bias).
5. **Cơ chế**: thiếu tần số trong lớp hàm (biểu diễn) quyết định; spectral bias tối ưu hoá chỉ thứ yếu.
6. **Giả định**: scaling a của E040 khởi tạo π/2, có thể học (a·x dịch tần số hiệu dụng).
7. **Alternatives**: PQC kém hơn twin cùng tần số do spectral bias (học chậm tần số cao) — H-S03 dạng mạnh.
8. **Null** (cho phép bác bỏ "ngân sách"): PQC − twin cùng tần số < −δ_S.
9. **Prediction**: E040 pairwise_sparse_high: pqc_matched 0.567/0.635 vs ebm_matched 0.622/0.674 — twin cùng tần số sẽ ≈ PQC; twin tần số đủ > cả hai.
10. **Setup**: L ∈ {2, 3, 6} cho PQC; twin K ∈ {2, 3, 6}; a cố định vs học; n ∈ {200, 1000}; seed 0–9.
11. **Baselines/controls**: EBM matched (không giới hạn tần số), HGB.
12. **Dataset**: synthetic exploratory seed 0–9.
13. **Metrics**: AUROC; năng lượng phổ học được theo tần số.
14. **Xác nhận**: TOST ±δ_S giữa PQC(L) và twin(K = L) ở mọi L.
15. **Bác bỏ**: PQC(L) − twin(K = L) ≤ −δ_S với p_Holm < 0.05 (spectral bias riêng của PQC).
16. **Confounders**: L lớn khó train; a học được làm tần số không nguyên (twin cần a tương ứng — dùng a của PQC đã train cho twin "khớp").
17. **Tài nguyên**: L = 6 ở 10 qubit ~3× chi phí: ≈ **10 CPU-h**.
18. **Nếu đúng**: "spectral bias của PQC" trong hybrid = vấn đề ngân sách tần số, dequantize được (β).
19. **Nếu sai**: spectral bias thật của tham số hoá PQC — một bất lợi đo được (γ) hoặc prior hữu ích khi target tần số thấp.
20. **Tiếp theo**: target tần số thấp: spectral bias có trở thành lợi thế ở n nhỏ? (liên hệ H-P03).

---

## M8 — Kiến trúc hybrid (CD-9; chỉ thực thi đầy đủ sau G2)

### H-P18 — Lợi ích của phân rã "KAN main + residual tương tác trực giao" đến từ phân rã ANOVA, không từ module lượng tử
- **Trạng thái 2026-12-10 (E050, F-015): không có lợi ích để quy nguyên nhân** — AFLR (phân rã ANOVA cổ điển: additive + cặp Fourier CP hạng thấp) không hơn LR/EBM trên 4 dataset development (Δ AUROC −0.011…+0.001) ⇒ tiền đề "có lợi ích" không thoả; giả thuyết không kiểm được ở dạng gốc.
1. **ID**: H-P18 (I-03, I-28, I-29).
2. **RQ**: RQ-08, RQ-21.
3. **Phát biểu**: Trên synthetic có ground truth (chain, star, mixed_messy, n ≤ 400), hybrid "KAN additive + residual purified" cải thiện interaction recovery AP ≥ 0.10 so với KAN 2 tầng tự do; và residual = twin cùng G cho AP trong ±0.05 (TOST) của residual = PQC cùng G.
4. **Cơ sở**: L-084 (purification fANOVA); L-082 (KAAM); identifiability.
5. **Cơ chế**: trực giao hoá loại "rò" main effect vào residual ⇒ TII sạch hơn.
6. **Giả định**: purification ổn định ở n nhỏ (chiếu theo phân phối thực nghiệm train).
7. **Alternatives**: KAN tự do đã định danh đủ (không cải thiện); PQC residual có lợi ích riêng (α).
8. **Null**: ΔAP(hybrid − KAN tự do) < 0.10; hoặc AP(PQC residual) − AP(twin residual) ≥ 0.05.
9. **Prediction**: cải thiện AP có ở cả hai residual, như nhau.
10. **Setup**: pilot exploratory (screening P8 chỉ sau G2); seed 0–9; n ∈ {200, 400}.
11. **Baselines/controls**: EBM auto (GA2M), KAN 2 tầng, LCAM (I-29).
12. **Dataset**: synthetic exploratory; development datasets chỉ ở P8 (sau G2), AUROC non-inferiority δ_R.
13. **Metrics**: AP, recall@|E|; AUROC.
14. **Xác nhận**: ΔAP ≥ 0.10 (p_Holm < 0.05) **và** TOST ±0.05 PQC-residual vs twin-residual.
15. **Bác bỏ**: ΔAP < 0.05 (CI trên < 0.10), hoặc PQC-residual − twin-residual ≥ 0.10 AP (khi đó là ứng viên α, không bác bỏ phân rã).
16. **Confounders**: số tham số khác nhau giữa hybrid và KAN tự do; tuning.
17. **Tài nguyên**: pilot ~**10 CPU-h**; full P8 sau G2.
18. **Nếu đúng**: phương pháp β "ANOVA-structured hybrid" mà phần lượng tử thay được bằng twin.
19. **Nếu sai**: phân rã không có ích ở n nhỏ → γ.
20. **Tiếp theo**: so LCAM vs EBM trên family có hyperedge (RQ-21).

---

## M9 — ⟂ Cấu trúc dữ liệu lâm sàng (divergent; tinh chỉnh H-S06)

### H-P19 — Target lâm sàng trên dataset uy tín là "additive–đơn điệu–tần số thấp"
- **Trạng thái 2026-12-10: hỗ trợ gián tiếp (development)** — E044: KAN-only > mọi link; E050: LR class-balanced là baseline mạnh nhất ở 3/4 dataset development (EBM ở DS-08, chênh 0.002), không mô hình có tương tác (EBM, HGB, LCAM, AFLR) hơn LR (F-015). Chưa đo trực tiếp hồ sơ cấu trúc (đơn điệu, tần số) — I-44.
1. **ID**: H-P19 (I-44).
2. **RQ**: RQ-22, RQ-07.
3. **Phát biểu**: Trên DS-01 ILPD drop18 và development datasets, (a) tỉ phần phương sai logit thuộc term bậc ≥ 2 (fANOVA trên mô hình tốt nhất có tương tác, ước lượng trong outer-train) < 10%; (b) ≥ 70% shape function main effect của EBM đơn điệu (sau làm trơn) hoặc đơn mode; (c) ≥ 80% năng lượng phổ của shape function ở 3 tần số Fourier thấp nhất trên miền chuẩn hoá.
4. **Cơ sở**: E020 (không tương tác rõ); L-038 §8 (tiên đoán "refuse"); tri thức liều–đáp ứng xét nghiệm `[UNVERIFIED]` như lập luận chung.
5. **Cơ chế**: biến lâm sàng có quan hệ rủi ro đơn điệu; tương tác bậc cao cần n ≫ dataset.
6. **Giả định**: fANOVA của mô hình ước lượng là proxy hợp lý (giới hạn: không phải hàm thật).
7. **Alternatives**: tương tác có nhưng không phát hiện được ở n hiện có (power) — phân biệt bằng H-P21 (synthetic twin cùng n: nếu tương tác 20% vẫn phát hiện được ở n đó thì "không có" là đáng tin).
8. **Null**: tỉ phần bậc ≥ 2 ≥ 10% hoặc < 70% shape đơn điệu.
9. **Prediction**: (a) ~2–8%; (b) đa số đơn điệu; (c) thoả.
10. **Setup**: mô tả, outer 5×5; chỉ train fold; **không** chạy trên confirmatory datasets trước G3; sanity datasets chỉ để kiểm pipeline.
11. **Baselines/controls**: synthetic có tỉ phần biết trước (kiểm estimator); permutation null cho tỉ phần.
12. **Dataset**: ILPD (exploratory) + development datasets (hiện DS-08; thay thế khi được gán).
13. **Metrics**: tỉ phần theo bậc, chỉ số đơn điệu, tập trung phổ.
14. **Xác nhận**: (a)–(c) đúng trên ILPD và ≥ 1 development dataset (mô tả kèm CI bootstrap qua fold).
15. **Bác bỏ**: (a) ≥ 10% với CI dưới > 5% trên ≥ 1 dataset.
16. **Confounders**: ít dataset (1–2 hiện có) ⇒ không tổng quát; cộng tuyến làm fANOVA bất ổn (interventional vs conditional).
17. **Tài nguyên**: < **3 CPU-h**.
18. **Nếu đúng**: giải thích trực tiếp vì sao mọi mô hình tương tác (lượng tử hay không) không giúp; hồ sơ cấu trúc dùng làm sàng lọc B11.
19. **Nếu sai**: có dataset uy tín mang tương tác ⇒ ứng viên case study T-INT thật (không thuộc vùng đã loại).
20. **Tiếp theo**: H-P21 (synthetic twin); lặp lại khi dataset thay thế được duyệt (chỉ vùng exploratory/development).

### H-P20 — Trần AUROC của ILPD là giới hạn thông tin/nhãn, không phải giới hạn mô hình
1. **ID**: H-P20 (I-45).
2. **RQ**: RQ-23.
3. **Phát biểu**: Trên ILPD drop18, (a) mọi lớp mô hình đa dạng (LR, EBM, HGB, SVM-RBF, kNN, MLP; TabPFN nếu khả thi) có AUROC trong δ_R của mô hình tốt nhất hoặc kém hơn; (b) tương quan hạng dự đoán OOF giữa các mô hình tốt ≥ 0.8; (c) độ dốc learning curve ở n đầy đủ < 0.01 AUROC mỗi lần gấp đôi n.
4. **Cơ sở**: F-004, E013, E020 (EBM/LR/HGB 0.74–0.77); nhãn "expert" (audit DS-01).
5. **Cơ chế**: thông tin trong 10 feature về nhãn bị chặn (nhiễu nhãn/nhãn không xác định rõ).
6. **Giả định**: các mô hình được tune trong inner CV.
7. **Alternatives**: một lớp mô hình chưa thử vượt trần (vd. TabPFN).
8. **Null**: có mô hình vượt best − (trần) > δ_R; hoặc độ dốc ≥ 0.01.
9. **Prediction**: (a)–(c) đúng.
10. **Setup**: tái sử dụng E013 (đã có 9 mô hình) + learning curve subsample (B8) + kNN/TabPFN.
11. **Baselines/controls**: mô hình label-noise mô phỏng (synthetic với lật nhãn biết trước) để hiệu chỉnh diễn giải.
12. **Dataset**: DS-01 ILPD drop18 (exploratory).
13. **Metrics**: AUROC, tương quan OOF, độ dốc learning curve.
14. **Xác nhận**: (a)–(c) đúng.
15. **Bác bỏ**: một mô hình vượt LR > δ_R với p (Nadeau–Bengio) < 0.05.
16. **Confounders**: drop18 đã loại ca khó (F-007) — trần thật của keep-all còn thấp hơn.
17. **Tài nguyên**: < **4 CPU-h**.
18. **Nếu đúng**: ILPD không thể là nơi chứng minh phương pháp; mọi claim AUROC ≫ 0.8 trên ILPD đáng nghi (L-088, L-089) — γ.
19. **Nếu sai**: có tín hiệu chưa khai thác — đáng tìm hiểu lớp mô hình đó.
20. **Tiếp theo**: H-P23 (inflation do loại dòng) để giải thích số cao trong literature.

### H-P21 — Synthetic twin hiệu chỉnh theo hồ sơ cấu trúc tiên đoán được xếp hạng mô hình trên dữ liệu thật
1. **ID**: H-P21 (I-53; bán-divergent).
2. **RQ**: RQ-22.
3. **Phát biểu**: Xếp hạng mô hình (LR, EBM add/pair, HGB, twin, PQC none/matched-learned) trên synthetic twin của mỗi dataset (generator đặt theo hồ sơ cấu trúc H-P19 + n + prevalence + tương quan) có Spearman ≥ 0.7 với xếp hạng trên dataset thật (cùng protocol).
4. **Cơ sở**: nếu hiệu năng chỉ phụ thuộc cấu trúc target và n, twin tiên đoán được.
5. **Cơ chế**: —
6. **Giả định**: hồ sơ cấu trúc ước lượng đủ chính xác; nhiễu nhãn được mô hình hoá.
7. **Alternatives**: yếu tố ngoài hồ sơ (phân phối đuôi, missingness, outliers) quyết định.
8. **Null**: Spearman < 0.4.
9. **Prediction**: ρ ≥ 0.7 trên ILPD.
10. **Setup**: hiệu chỉnh chỉ từ thống kê mô tả của train/exploratory (không dùng kết quả so sánh mô hình trên dataset đó); không áp dụng cho confirmatory trước G3.
11. **Baselines/controls**: generator mặc định (không hiệu chỉnh) — ρ phải thấp hơn.
12. **Dataset**: synthetic (twin) + ILPD + development datasets.
13. **Metrics**: Spearman xếp hạng; |ΔAUROC| giữa twin và thật.
14. **Xác nhận**: ρ ≥ 0.7 trên ≥ 2 dataset và > ρ của generator mặc định.
15. **Bác bỏ**: ρ < 0.4 trên mọi dataset.
16. **Confounders**: ít mô hình ⇒ Spearman nhiễu; xếp hạng gần nhau (chênh < δ_R).
17. **Tài nguyên**: ~**8 CPU-h** (có PQC).
18. **Nếu đúng**: biện minh định lượng cho T2 (synthetic đại diện được dữ liệu thật) — γ.
19. **Nếu sai**: synthetic thiếu yếu tố quan trọng; giới hạn phải nêu trong paper.
20. **Tiếp theo**: mở rộng hồ sơ (missingness, đuôi) nếu sai.

---

## M10 — ⟂ Đánh giá / meta-science (divergent)

### H-P22 — Protocol thông dụng sinh "lợi thế lượng tử" dương tính giả với tỉ lệ ≥ 20% khi hai mô hình tương đương
1. **ID**: H-P22 (I-42, I-52).
2. **RQ**: RQ-24, RQ-12.
3. **Phát biểu**: Với hai mô hình đã biết tương đương (C00 vs C01 trên ILPD: TOST đạt, F-010; và PQC vs twin trên synthetic nếu H-P09 đúng), protocol "1 split cố định + chọn epoch/seed/cấu hình tốt nhất trên test + báo cáo accuracy hoặc AUROC" tuyên bố "A > B" (Δ ≥ 0.02 hoặc p < 0.05 không hiệu chỉnh) với tần suất ≥ 20%; protocol PREREG (nested CV, Nadeau–Bengio, Holm) ≤ 5%.
4. **Cơ sở**: winner's curse; SD AUROC ~0.04 với n_test ≈ 110 (F-003 CI [0.60, 0.80]); L-075, L-008.
5. **Cơ chế**: chọn max trên k cấu hình trên test + phương sai split.
6. **Giả định**: mô phỏng phản ánh thực hành (lấy từ các paper trong I-38: số cấu hình, kiểu split).
7. **Alternatives**: tỉ lệ FP thấp (< 10%) vì khác biệt split ít ảnh hưởng.
8. **Null**: FP ≤ 10% ở protocol thông dụng.
9. **Prediction**: FP tăng theo k (số cấu hình thử) ~√(2 ln k)·SD.
10. **Setup**: 200 split ngẫu nhiên × k ∈ {1, 5, 20} × 2 cặp mô hình; dùng dự đoán đã có (E011/E012 OOF) nếu có, nếu không fit lại mô hình rẻ (C01/LR) — PQC 1 qubit đắt ⇒ cặp chính dùng C01 vs C02 (tương đương, rẻ hơn) + cặp C00 vs C01 với số split nhỏ hơn.
11. **Baselines/controls**: protocol PREREG trên cùng dữ liệu (FP mục tiêu ≤ 5%); cặp có khác biệt thật (LR vs C00 `last`) để đo power.
12. **Dataset**: DS-01 ILPD drop18 (exploratory) + synthetic.
13. **Metrics**: tỉ lệ FP; power.
14. **Xác nhận**: FP ≥ 20% (CI Wilson dưới > 15%) ở protocol thông dụng với k ≥ 5, và ≤ 5% ở PREREG.
15. **Bác bỏ**: FP < 10% (CI trên < 12%) ở k = 20.
16. **Confounders**: định nghĩa "tuyên bố lợi thế" (khai báo trước); ảnh hưởng của chọn ngưỡng.
17. **Tài nguyên**: ~**5–15 CPU-h** (tuỳ cần fit lại KAN).
18. **Nếu đúng**: đóng góp γ độc lập: con số cụ thể về độ tin cậy của claim QML tabular; động cơ cho I-37.
19. **Nếu sai**: protocol thông dụng ít tệ hơn nghĩ — vẫn công bố được (giảm lo ngại).
20. **Tiếp theo**: áp lên claim cụ thể trong literature (I-38): xác suất claim là FP.

### H-P23 — Loại "ca khó" theo lỗi phân loại test (kiểu F-007) thổi phồng AUROC theo cách phụ thuộc mô hình
- **Trạng thái 2026-12-10 (tổng hợp chuyển giao):** **hỗ trợ mô tả trên ILPD** (drop18: KQML +0.031/+0.041, LR +0.013); mô phỏng chưa chạy (D-030: ưu tiên thấp, chỉ synthetic) — bằng chứng: E011–E013.
1. **ID**: H-P23 (I-43).
2. **RQ**: RQ-25, RQ-06.
3. **Phát biểu**: Loại k ca có xác suất sai cao theo một mô hình tham chiếu M_ref trước split làm AUROC tăng đơn điệu theo k/n cho mọi mô hình, với mức tăng lớn hơn cho mô hình cùng họ với M_ref (≥ 1.5× mức tăng của LR), nhất quán với drop18 (KQML +0.03/+0.04 vs LR +0.013, F-010).
4. **Cơ sở**: F-002 (15/18 âm, 10/15 LR-misclassified), F-007, E011–E013.
5. **Cơ chế**: chọn mẫu phụ thuộc kết quả của một lớp mô hình ⇒ loại đúng ca mà lớp đó sai.
6. **Giả định**: M_ref mô phỏng được (quantum hybrid ~ KAN/PQC; dùng mô hình rẻ cùng họ: KAN-only C02).
7. **Alternatives**: inflation đồng đều giữa mô hình (chỉ do loại ca khó nói chung).
8. **Null**: tỉ lệ inflation (cùng họ / LR) ≤ 1.2.
9. **Prediction**: inflation ≈ tuyến tính ở k/n ≤ 5%; tỉ lệ ≥ 1.5.
10. **Setup**: ILPD keep-all làm gốc (cấu hình mô phỏng, **không** đổi cấu hình chính D-024), k ∈ {0, 9, 18, 36}; synthetic với ca khó biết trước.
11. **Baselines/controls**: loại k ca **ngẫu nhiên** (control: inflation ≈ 0); loại theo M_ref khác họ (LR).
12. **Dataset**: DS-01 ILPD (exploratory; keep-all chỉ là nền mô phỏng, không phải phân tích chính — D-024 không bị ảnh hưởng) + synthetic.
13. **Metrics**: ΔAUROC theo k và theo mô hình.
14. **Xác nhận**: inflation đơn điệu (Spearman k–Δ ≥ 0.9) **và** tỉ lệ cùng họ/LR ≥ 1.5 (bootstrap CI dưới > 1.2).
15. **Bác bỏ**: tỉ lệ CI trên < 1.2 (inflation không phụ thuộc mô hình).
16. **Confounders**: KAN-only không phải M_ref thật (Donaire et al. dùng mô hình riêng, L-028f); D-024 cấm chạy thêm keep-all cho thăm dò — **cần phiên chính xác nhận** đây là mô phỏng integrity (giá trị cho báo cáo D-024), không phải "keep-all cho ablation".
17. **Tài nguyên**: ~**4 CPU-h** (mô hình rẻ).
18. **Nếu đúng**: định lượng được bias của cấu hình drop18 cho trình bày trung thực (D-024) + công cụ phát hiện cho literature.
19. **Nếu sai**: drop18 là inflation chung, không ưu ái KQML.
20. **Tiếp theo**: quy tắc phát hiện từ dữ liệu công bố (tỉ lệ nhãn của dòng bị loại vs toàn bộ).

---

## Bảng tổng hợp

| ID | Cấp | Tinh chỉnh | CD | Dữ liệu | CPU-h (ước) | Phụ thuộc |
|---|---|---|---|---|---|---|
| H-P01 | M2 | H-S01 | CD-5 | ILPD + dev | 30 | — |
| H-P02 | M2 | H-S01 | CD-5 | ILPD + dev | 20 (có điều kiện) | H-P01 bác bỏ |
| H-P03 | M2 | H-S01, H-S03 | CD-5 | ILPD + dev | 10 | H-P01 |
| H-P04 | M1 | H-S04 | CD-6 | — | 3 | review D-022 |
| H-P05 | M1 | H-S04 | CD-6 | — | 5 | H-P04 |
| H-P06 | M1 | H-S04 | CD-6 | synthetic | 2 | H-P05 |
| H-P07 | M3 | H-S05 | CD-4 | synthetic | 3 (+chung) | H-P09 (PQC seed 5–9) |
| H-P08 | M3 | H-S05 | CD-4 | synthetic | 6 | H-P07 |
| H-P09 | M4 | H-S05 | CD-1 | synthetic | 15 | — |
| H-P10 | M4 | H-S05 | CD-1/3 | synthetic | 0 (hợp nhất) | H-P09, P11, P13, P15–17 |
| H-P11 | M4 | H-S05 | CD-1 | synthetic | 1 (+chung) | E041 |
| H-P12 | M5 | H-S05 | CD-2 | synthetic | (trong H-P13) | H-P13 |
| H-P13 | M5 | H-S05 | CD-2 | synthetic | 66–76 | H-P09 (twin), audit B7 |
| H-P14 | M5 | H-S05 | CD-2 | synthetic | 3 | — |
| H-P15 | M6 | H-S05 | CD-3 | synthetic (family mới) | 17 | H-P09, I-17 |
| H-P16 | M6 | — | CD-3 | synthetic | 6 | H-P15 |
| H-P17 | M6 | — | CD-3/4 | synthetic | 3 | H-P09, H-P15 |
| H-P18 | M8 | — | CD-9 | synthetic (dev sau G2) | 10 | G2 |
| H-P19 | M9 | H-S06 | CD-8 | ILPD + dev | 3 | — |
| H-P20 | M9 | — | CD-8 | ILPD | 4 | — |
| H-P21 | M9 | H-S06 | CD-8 | synthetic + ILPD + dev | 8 | H-P19 |
| H-P22 | M10 | H-S02 | CD-7 | ILPD + synthetic | 5–15 | (H-P09 cho cặp synthetic) |
| H-P23 | M10 | H-S02 | CD-7 | ILPD (mô phỏng) + synthetic | 4 | xác nhận D-024 (xem trường 16) |
| H-P24 | M7 | H-S03 | CD-5/1 | synthetic | 10 | H-P09 |

Tổng ước lượng nếu chạy hết: ~**240–260 CPU-h** (H-P13 chiếm ~30%); thứ tự và cắt giảm: `ideas/PRIORITY_AND_DEPENDENCIES.md`.
