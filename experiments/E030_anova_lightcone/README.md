# E030 — ANOVA support của PQC re-uploading vs light-cone (T-INT I1 / T-THEORY, Conj-2)

| | |
|---|---|
| Phase | Stage II thăm dò sớm (S′, D-018); **không dùng dữ liệu** (chỉ mô phỏng mạch) ⇒ hợp lệ trước G1 |
| Hypothesis | Conj-2 (chiều cần + chiều đủ/genericity), H-S04 |
| Script | `run.py` (numpy statevector; FFT chính xác trên lưới (2L+1)^m); `run.py --summarize` |
| Seed | `default_rng(2026)`, 10 bộ tham số ngẫu nhiên / cấu hình |
| Lưới | m ∈ {2,3,4,5}, L ∈ {1,2,3}, đồ thị {none, chain (2 thứ tự cổng), ring, star (2 tâm), all-to-all}, entangler {CNOT+readout Rot, CZ+readout Rot, CZ không readout} ⇒ 228 cấu hình × 10 = 2280 mạch |
| CPU | ≈ 2.7 phút (1 lõi) |
| Ngày | 2026-12-09 |

## Thiết lập
Mỗi lớp: RX(x_q) trên mọi qubit → Rot trainable → entangler trên các cạnh (thứ tự liệt kê); có Rot ban đầu; quan sát Z_0. Output là đa thức lượng giác bậc ≤ L theo mỗi x_q ⇒ hệ số Fourier chính xác từ lưới N = 2L+1; với x ~ Uniform (độ đo tích), phương sai ANOVA của S = Σ_{supp(ω)=S} |c_ω|². "Khác 0" ⇔ var(S)/var_total > 1e-22 (zero chính xác cho ra ~1e-32 tuyệt đối).

Hai loại cone:
- **graph/order cone**: truy ngược cổng 2-qubit theo thứ tự (không xét giao hoán).
- **algebraic cone**: CZ giao hoán với nhau và với Z ⇒ một lớp CZ chỉ mở rộng tới láng giềng (không phụ thuộc thứ tự), lớp CZ ngay trước phép đo Z_0 (không readout Rot) không mở rộng.

## Kết quả (`results.json`, `summary.md`)
1. **Chiều cần**: 0/2280 mạch có term ANOVA khác 0 nằm ngoài graph cone (và ngoài algebraic cone). [numerically supported; khớp L-037]
2. **Genericity với graph cone thất bại có cấu trúc**: 48/228 cấu hình thiếu term trong cone ở **mọi** seed; 0 cấu hình thiếu ở một số seed (ngưỡng 1e-22) ⇒ zero là cấu trúc, không phải ngẫu nhiên. Tất cả 48 đều dùng CZ (không readout Rot; hoặc ring / chain với thứ tự cổng làm graph cone phình ra). Với CNOT: mọi term trong cone khác 0 ở mọi seed.
3. **Algebraic cone giải thích 2270/2280 mạch** (tập term khác 0 = mọi S ⊆ algebraic cone). 10 mạch còn lại = một cấu hình (m=4, L=2, ring, CZ, readout Rot): qubit 2 (đối diện qubit 0) nằm trong cone, các interaction chứa x_2 khác 0, nhưng **main effect {2} triệt tiêu cấu trúc** ở cả 10 seed (~1e-33).
4. Term khác 0 có thể rất nhỏ: quantile 1%/10% của phương sai tương đối nhỏ nhất trong cone ≈ 1.8e-13 / 2.9e-8 ⇒ "generic ≠ học được": tồn tại về đại số nhưng gần như không quan sát được với n nhỏ (liên quan H-S03 spectral decay).

## Diễn giải (sơ bộ, Researcher/Skeptic)
- Conj-2 nên phát biểu theo **algebraic (commutation-aware) light-cone**, không theo đồ thị. Chiều đủ ở mức *tập feature* đúng với 2270/2280; ở mức *từng ANOVA term* có ngoại lệ cấu trúc (ring CZ chẵn) ⇒ phát biểu "đủ" cần điều kiện thêm (vd. không có đối xứng/chẵn lẻ triệt tiêu; giả thuyết: hai đường lan truyền tới qubit đối diện triệt tiêu phần main effect). Chưa chứng minh.
- Skeptic: lưới nhỏ (m ≤ 5, L ≤ 3, Z_0, encoding RX, một kiểu Rot); kết luận chỉ là numerical support. Chiều "cần" là đã biết (F-008); phần có thể mới: (i) mô tả chính xác cone đại số cho CZ/CNOT trong re-uploading nhiều lớp, (ii) ngoại lệ term-level, (iii) độ lớn term → khả năng học. Cần đối chiếu với deep reads (L-037, L-038) trước khi coi là đóng góp.
