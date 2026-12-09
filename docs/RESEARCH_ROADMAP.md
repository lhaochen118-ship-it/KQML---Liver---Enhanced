# Research Roadmap

Đơn vị thời gian: **session** = một phiên làm việc của agent (một khung chat, ~vài giờ compute + phân tích). Ước lượng có sai số lớn; cập nhật tại mỗi gate.

| Stage | Phase | Sessions (ước lượng) | Milestone / Gate | Ngân sách CPU-giờ |
|---|---|---|---|---|
| I Foundation | P0 ✅, P1 ◐ | 1 (xong) + 1 | Audit report đầy đủ | < 2 |
| | P2 ∥ P3 | 3–5 | Baseline Verification Report; Prior-art Matrix + novelty verdicts | 15–40 |
| | P4 | 2–3 | Dataset Registry, Protocol frozen, Synthetic suite | 5–15 |
| | **G1** | — | Foundation gate | — |
| II Discovery | P5 | 1–2 | Hypothesis Registry v1 | < 2 |
| | P6 (T-MECH, T-INT, T-THEORY) | 3–5 | Mechanism probing reports, theory notes | 30–80 |
| | P7 iterations | 3–8 | Findings, negative results | 20–60 |
| | **G2** | — | Scenario α/β/γ | — |
| III Method | P8 | 2–4 | ≤ 3 methods qua screening | 20–50 |
| | P9, P10 | 2–3 | Final method + protocol lock | 10–20 |
| | **G3** | — | Method lock | — |
| IV Confirm & publish | P11 | 2–4 | Final benchmark | 40–120 |
| | P12 | 1–2 | Claim–Evidence Matrix, reviewer reports | < 5 |
| | P13 | 3–5 | Manuscript + submission package | < 5 |
| | **G4** | — | Submission ready | — |
| **Tổng** | | **~25–45 sessions** | | **~140–400** (γ: thấp hơn ~40%) |

```mermaid
gantt
dateFormat X
axisFormat %s
section Stage I
P1 audit      :p1, 0, 1
P2 repro      :p2, 1, 5
P3 literature :p3, 1, 5
P4 datasets   :p4, 4, 7
G1            :milestone, 7, 0
section Stage II
P5            :p5, 7, 9
P6 probing    :p6, 8, 13
P7 loops      :p7, 11, 19
G2            :milestone, 19, 0
section Stage III
P8            :p8, 19, 23
P9-P10        :p9, 22, 25
G3            :milestone, 25, 0
section Stage IV
P11           :p11, 25, 29
P12           :p12, 29, 31
P13           :p13, 28, 34
G4            :milestone, 34, 0
```
(Trục = số session tích luỹ, chỉ minh hoạ thứ tự/chồng lấn.)

Điểm báo cáo người dùng bắt buộc: G1, G2 (đặc biệt nếu kịch bản β/γ), G3, G4, và mọi thay đổi lớn về mục tiêu/ngân sách.
