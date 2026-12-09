# Decision Log

Mỗi quyết định: bối cảnh, phương án cân nhắc, bằng chứng, lựa chọn & lý do, rủi ro, điều kiện xem xét lại, trạng thái.

### D-001 — Làm việc trên branch `claude/stoic-thompson-a47ovf` thay vì `main` (2026-12-09)
- Bối cảnh: Prompt §1 yêu cầu clone vào `main`; môi trường phiên này chỉ cho phép push lên branch phát triển được chỉ định.
- Phương án: (a) push `main` — không được phép; (b) làm trên branch, người dùng merge.
- Chọn (b). Xem lại: khi người dùng duyệt (Q-02). Trạng thái: **blocker ghi nhận**.

### D-002 — Nhập công trình gốc vào `original/` (chỉ đọc), không đặt ở root (2026-12-09)
- Lý do: tách bạch tài sản gốc (truy xuất, license Apache-2.0) với phát triển mới; root dành cho KB. Commit gốc `c49b57f15581905b861d783fbd653cd25b57d366`.
- Gồm cả notebook người dùng cung cấp và `1-82-80.ipynb` + LICENSE khôi phục từ git history (đã bị xoá ở HEAD gốc).

### D-003 — Khôi phục ILPD từ git history repo gốc (2026-12-09)
- sha256 `087742ae…bac3`; khớp đặc tả 583 × 11. UCI ILPD (CC BY 4.0 theo UCI — cần xác minh lại ở P4.1). Không sửa file raw.

### D-004 — Môi trường pinned Python 3.11 (2026-12-09)
- Gốc chạy Python 3.10 trên Kaggle; container có 3.11/3.12/3.13. Chọn 3.11 với đúng version thư viện gốc. Rủi ro R-02. `env/requirements-pinned-py311.txt`.

### D-005 — Chạy audit sơ bộ (E000, E001) trước khi thiết kế chiến lược (2026-12-09)
- Lý do: chiến lược phụ thuộc vào việc kết quả gốc có vững không. Phạm vi giới hạn: kiểm tra dữ liệu, 18 dòng, CI, baseline tham chiếu, cấu trúc mạch. **Không** phát triển mô hình mới.
- Kết quả dẫn tới PF-01..PF-04 (nghiêm trọng). Q-01 gửi người dùng.

### D-006 — Thiết kế 5 chiến lược A–E + tổng hợp S; sensitivity analysis trọng số (2026-12-09)
- Bằng chứng: `docs/strategies/scoring/strategy_scores_results.json`: B và D thay nhau dẫn đầu (Dirichlet: 38.5% vs 35.6%), A ≈ 0%.

### D-007 — Đề xuất chọn Strategy S (2026-12-09) — **CHỜ DUYỆT**
- Lý do: `docs/RESEARCH_STRATEGY_SELECTION.md` §2. Điều kiện xem xét lại: triggers T1–T4.

### D-008 — Mặc định dữ liệu cho các phase sau: **giữ 18 dòng** (chỉ loại duplicate chính xác), nhánh "loại 18 dòng" chỉ để tái lập (2026-12-09) — **đề xuất, chờ Q-01**
- Lý do: không có tiêu chí loại được ghi lại; tập bị loại giàu ca âm khó (PF-03).
