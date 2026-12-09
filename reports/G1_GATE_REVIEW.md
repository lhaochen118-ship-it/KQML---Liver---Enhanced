# G1 — Foundation Gate review (2026-12-09)

Tiêu chí: `docs/RESEARCH_DECISION_GATES.md` §G1. Người đánh giá: phiên chính (agent), Skeptic pass ở cuối. Quyết định ghi D-027.

| ID | Tiêu chí | Bằng chứng | Kết quả |
|---|---|---|---|
| F1 | Reproduction | E010 tái lập **chính xác** confusion matrix của bản gốc (F-005); sai lệch hiệu năng được giải thích: 18 dòng loại dựa trên lỗi phân loại test set (F-007), ngưỡng/protocol (F-003, F-010) | ✅ |
| F2 | Corrected baselines + CI | ILPD: `reports/BASELINE_VERIFICATION_REPORT.md` (5×5 CV, CI corrected, drop18/keep18); 14 dataset y sinh: E020 (LR/EBM/HGB, CI 95% Nadeau–Bengio) | ✅ |
| F3 | Protocol frozen | `docs/PREREGISTRATION.md` v1.0 (primary AUROC khoá; margin; Holm; partition; B1–B12); SHA-256 trong D-027 | ✅ |
| F4 | Synthetic suite | `benchmarks/synthetic` 13 family, 80/80 unit test; E021 oracle recall 1.00 (D-021). Giới hạn đã ghi: F4 chứng minh pipeline đúng, không chứng minh learnability | ✅ |
| N1 | Novelty | RQ\* "partially known với khoảng trống rõ" (F-008): surrogate cổ điển khớp cấu trúc cho tương tác trong hybrid KAN–PQC; topology từ đồ thị tương tác của target. Lý thuyết: Thm C / Prop P2 novel-as-far-as-searched (D-025), đang chờ review adversarial (D-022) | ✅ (điều kiện: claim lý thuyết chỉ dùng sau review) |
| U1 | Q-01 (18 dòng) | D-010 → D-024: drop18 chính, keep-all một sensitivity ở kết quả chính cuối, công bố F-007 | ✅ |

## Trigger
- **T2 kích hoạt**: không dataset y sinh nào có tín hiệu tương tác rõ (E020: chỉ DS-15 có ΔEBM pair > 0, nghi artifact cộng tuyến; H-S06 hỗ trợ sơ bộ). Theo `RESEARCH_STRATEGY_SELECTION.md` T2: hạ trọng số T-INT trên dữ liệu thực; T-INT chạy chủ yếu trên synthetic có ground truth; dữ liệu gan là case study.
- **T1 không kích hoạt** (N1 đạt).

## Bằng chứng Stage II sớm (thăm dò, không phải tiêu chí G1 nhưng ảnh hưởng phân bổ)
- E040 (T-INT I2 pilot, 70 unit): topology khớp giúp PQC rất rõ so với không khớp/none/all2all, nhưng **EBM cùng tập cặp ≥ PQC** trên mọi family pairwise; PQC không entangle ≈ EBM additive. Parity3: PQC > EBM nhưng confound bậc tương tác → E041 (đối chứng cổ điển bậc ≥ 3) đang chạy.
- RQ\*-1q gần như đóng (F-010, F-009): đóng góp tiềm năng nằm ở β (tương đương có điều kiện + lý thuyết reachable-term) hoặc γ (audit/negative result có giá trị).

## Skeptic
- "G1 đạt quá dễ?" — F2/F4 đạt về *hạ tầng*, không nói gì về khả năng có kết quả dương; prior của α thấp (H-S05 âm). Điều này đã phản ánh trong phân bổ ngân sách bên dưới.
- "Contamination confirmatory": E020 đã thấy AUROC baseline trên 3 dataset confirmatory → công bố, và claim confirmatory giới hạn vào so sánh pre-register (PREREGISTRATION §0).
- "Margin δ_R = 0.02 nới so với đề xuất 0.01": được khoá **trước** khi chạy phương pháp mới trên development/confirmatory, có lý do power; không thay đổi sau khi thấy kết quả.

## Quyết định
**Continue → Stage II (P5–P7)** với điều chỉnh T2:
1. T-INT tập trung synthetic (I1 representability ✅ E030; I2 learnability: E040/E041 → n-sweep + topology học từ dữ liệu trong inner CV, không oracle); I4 dữ liệu thực chỉ là case study (DS-15 exploratory, development).
2. T-THEORY: hoàn tất review adversarial; reachable-term audit (B7) thành công cụ thiết kế topology.
3. T-MECH: FourierLink ràng buộc parity (B1) vs PQC 1 qubit theo n-sweep (H-S01, B8) trên development.
4. Định vị kịch bản sớm: ưu tiên chuẩn bị bằng chứng cho β/γ (equivalence chặt + lý thuyết), giữ thiết kế α trung thực (không oracle).
Điều kiện xem xét lại: nếu E041 cho thấy PQC matched vượt mọi đối chứng cổ điển cùng bậc trên parity3 → mở rộng nhánh α cho tương tác bậc cao (hyperedge).
