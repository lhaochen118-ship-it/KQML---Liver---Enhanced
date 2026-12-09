# E020 — P4.1 dataset acquisition + automated audit

- Dữ liệu: `data/external/uci_<id>_<name>/{data.csv,meta.json}` tải 2026-12-09 từ `https://archive.ics.uci.edu/static/public/<id>/data.csv` và API metadata `https://archive.ics.uci.edu/api/dataset?id=<id>`.
- Chạy: `.venv/bin/python experiments/E020_dataset_audit/audit.py` → `results.json` (sha256, n, d, nhãn, missing, trùng, LR AUROC 5×2 headroom probe, so sánh ILPD chính thức vs `data/raw`).
- CPU: < 0.01 giờ. Seed CV 2026.
- Kết quả chính: xem `datasets/DATASET_REGISTRY.md` mục P4.1. ILPD trong repo trùng từng ô với file UCI chính thức.
