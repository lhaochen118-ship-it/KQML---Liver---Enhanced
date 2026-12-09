# Parallel Experiment Plan (V3.2 §18.3–18.4, §19)

> Phiên bản v0.1 — 2026-12-09. Nguồn sự thật cho job cụ thể: `configs/experiment_manifest.yaml` (khai báo) + `experiments/job_registry.jsonl` (sự kiện). Tài liệu này giải thích *thứ tự, mức song song, critical path và quy tắc chọn*.
> Ký hiệu số liệu: **[đo]** = đo được trong dự án; **[ước]** = ước lượng, sẽ cập nhật.

## 1. Nguyên tắc
1. **Gate không song song hoá**: G1→P5 (confirmatory), G2→P8, G3→P11 vẫn tuần tự. Song song chỉ *trong* Stage hoặc ở dạng thăm dò exploratory (không chạm dữ liệu dev/confirmatory).
2. **Multi-fidelity**: smoke (1 unit, vài giây) → pilot (1 seed × 5 fold) → screening (5×5 repeated CV) → full (nhiều seed/dataset). Một cấu hình chỉ lên fidelity tiếp theo nếu qua tiêu chí ghi trong manifest (`hypotheses`, `decision_rule`); successive halving cho lưới lớn.
3. **Mỗi job gắn hypothesis/decision** (trường `hypotheses` trong manifest). Không có job "chạy cho đủ slot".
4. **Phân bổ slot**: ≥ 70% cho experiment gắn hypothesis ưu tiên cao (H-S01, H-S02, PF-09, interaction H-xx); ≤ 15% high-risk probes; ≤ 15% baseline/hạ tầng.
5. **Không dùng test/confirmatory để chọn**: orchestrator không biết partition; ràng buộc nằm ở manifest review (mỗi experiment confirmatory phải tham chiếu commit protocol đã khoá ở G3).
6. **Tái lập chéo backend**: đổi môi trường (Python/torch) ⇒ chạy lại một shard tham chiếu (mẫu: E901) trước khi trộn kết quả.

## 2. DAG & critical path
```mermaid
flowchart LR
W0[Wave 0 hạ tầng<br/>E900 smoke ✅ · E901 cross-backend ✅]-->W1
subgraph W1[Wave 1 — Stage I, song song]
A[E011 sensitivity C00–C04<br/>local]:::c
B[E012 ablation 2-branch/1-branch<br/>50 jobs local+Kaggle]:::c
C[E013 strong baselines<br/>local 2 workers]:::c
D[P3 literature agent]:::a
E[P4.1–4.2 dataset agent · E020]:::a
F[P4.5 synthetic agent · E021]:::a
end
A & B & C-->R[P2.5 Baseline Verification Report]
R & D & E & F-->P[P4.3 partition · P4.4 protocol · P4.6 prereg]-->G1{{G1}}
subgraph W2[Wave 2 — thăm dò Stage II trước G1, exploratory]
M1[T-MECH M1 dequantization mở rộng]:::c
I1[T-INT I1 representability trên synthetic]:::c
TH[T-THEORY Prop-1/Conj-2]:::a
end
B-->M1
F-->I1
G1-->W3[Wave 3 — P5–P7 vòng lặp discovery<br/>dev datasets]-->G2{{G2}}-->W4[Wave 4 — P8 screening α/β<br/>successive halving]-->G3{{G3}}-->W5[Wave 5 — P11 confirmatory<br/>nhiều dataset × method × seed]-->W6[P12 claims · P13 paper]
classDef c fill:#e8f0fb,stroke:#2a5fa8
classDef a fill:#e8f4ea,stroke:#2b7a3b
```
(xanh dương = compute-bound qua orchestrator; xanh lá = analysis-bound, agent.)

**Critical path (ước, sau khi có orchestrator):**
| Đoạn | Bản chất | Thời gian tuần tự (1 container, 4 core) | Song song (local + 1 tài khoản Kaggle ≈ 5 session × 4 core) | Ghi chú |
|---|---|---|---|---|
| Wave 1 compute (E011+E012+E013) | compute | ≈ 3–4 h [ước từ log E011/E013] | ≈ 1–1.5 h | E012: 50 job; **[đo]** job local ≈ 130 s (2 slot, E013 chiếm 2 core), Kaggle compute ≈ 95–110 s + overhead submit→collect ≈ 2 phút |
| Wave 1 analysis (P3, P4 agents) | analysis | 3 lượt agent nối tiếp | 1 lượt (3 agent song song, D-018) | analysis trở thành nút thắt chính của Stage I |
| P2.5 + P4.3/4.6 → G1 | analysis | — | — | tuần tự bắt buộc |
| Wave 3 (P5–P7) | analysis + compute nhỏ (ILPD/synthetic) | chi phối bởi số vòng lặp | compute không phải nút thắt | |
| Wave 4 (P8 screening) | compute | [ước] 20–80 CPU-h | ÷ ~6 | successive halving giảm 3–5× |
| Wave 5 (P11 confirmatory) | compute | [ước] 200–1300 CPU-h (≈ 8 dataset × 8 method × 25 outer fold × inner tuning) | local+1 acc ≈ 24 core ⇒ 8–55 h wall | nút thắt compute lớn nhất; nếu thêm tài khoản hợp lệ (D-017) sẽ giảm tuyến tính tới giới hạn quota |

Kết luận: ở Stage I–II nút thắt là **phân tích** (giải bằng ≤ 3 agent song song); ở Stage III–IV nút thắt là **compute** (giải bằng orchestrator + pool tài khoản hợp lệ). Không cần GPU.

## 3. Waves hiện tại (trạng thái 2026-12-09)
| Wave | Experiment / job group | Backend | Trạng thái | Hypothesis / decision |
|---|---|---|---|---|
| 0 | E900 SMOKE (local), SMOKE_KAGGLE | local, kaggle | ✅ | hạ tầng §19.4 |
| 0 | E901 cross-backend (C00 shard 0/5) | kaggle | ✅ AUROC trùng tới 1e-6 | cho phép trộn backend (D-016) |
| 1 | E011_C00_resume | local | ✅ | PF-01..PF-05 (sensitivity) |
| 1 | E012_2branch (10 job), E012_1branch (40 job) | auto | ◐ | H-S01 (C01 dequantization), H-S02, PF-09 |
| 1 | E013 strong baselines (450 dòng mục tiêu) | local ngoài orchestrator (bắt đầu trước V3.2) | ◐ | baseline ceiling |
| 1 | E020 interaction screening | agent | ◐ | P4.2 |
| 1 | E021 synthetic oracle | agent | ◐ | F4 (G1) |
| 2 | T-MECH M1/M3, T-INT I1 | auto | ☐ (manifest sau Wave 1) | H-S01/H-S02, I-xx |

## 4. Failure recovery & resume
- Mọi sự kiện ghi `experiments/job_registry.jsonl` (append-only, commit vào repo) ⇒ `orch.py status` dựng lại trạng thái ở bất kỳ phiên/agent nào.
- Lỗi phân lớp: `api`, `quota`, `lost`, `dependency`, `infra` ⇒ retry tự động (tối đa `max_attempts`); `code`/`oom`/`timeout` ⇒ dừng, chờ sửa rồi `orch.py retry <job>`.
- Kết quả là shard JSONL (mỗi dòng một fold) ⇒ merge kiểu union không xung đột; job dở dang chạy lại không làm hỏng kết quả.
- Đã gặp & xử lý: jax/pennylane trên Kaggle (D-016), `mkdir(parents=True)` (E901 a1).

## 5. Chống spam (V3.2 §18.3)
- Mỗi experiment mới vào manifest phải có `hypotheses` + `est_min_per_unit` + `decision_rule`; agent duyệt lại ở `RESEARCH_STRATEGY_REVIEW.md` §S′ khi > 100 job.
- Báo cáo `reports/compute_utilization.md` phân loại CPU-giờ theo hypothesis; nếu > 30% CPU-giờ không dẫn tới cập nhật finding/hypothesis nào ⇒ ghi Decision Log và cắt lưới.
