# E000 — Preliminary audit (dữ liệu, 18 dòng bị loại, CI, baseline tham chiếu)

- Phase: P1 (sơ bộ, trước phê duyệt). Liên quan: PF-03, PF-04, H-S02, F-002..F-004.
- Câu hỏi: (1) đặc tính dataset; (2) 18 dòng bị loại thủ công có gì đặc biệt; (3) độ bất định của metric gốc; (4) baseline đơn giản trên cùng split và dưới repeated CV.
- **Không** phải Phase 2 reproduction (không chạy KAN/PQC).
- Chạy: `python experiments/E000_preliminary_audit/preliminary_audit.py`
- Kết quả chính: `results.json` (env pinned: Python 3.11.18, sklearn 1.7.1). Đối chiếu: `results_py313_sklearn1.9.1.json` — LR và các mục 1–3 trùng khớp; RF khác nhẹ do khác version.
- Seeds: CV OOF 5×20 `random_state=0`; split gốc `random_state=42`; repeated CV 5×10 seeds 0–9.
- CPU: < 5 phút.
- Giới hạn: baseline chưa tuning, chưa nested CV; OOF "độ khó" dựa trên một mô hình (LR) — P2 sẽ kiểm tra với nhiều mô hình.
