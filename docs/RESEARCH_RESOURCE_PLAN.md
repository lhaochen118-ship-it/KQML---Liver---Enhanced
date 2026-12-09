# Research Resource Plan

## 1. Tài nguyên đã xác nhận (2026-12-09, container hiện tại)
| Tài nguyên | Giá trị | Ghi chú |
|---|---|---|
| CPU | 4 lõi | `nproc` |
| RAM | 15 GB | |
| GPU | **không có** | |
| Disk | ~60 GB trống (allowance phiên) | container tạm thời: mọi thứ cần giữ phải commit/push |
| Python | 3.11 (pinned env), 3.12, 3.13 | gốc: 3.10 (Kaggle) |
| Thư viện gốc | torch 2.9.1+cpu, pykan 0.2.8, pennylane 0.42.3 (+lightning 0.42.0), sklearn 1.7.1 | cài OK; `env/requirements-pinned-py311.txt` |
| Mạng | PyPI, archive.ics.uci.edu, openml.org, arxiv.org truy cập được (HTTP 200) | |
| Quantum hardware | **không có** | chỉ simulator; không claim hardware |
| Dataset | ILPD (có); dataset ngoài: đang tải/audit bởi P4 agent (`datasets/download_external.py` → `data/external/`) | |
| Kaggle CPU (V3.2) | 1 tài khoản bật (`nhatlong`): ≤ 5 phiên đồng thời × 4 lõi; 15 tài khoản khác xác thực được nhưng **chưa bật** (D-017) | `docs/KAGGLE_EXECUTION_PLAN.md` §1; `experiments/kaggle_resources.json` |
| Agent phân tích | ≤ 3 agent song song (D-018) | |
Không giả định tài nguyên chưa xác nhận. Container bị thu hồi khi không hoạt động → môi trường phải tái tạo được bằng script.

## 2. Ước lượng chi phí chính
- PQC statevector m qubit, L layer: chi phí ~O(L·m·2^m) mỗi forward; m ≤ 10 rẻ trên CPU cho n ≤ 1000 mẫu; backprop qua TorchLayer chậm hơn ~10–50× so với lớp cổ điển tương đương → dùng `default.qubit` + backprop, hoặc `lightning.qubit` + adjoint; với m ≤ 6 cân nhắc tự viết simulator vector hoá bằng torch (batch over samples).
- KQML-Liver gốc (1 qubit, 221 mẫu, 223 epoch): dự kiến vài phút/run → grid P2.2 (~1 600 run) ≈ 20–40 CPU-giờ; cần cắt bớt bằng thiết kế phân tầng.
- TabPFN trên CPU với n ≤ 1 000: khả thi nhưng chậm; kiểm tra license/version trước khi dùng.

## 3. Kịch bản tài nguyên
| Kịch bản | Mô tả | Hệ quả |
|---|---|---|
| Minimal | máy hiện tại, ~150 CPU-giờ tổng (không còn là ràng buộc nhờ Kaggle) | đủ cho Strategy S với m ≤ 8 qubit, ≤ 10 dataset, 10 seeds; kịch bản γ/β thoải mái |
| Moderate | + 1 máy 16–32 lõi hoặc GPU nhỏ, ~600 CPU-giờ | benchmark ≥ 20 dataset, m ≤ 12 qubit, TabPFN đầy đủ |
| **Hiện tại (V3.2)** | local 4 lõi + 1 tài khoản Kaggle (≈ 20 lõi đồng thời, mỗi phiên ≤ 12 h) ⇒ ≈ 24 lõi | đủ cho Moderate về CPU-giờ (~600 CPU-h trong vài ngày wall-clock); xem critical path `PARALLEL_EXPERIMENT_PLAN.md` §2 |
| Large | cluster / quantum hardware access | thí nghiệm noise-aware trên hardware thật (ngoài phạm vi hiện tại; cần Q-03) |

## 4. Nguyên tắc phân bổ
- Stage I ≤ 25% tổng ngân sách; Stage II ~35%; Stage III ~15%; Stage IV ~25%.
- Không full benchmark trước G3. Screening dùng successive halving.
- Ghi CPU-giờ mỗi experiment vào `experiments/EXPERIMENT_REGISTRY.md`; job qua orchestrator tự ghi vào `experiments/job_registry.jsonl` → `reports/compute_utilization.md`.
- Phân bổ slot song song: ≥ 70% hypothesis ưu tiên cao, ≤ 15% high-risk probes, ≤ 15% baseline/hạ tầng (`PARALLEL_EXPERIMENT_PLAN.md` §1).
- Thiếu tài nguyên → ghi blocker, chuẩn bị code + config + hướng dẫn chạy, phương án thay thế; không báo cáo thí nghiệm là đã xong khi chỉ có code/kế hoạch.
