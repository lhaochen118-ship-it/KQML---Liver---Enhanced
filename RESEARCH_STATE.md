# RESEARCH STATE — nguồn chính thức về trạng thái mới nhất

| | |
|---|---|
| Cập nhật | 2026-12-10 (phiên V3.2) |
| Master Prompt | **V3.2** (D-014; V3.1 ở `handoff/history/`) |
| Research Master Plan | **v0.2** (v0.1 duyệt D-009; v0.2 = overlay V3.2 thực thi tự chủ + song song) |
| Chiến lược | **S′ = S + parallel portfolio execution** (`docs/strategies/STRATEGY_S_PRIME_PARALLEL.md`) |
| Phase hiện tại | **G2 đạt — β (D-034); P8 vòng 1 xong: không ứng viên qua (E050, F-015, D-035) → chờ quyết định vòng 2 / γ. Phiên DỪNG theo yêu cầu người dùng; chuyển giao: `handoff/README_CHUYEN_GIAO.md`, `handoff/PHU_LUC_DAY_DU.md`, `handoff/PROMPT_TIEP_TUC.md`** |
| Phase status | P0 ✅ · P1 ◐ · P2 ✅ (E010–E013; `reports/BASELINE_VERIFICATION_REPORT.md`; drop18 chính theo D-024) · P3 ✅ phần lõi (P3.1–P3.4, Q-07; 12 deep reads) · T-THEORY ◐ (chứng minh F-009 + Conj-2 nhiều lớp đã viết; review độc lập + novelty L-035/2604.04292 đang chạy, D-022) · P4 ✅ (P4.1–4.3: 14 dataset, E020, phân vùng D-026; P4.4/P4.6: `docs/PREREGISTRATION.md` v1.0 đóng băng; P4.5 E021) · **G1 ✅** (`reports/G1_GATE_REVIEW.md`) · E040/E041/E043 ✅ (F-011) · E042 ✅ · T-THEORY review ✅ · P5 vòng 1 ✅ · P6–P7 ✅ (E040–E047) · **G2 ✅ β** · P8 vòng 1 ✅ (không ứng viên qua, D-035) · P8 vòng 2 / γ ⏸ · P9–P13 ⏸ |
| Branch | `claude/happy-thompson-819fjn` |
| Repo gốc | `nhatlong113/KQML-Liver` @ `c49b57f15581905b861d783fbd653cd25b57d366` |
| Compute | local 4 lõi + Kaggle CPU (16 tài khoản, D-023; không còn job chạy); trạng thái job: `orch.py status`; `reports/compute_utilization.md` |

## Đã hoàn thành
- P0, audit sơ bộ (E000, E001), 5 chiến lược + S, Master Plan v0.1 (D-009), quyết định D-010..D-013.
- P2.1: `src/kqml/`, **E010 tái lập chính xác** (F-005), PF-09 (F-006).
- **V3.2 adoption** (D-014): prompt diff; so sánh lại chiến lược với tiêu chí song song → S′; Master Plan v0.2; `docs/KAGGLE_EXECUTION_PLAN.md`, `docs/PARALLEL_EXPERIMENT_PLAN.md`.
- **Orchestrator** (`scripts/orchestration/`, D-015): smoke local (E900) + Kaggle ✅; **E901**: Kaggle py3.13 ≡ local py3.11 (AUROC trùng 1e-6) (D-016).
- P3.1 xác minh 28 seed (30 đúng, 3 sửa, 0 không tồn tại) + 68 công trình mới (L-029..L-096); P3.4 novelty (F-008); **Q-07 trả lời** (F-007).

## Phát hiện quan trọng nhất
1. PQC thực thi là 1 qubit, tương đương trig-poly bậc 14 (F-001) — kết quả toán học đã biết (F-008).
2. 18 dòng bị loại giàu ca âm khó (F-002); **nguồn của tiêu chí là loại dòng dựa trên lỗi phân loại trên test set** của một paper khác, KQML áp dụng trước split (F-007).
3. LR vượt KQML-Liver trên cùng split (F-003); trần ILPD ≈ AUROC 0.75–0.76 (F-004).
4. Class weighting ENS gần như không hoạt động (F-006).
5. Link 1 qubit = cos φ·E + sin φ·O (E chẵn, O lẻ), ~14 bậc tự do (F-009, E031).
6. Conj-2: 0 vi phạm chiều cần; algebraic light-cone giải thích 2270/2280 mạch (E030). RQ\* tách RQ\*-1q / RQ\*-mq (D-020).
7. CV 5×5: PQC thay/bỏ được không mất AUROC; KQML kém LR −0.06…−0.17 AUROC (F-010).
8. Novelty: RQ\* đã biết một phần; khoảng trống còn lại hẹp hơn (tương tác trong hybrid KAN vs surrogate cổ điển khớp cấu trúc; topology từ đồ thị tương tác của target) (F-008).
9. E040/E041/E043 (thăm dò): topology khớp giúp PQC, nhưng mô hình cổ điển cùng cấu trúc (EBM cùng cặp; Fourier twin cùng (hyper)cạnh) ≥ PQC ở mọi family bậc 2 và 3 — ngoại lệ parity3 là confound bậc (F-011, D-031).
11. E045 (X-4, topology học trên train, n-sweep): 0/21 ô có lợi thế PQC theo quy tắc khai báo trước; PQC < bar cổ điển tốt nhất ở 21/21 ô (F-012).
12. E046/E047: twin trên reachable support thu hẹp ngoại lệ parity3; Fourier wall bị twin CP low-rank đóng lại (F-013).
13. E044 (dữ liệu thật, 5 dataset, n-sweep): PQC 1 qubit ≈ FourierLink (0/60 khác biệt, TOST ±0.02 thiếu power); KAN-only tốt nhất 20/20 ô (F-014) ⇒ **G2 = β** (D-034).
10. Review lý thuyết: không lỗi toán; cần nêu giả định độ đo đều + W₀; F9.4 proved (computer-assisted); Conj T\* cần người đọc thứ hai (D-031).
14. E050 (P8 vòng 1): LCAM/AFLR không qua sàng lọc; LR mạnh nhất 3/4 dataset development (F-015, D-035).
15. E014 (chạy trên nhánh `main`, phiên song song): overfit epoch cuối do link tuần hoàn, không theo bậc tần số (F-016). Nhánh `main` phân kỳ với nhánh này — `handoff/PHU_LUC_DAY_DU.md` mục O.

## Đang chờ / blockers
| ID | Câu hỏi cho người dùng | Ảnh hưởng |
|---|---|---|
| Q-02 | Merge branch vào `main`? (nhánh cũ đã merge sớm `94e3b5b`; `main` sau đó phân kỳ — `handoff/PHU_LUC_DAY_DU.md` mục O) | Prompt §1 |

## Hypotheses đang mở
H-S01, H-S02 hỗ trợ (F-010, F-014; H-S01 chưa TOST ±0.02 hình thức); H-S06 hỗ trợ sơ bộ (E020); H-S05 dạng mạnh không được hỗ trợ (F-011..F-013); H-P01 không kết luận, H-P02 không kích hoạt, H-P03 chưa xác nhận, H-P13 hỗ trợ; P8 vòng 1: LCAM/AFLR không qua (F-015); còn lại chưa kiểm chứng (`hypotheses/HYPOTHESIS_REGISTRY.md`).

## Phương pháp tốt nhất hiện tại
Chưa có phương pháp mới qua sàng lọc (P8 vòng 1: LCAM/AFLR không qua, F-015). Baseline tham chiếu ILPD drop18 (E013, nested 5×5): SVM-RBF 0.775, EBM 0.768, LR 0.764 vs KQML 0.708 (best_val) / 0.623 (last); E050 (n full): LR 0.767, EBM 0.762, AFLR 0.755, LCAM 0.747. Development: LR mạnh nhất DS-17/18/19, EBM DS-08 (F-015). (Số cũ 0.750 = LR CV giữ 18 dòng, E000.)

Đã trả lời: Q-10 (→ D-028/D-029: chỉ dataset uy tín; 8 dataset loại; thêm GBSG2 (confirmatory), Colon, FLChain, Heart Hungarian (development)), Q-01 (→ D-010), Q-03..Q-06, Q-07 (→ F-007), Q-08 (→ D-024: drop18 chính, giảm tái lập), Q-09 (→ D-023: 16 tài khoản Kaggle).

## Next actions (chi tiết: `handoff/README_CHUYEN_GIAO.md` §8)
Trạng thái khi dừng (2026-12-10): **không còn job nào chạy**; E050 xong và đã tổng hợp; G2 = β (D-034); P8 vòng 1 = không ứng viên nào qua (D-035). Phiên mới làm theo thứ tự:

1. **Quyết định P8 vòng 2 hay γ** (D-035 để mở, khuyến nghị của agent bên dưới). Quy tắc §5.5: vòng 2 tối đa một lần và phải có lý do khoa học rõ, khai báo trước trong `methods/P8_METHOD_PORTFOLIO.md` (§7 mới) **trước khi** chạy.
   - Khuyến nghị: **chuyển γ, kèm một vòng 2 nhỏ chỉ khi có giả thuyết cụ thể**. Lý do: dữ liệu development gần cộng tính (F-015) nên vòng 2 khó tạo lợi thế AUROC; trên synthetic EBM thắng cả hai ứng viên ở n ≥ 400.
   - Nếu làm vòng 2, ứng viên hợp lý nhất (đã suy luận, chưa chạy): (i) **LCAM-bag** — LCAM + outer bagging/boosting cặp kiểu EBM (để tách hiệu ứng "Fourier vs bin" khỏi "bagging/boosting"); (ii) **LCAM bậc 3** — triangle bắt buộc từ FAST/H-statistic, nhắm parity3 (chỗ duy nhất LCAM > EBM, 0.548 vs 0.505 ở n=1600) — so với HGB (0.939) để trung thực; (iii) hiệu chuẩn: LCAM không class-balanced (tách lợi thế Brier khỏi hiệu ứng cân bằng lớp). Baseline mạnh nhất phải gồm EBM **và** LR không cân bằng lớp.
2. **Nếu γ**: viết lại contribution theo γ (benchmark + audit KQML-Liver + negative result + lý thuyết reachable-term). Tài liệu nền: `reports/G2_GATE_REVIEW.md` §γ, F-007, F-009, F-010, F-011..F-015, Thm T/T\*/C (`theory/`). Cập nhật Master Plan P8–P13 cho γ; ghi D-036.
3. **P9 (cả β/γ)**: (a) TOST δ_S ô parity3 learned n=400 với seed exploratory 10–19 (chứng nhận twin chặt); (b) đóng hình thức RQ\*-1q: thêm outer fold (≥ 50) hoặc khai báo margin rộng hơn — chỉ nếu cần cho paper.
4. **G3 / confirmatory** (DS-04, DS-14, DS-16, synthetic 1000–1019) vẫn **khoá** — chỉ mở sau khi khoá phương pháp + protocol cuối (P10). Không chạm trước.
5. Lý thuyết: novelty mức Pauli-path đã kiểm một phần (`literature/NOVELTY_CHECK_THEORY_2026-12-09.md`: L-035, L-036, L-097, L-098); còn mở: companion paper của L-036, các bài trích dẫn L-036, Strobl et al., Angrisani/Rudolph `[UNVERIFIED]`; kiểm mạch ngoại lệ reflection c₀ ≡ 0 của L-036 có vi phạm A1–A6 không (§13, phụ lục D.3).
6. Vận hành: nạp lại token Kaggle (người dùng cung cấp lại; chỉ vào `/root/.config/kqml/kaggle_tokens.env`, chmod 600), `orch.py status` để xác nhận không còn job; giới hạn background ~2h ⇒ chạy orch với `--max-hours 1.9` rồi chạy lại `orch.py run` để thu.
7. Q-02 (merge vào `main`) vẫn chờ người dùng — đọc phụ lục mục O trước (nhánh `main` phân kỳ, trùng ID khác nghĩa). Quan hệ với paper ACIVS (Q-05/R-11) cần hỏi người dùng trước P13.

Không làm lại: E000, E001, E010, E901, E030, E031, E040–E047, E050. Không chạy thêm keep18 (D-024). Vùng confirmatory khoá tới G3.
