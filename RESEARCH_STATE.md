# RESEARCH STATE — nguồn chính thức về trạng thái mới nhất

| | |
|---|---|
| Cập nhật | 2026-12-09 |
| Master Prompt | V3.1 |
| Research Master Plan | v0.1 — **ĐỀ XUẤT, chờ duyệt** |
| Chiến lược | S (đề xuất) — chờ duyệt |
| Phase hiện tại | **Nhiệm vụ đầu tiên (mục 19) — hoàn thành; dừng tại điểm phê duyệt** |
| Phase status | P0 ✅ · P1 ◐ (audit sơ bộ) · P2–P13 ⏸ chưa bắt đầu |
| Branch | `claude/stoic-thompson-a47ovf` (không có quyền push `main` — D-001) |
| Repo gốc | `nhatlong113/KQML-Liver` @ `c49b57f15581905b861d783fbd653cd25b57d366` |

## Đã hoàn thành
- Import công trình gốc (`original/`), khôi phục ILPD + notebook + LICENSE từ git history, checksum.
- Môi trường pinned Python 3.11 (torch 2.9.1+cpu, pykan 0.2.8, pennylane 0.42.3, sklearn 1.7.1) cài và import OK.
- Audit sơ bộ + 2 thí nghiệm kiểm tra (E000, E001) → PF-01..PF-08, F-001..F-004.
- 5 chiến lược (A–E) + so sánh 24 tiêu chí + sensitivity + adversarial review + tổng hợp S.
- Research Master Plan + 13 tài liệu quy trình + registries seed.

## Phát hiện quan trọng nhất (chi tiết: `reports/PRELIMINARY_AUDIT.md`)
1. PQC thực thi là **1 qubit, không entanglement**; tương đương trig-poly bậc 14 của scalar KAN output (F-001).
2. **18 dòng bị loại thủ công**, 15/18 là ca âm, phần lớn là ca khó; không báo cáo trong paper (F-002).
3. Trên cùng test split: **LR AUC 0.815 > KQML-Liver 0.700**; specificity gốc 0.33; recall 100% là artifact ngưỡng (F-003).
4. Trần ILPD ≈ AUROC 0.75–0.76 dưới CV (F-004).

## Đang chờ / blockers
| ID | Câu hỏi cho người dùng | Ảnh hưởng |
|---|---|---|
| Q-01 | 18 dòng trong `drop_idx` được chọn theo tiêu chí nào? Có tài liệu lỗi dữ liệu không? Đồng ý mặc định **giữ** chúng (D-008)? | G1-U1; mọi baseline |
| Q-02 | Có muốn merge branch này vào `main` (tôi không có quyền push `main`)? | Prompt §1 |
| Q-03 | Có truy cập quantum hardware/cloud không, hay chỉ simulator? | phạm vi P6/P11 |
| Q-04 | Ưu tiên venue: ML/QML method, XAI, hay biomedical informatics? | P13, định vị contribution |
| Q-05 | Quan hệ với paper ACIVS 2026 đang review: được phép công bố số tái đánh giá/negative về bản gốc? Có cấu hình 2–3 qubit nào khác đã chạy? | R-11, P2.1, P13.4 |
| Q-06 | Duyệt Strategy S + Research Master Plan v0.1 (hoặc yêu cầu điều chỉnh)? | mọi Phase |

## Hypotheses đang mở
H-S01..H-S08 — tất cả *chưa kiểm chứng* (`hypotheses/HYPOTHESIS_REGISTRY.md`).

## Phương pháp tốt nhất hiện tại
Chưa có phương pháp mới. Baseline tham chiếu mạnh nhất đã đo: logistic regression (class-balanced) — CV AUROC 0.750 (ILPD dedup-only).

## Next actions (sau khi duyệt) — chi tiết `docs/RESEARCH_MASTER_PLAN.md` §5
1. P2.1 exact reproduction (`src/kqml_original/`, `configs/original.yaml`, E010).
2. ∥ P3.1–P3.4: xác minh literature seed; novelty check Prop-1/Conj-2/RQ\*.
3. P2.3(b) dequantization 1-qubit (H-S01, E012).
4. P2.2 sensitivity (cả hai nhánh dữ liệu) sau Q-01.
Không làm lại: E000, E001 (trừ khi đổi env/dữ liệu).
