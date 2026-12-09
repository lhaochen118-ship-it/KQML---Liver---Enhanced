# Strategy S′ — Evidence-gated Discovery-to-Method + Parallel Portfolio Execution (V3.2)

> Delta so với `STRATEGY_S_STAGED_SYNTHESIS.md` (đọc S trước). Trục khoa học (RQ\*), cây kết quả α/β/γ, 4 Stage và các gate G1–G4 **giữ nguyên**. S′ chỉ thay đổi *cách thực thi* để tận dụng CPU song song do Agent tự điều phối (Master Prompt V3.2 §2.1, §18).

## 1. Thay đổi so với S
| # | Thay đổi | Lý do (bằng chứng) |
|---|---|---|
| 1 | Mọi lưới thí nghiệm đi qua orchestrator (`scripts/orchestration/`), manifest khai báo `hypotheses`, registry append-only | V3.2 §18.2; resume giữa các khung chat/agent |
| 2 | **Thăm dò Stage II sớm**: T-MECH/T-INT/T-THEORY bắt đầu ngay ở dạng exploratory (synthetic + ILPD + dataset exploratory) song song với phần còn lại của Stage I | critical path của S nằm ở gate tuần tự; thăm dò không chạm dữ liệu confirmatory nên không vi phạm G1/G3 |
| 3 | Multi-fidelity: smoke → pilot (1 seed, ít fold) → screening (5×5 CV) → full (nhiều seed/dataset); successive halving | V3.2 §18.3; tránh spam |
| 4 | Song song hoá phân tích: tối đa 3 agent đồng thời (người dùng cho phép 2026-12-09), mỗi agent một phạm vi file tách biệt | băng thông phân tích là bottleneck mới |
| 5 | Ngân sách slot: ≥ 70% cho thí nghiệm gắn hypothesis ưu tiên cao; ≤ 15% high-risk probes; ≤ 15% baselines/hạ tầng | §7 prompt (phân bổ cho hướng rủi ro cao) |
| 6 | Mỗi kết quả chạy chéo backend phải có kiểm tra tương đương (E901) khi đổi môi trường | Kaggle dùng Python 3.13 ≠ local 3.11 |

## 2. Workflow (song song trong Stage, gate giữa Stage)
```mermaid
flowchart LR
subgraph I[Stage I — Foundation]
P2[P2 re-baseline<br/>orchestrated sweeps]:::par
P3[P3 literature<br/>agent]:::par
P41[P4.1–4.2 datasets<br/>agent]:::par
P45[P4.5 synthetic suite<br/>agent]:::par
P43[P4.3 partition + P4.6 prereg]
P2-->P43
P3-->P43
P41-->P43
P45-->P43
end
subgraph IIe[Stage II exploratory — bắt đầu sớm]
M1[T-MECH M1/M3 probes]:::par
I1[T-INT I1 representability]:::par
TH[T-THEORY Prop-1/Conj-2]
end
P45-->I1
P2-->M1
P43-->G1{{G1}}
G1-->II[Stage II chính thức: P5–P7 loops]
IIe-->II
II-->G2{{G2}}-->III[Stage III P8–P10]-->G3{{G3}}-->IV[Stage IV P11–P13]
classDef par fill:#e8f4ea,stroke:#2b7a3b
```

## 3. Điều kiện dừng/thay đổi
Như S (T1–T4) + T5: nếu số tài khoản Kaggle dùng được (sau xác nhận D-017) < 2 trong hơn 1 tuần dự án ⇒ quay về lập lịch local + 1 tài khoản, giảm quy mô Stage IV (ít dataset/seed hơn), ghi Decision Log.

## 4. Ưu/nhược
Ưu: rút ngắn critical path Stage I–II; giữ kỷ luật gate. Nhược: overhead hạ tầng; rủi ro spam (biện pháp ở `../RESEARCH_STRATEGY_REVIEW.md` §S′); phụ thuộc nền tảng ngoài.
