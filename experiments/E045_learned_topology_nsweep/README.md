# E045 — X-4 (nửa đầu): topology học chỉ trên train, n-sweep (thăm dò, synthetic)

- Trạng thái: ✅ 210/210 unit (Kaggle; 7 family × n ∈ {100, 400, 1600} × seed 0–9). Script `run.py`; tổng hợp `aggregate.py` → `summary.md`.
- Thiết kế (khai báo trước trong manifest/X-4; H-P12..H-P14): đồ thị tương tác ước lượng **chỉ từ train** (FAST pair ranking, số cạnh k ∈ {0,1,2,3,5,8} chọn theo val AUROC của Fourier twin); **cùng** đồ thị đưa cho PQC/twin/EBM "learned". Đối chứng oracle (đồ thị thật), `ebm_auto`, HGB (8 cấu hình chọn trên val), LR. Mọi mô hình fit chỉ trên train; val chỉ để chọn/early stop; test 5000 dòng mới.
- Quy tắc quyết định (khai báo trước): PQC_learned − max(twin_learned, ebm_learned) ≥ δ_S = 0.01 và p_Holm < 0.05 (Holm qua 21 ô) ⇒ tín hiệu α; ngược lại ⇒ bằng chứng β/γ cho RQ\*-mq.

## Kết quả
- **Không ô nào đạt quy tắc α** (`summary.md`). So với bar cổ điển tốt nhất (twin/EBM/HGB/LR), PQC_learned có Δ trung bình **âm ở 21/21 ô** (vd. xor n=1600 −0.024, p_Holm 1e−6; star n=400 −0.070).
- Khoảng cách learned vs oracle lớn ở n nhỏ cho mọi mô hình (đồ thị học kém: recall 0.1–0.4 ở n=100, ≥ 0.8 ở n=1600 trừ parity3) — đây là hiệu ứng **học cấu trúc**, không đặc thù lượng tử; PQC không bù được lỗi đồ thị tốt hơn EBM/twin.
- **parity3**: FAST (pairwise) không phát hiện được tương tác bậc 3 thuần (recall ≈ 0.1). PQC_learned > twin/EBM cùng đồ thị ở n = 400 (+0.166, 7/10, p 0.036, p_Holm 0.40 — không đạt), vì light-cone của PQC trên đồ thị học được (L ≤ 3) phủ tập con bậc 3 mà twin "cạnh + tam giác" không có. So với HGB không ràng buộc, PQC không hơn (n=400: −0.007; n=1600: HGB 0.901 vs PQC 0.547). Đối chứng đúng — twin trên **reachable support** của cùng đồ thị — là E046.
- Nhất quán với F-011: trên cùng cấu trúc (oracle hay học được), mô hình cổ điển ≥ PQC.

## Giới hạn
Một bộ học đồ thị (FAST + chọn k theo twin); PQC 3 cấu hình (L ∈ {1,2,3}, lr 0.05); p không hiệu chỉnh trong bảng chính trừ cột p_Holm; synthetic.
