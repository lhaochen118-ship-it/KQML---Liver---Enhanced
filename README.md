# KQML-Liver-Enhanced

Môi trường nghiên cứu độc lập kế thừa **KQML-Liver** (Nguyen, Dinh, Pham — *Interpretable Hybrid Quantum Machine Learning with Kolmogorov–Arnold Networks for Liver Disease Classification*, ACIVS 2026, under review; repo gốc `github.com/nhatlong113/KQML-Liver`, Apache-2.0).
Mục tiêu: một quy trình nghiên cứu hoàn chỉnh hướng tới contribution khoa học đủ mạnh cho tạp chí Q1 — không chỉ cải thiện accuracy.

**Trạng thái (2026-12-09):** nhiệm vụ đầu tiên hoàn thành — audit sơ bộ, 5 chiến lược + so sánh, Research Master Plan v0.1 **đang chờ duyệt**. Xem `RESEARCH_STATE.md`.

## Bắt đầu đọc từ đâu
| Mục đích | File |
|---|---|
| Trạng thái mới nhất, câu hỏi chờ trả lời | `RESEARCH_STATE.md` |
| Kế hoạch đầy đủ | `docs/RESEARCH_MASTER_PLAN.md` |
| Phát hiện audit sơ bộ | `reports/PRELIMINARY_AUDIT.md` |
| Chiến lược & lý do chọn | `docs/RESEARCH_STRATEGY_COMPARISON.md`, `docs/RESEARCH_STRATEGY_REVIEW.md`, `docs/RESEARCH_STRATEGY_SELECTION.md`, `docs/strategies/` |
| Quy tắc cho agent | `AGENTS.md` |

## Cấu trúc
```
original/            công trình gốc (chỉ đọc): README, paper PDF, assets, notebooks, LICENSE
data/raw/            ILPD (khôi phục từ git history repo gốc, có checksum)
env/                 requirements pinned (Python 3.11)
docs/                master plan, roadmap, workflow, quality, gates, resources, risks, KM, handoff, decision log, strategies/
reports/             báo cáo phase (khởi tạo, audit sơ bộ)
experiments/         E000 (audit dữ liệu/baseline), E001 (cấu trúc mạch lượng tử) + registry
literature/ research_questions/ research_gaps/ ideas/ hypotheses/ theory/
datasets/ methods/ findings/ negative_results/ claims/
handoff/             Master Prompt V3.1 gốc
```
Các thư mục `src/ configs/ results/ benchmarks/ reviewers/ paper/` sẽ được tạo khi có nội dung thật (P2+).

## Câu hỏi trung tâm (đề xuất)
Trong hybrid KAN–PQC cho dữ liệu dạng bảng ít mẫu, module lượng tử đóng góp lớp hàm/inductive bias nào — nhất là cho tương tác giữa thuộc tính — mà cổ điển cùng ngân sách không tái tạo được; và có thể thiết kế mạch từ cấu trúc tương tác để tạo lợi ích đo được hay không?

## License & attribution
Mã/tài liệu gốc trong `original/` thuộc tác giả KQML-Liver (Apache-2.0, `original/LICENSE_from_git_history_Apache-2.0`). ILPD: UCI Machine Learning Repository (Ramana, Prasad, Babu, 2011).
