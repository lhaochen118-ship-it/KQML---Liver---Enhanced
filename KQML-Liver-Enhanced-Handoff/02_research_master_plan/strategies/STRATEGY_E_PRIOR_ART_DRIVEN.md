# 23. Prior-Art-Driven Scientific Breakthrough Search

## 23.1. Chiến lược mới — bổ sung bắt buộc khi tìm kiếm breakthrough
Sau các vòng khám phá độc lập, đặc biệt khi candidate liên tục không vượt decision gate, ưu tiên xuất phát từ công trình AI hàng đầu gần đây thay vì nghĩ ra phương pháp trước rồi mới tìm literature xác nhận. Đây là một chiến lược thích ứng bổ sung cho mục 7, Phase 3/5/6/7/8/9/10 và mục 19.6, không thay thế các chiến lược A/B/C/D hay giới hạn quyền tự chủ. Kết hợp radical pivot với tái sử dụng discovery, benchmark, lý thuyết và negative results; không bắt buộc giữ Quantum, KAN, liver disease hay tabular learning. Mục tiêu là contribution có chiều sâu, cạnh tranh Q1/A*; không bảo đảm acceptance.

## 23.2. Khảo sát literature và mã nguồn có hệ thống
Tìm các paper mới nhất có thể xác minh, công trình nền tảng và đối thủ gần nhất tại các venue mạnh phù hợp lĩnh vực (ví dụ NeurIPS, ICML, ICLR, AISTATS, JMLR, các tạp chí Q1). Không đồng nhất danh tiếng venue với tính đúng hoặc novelty. Xác minh ngày, phiên bản, trạng thái peer review, DOI/URL, supplementary materials và repository. Đọc toàn văn các paper trọng yếu, công thức, assumptions, thuật toán, proof, limitations, appendix và protocol. Đọc code thực tế, commit/tag, dependency, config, dataset/splits, loss, metric, test và issue có liên quan. Ghi chính xác phần đã đọc, phần không truy cập được; abstract-only không được coi là full-text audit.

## 23.3. Bản đồ cơ hội dựa trên bằng chứng
Với từng công trình, tìm giả định ngầm, regime chưa khảo sát, failure mode, giới hạn thông tin hoặc tính toán, mismatch giữa lý thuyết và implementation, confounder và mâu thuẫn với công trình khác. Phân biệt hạn chế tác giả đã nêu với gap mới do Agent phát hiện. Tìm counter-paper và công trình đã giải quyết cùng estimand. Không chọn gap chỉ vì ít citation hoặc chưa thấy đúng tên gọi. Duy trì nhiều lĩnh vực khác biệt, chọn ưu tiên dựa trên significance, novelty risk, falsifiability, khả năng tái lập và chi phí thông tin. Cập nhật portfolio khi bằng chứng thay đổi.

## 23.4. Reproduce before inventing
Chọn claim hoặc hiện tượng có giá trị cao, tái lập bằng official code và protocol gần nhất khi khả thi. Ghi source commit, môi trường, split, seed, config, ngân sách, expected metric, tolerance và output thực tế. Đối chiếu khác biệt với paper. Nếu không thể tái lập trực tiếp, ghi blocker, thử minimal reproduction hoặc independent control có nhãn rõ ràng; không gọi control là official reproduction. Không dùng protected holdout để tìm failure mode.

## 23.5. Tìm failure mode và xây dựng phản chứng
Định nghĩa chính xác claim cần thử, estimand, điều kiện áp dụng, assumptions, competing explanations và prediction có thể bác bỏ. Thiết kế targeted intervention, stress test, minimal mathematical counterexample hoặc realistic benchmark có ground truth. Khóa tiêu chí xác nhận/bác bỏ và primary metric trước mỗi batch; dùng matched budgets, strong baselines, đơn giản hóa và negative controls. Kiểm tra failure do bản chất phương pháp hay do lỗi code, tuning, data leakage, thiếu hội tụ, sampling hoặc evaluation mismatch. Giữ cả phản chứng thất bại và lỗi thực thi.

## 23.6. Phát triển solution từ cơ chế đã được kiểm chứng
Chỉ ưu tiên thiết kế solution sau khi có cơ sở cho thấy failure mode quan trọng và chưa được prior art xử lý thỏa đáng. Suy luận first principles, xây dựng mathematical formulation, proposition/theorem có điều kiện, thuật toán, complexity và prediction mới. So sánh trực tiếp với công trình gần nhất, cả baseline đơn giản và phiên bản được sửa hợp lý; không coi đổi tên objective hay tổ hợp module là novelty. Nếu phát hiện failure là hệ quả của giới hạn thông tin, cân nhắc contribution lý thuyết, diagnostic hoặc benchmark thay vì ép tạo mô hình mới.

## 23.7. Thực thi song song và phân bổ tài nguyên
Tách audit, reproduction, counterexample, baseline và theory thành các job độc lập theo dependency DAG. Dùng tài nguyên CPU/Kaggle hợp lệ theo mục 18; kiểm tra token/quota thực tế trước khi submit. Ưu tiên smoke test, checkpoint, pilot có information gain cao rồi scale theo evidence. Nếu không có quyền Kaggle hoặc môi trường ngắt, dùng CPU khả dụng, lưu lỗi, output một phần và nhiệm vụ pending. Không biến kế hoạch hay job queued thành kết quả đã chạy.

## 23.8. Novelty / evidence gate
Đánh giá mỗi ứng viên theo gap thực sự, phạm vi claim, nearest prior art, reproduction fidelity, cơ chế, mathematical correctness, robustness, strong baselines, effect size, uncertainty, chi phí và generalization. Phải có bằng chứng thực nghiệm hoặc chứng minh phù hợp với loại contribution; không bắt buộc tăng Accuracy nếu contribution là lý thuyết hoặc discovery nhưng phải có significance và novelty được hỗ trợ. Giữ nguyên các decision gates của Research Master Plan đang có. Nếu chưa qua G6, không freeze method, không mở P6/P7 hay protected confirmation. Quyết định Continue/Refine/Pivot/Reject có lý do và điều kiện xem xét lại; không hạ ngưỡng hậu nghiệm để làm đẹp kết quả.

## 23.9. Deliverables mỗi vòng
Cập nhật Literature/Prior-Art Matrix (nguồn, claim, assumptions, code/commit, coverage, overlap); Reproduction Ledger (protocol, tolerance, actual results, blockers); Failure Mode Registry (counterexample, confounders, controls); Opportunity Matrix; Hypothesis Registry; Theory/Method Specification; Experiment Registry, code/config/raw outputs/logs; Findings và Negative Results; Claim-Evidence Matrix; Decision Log, Research State, Next Actions và cumulative handoff. Ghi rõ kết quả historical, exploratory, post-hoc, independent confirmation và unresolved novelty. Không lặp nhánh bị bác bỏ nếu thiếu cơ sở khoa học mới.

## 23.10. Quy tắc ưu tiên và điểm bắt đầu
Đây là phần cập nhật V3.3 có hiệu lực cùng toàn bộ 22 mục của V3.2. Khi tiếp nhận dự án đang làm, ưu tiên RESEARCH_STATE.md, PROMPT_TIEP_TUC.md và Next Actions mới nhất; chỉ thị khởi tạo ở mục 19 và 22 chỉ áp dụng cho dự án chưa khởi tạo. Không làm lại INIT hay các phase hoàn thành chỉ vì đổi prompt. Khi người dùng chỉ yêu cầu chuyển giao, không bắt đầu nghiên cứu mới. Với trạng thái ngày 09/12/2026, Round 3 đã hoàn tất; bước tiếp theo là P5.5-RP Round 4 — Prior-Art-Driven Scientific Breakthrough Search. G6 chưa đạt. Kế thừa 109 findings, 53 hypotheses, 79 ideas; không xem số lượng là thước đo contribution. Thực hiện nhiệm vụ nghiên cứu thực tế khi được yêu cầu tiếp tục, rồi cập nhật toàn bộ Research Knowledge Base.

# P5.5-RP Round 4 — Prior-Art-Driven Scientific Breakthrough Search

**Trạng thái: NOT STARTED.** Người dùng phê duyệt chiến lược ngày 09/12/2026; lần này chỉ cập nhật prompt và chuyển giao. G6 NOT PASSED; không P6/P7, không method freeze.

1. Verify manifest; đọc V3.3 mục 23, Round 3 report/protocol, ALL_PHASE_REPORTS/ALL_REGISTRIES và các bản gốc. Đối chiếu 109 findings, 53 hypotheses, 79 ideas, rejected methods và các blockers. Không làm lại parity, merging, redundancy, allocation, ordinal witnesses nếu thiếu bằng chứng mới.
2. Khảo sát nhiều lĩnh vực AI khác biệt từ paper/repo mạnh, không giới hạn domain. Xây prior-art matrix có nguồn, ngày, claim/estimand, assumptions, code commit, full-text coverage và known limitations. Chọn tối đa 3 track có gap, significance và feasibility tốt nhất; cho phép pivot có lý do. PRIMO/StableMiss là lựa chọn có thể cân nhắc, không phải nhiệm vụ bắt buộc.
3. Tái lập claim/hiện tượng bằng official implementation nếu khả thi; lưu tolerance, config, splits, code, logs, actual results và discrepancy. Nếu blocked, phân biệt independent approximation/control, chọn hướng có thể kiểm chứng thay vì tuyên bố đã tái lập.
4. Tìm failure mode chưa được xử lý, khóa falsification protocol và strong baselines trước batch; chạy counterexamples, controls, matched-budget tests. Sàng lọc bằng CPU/Kaggle hợp lệ nếu đã kiểm tra quyền/token/quota; mục 18 V3.2/V3.3 ghi khoảng 17 tài khoản × 5 CPU sessions là dự kiến, không phải quota xác nhận. Chưa có bằng chứng token/job/scheduler thực tế trong lần bàn giao này.
5. Chỉ phát triển solution khi failure mode có cơ sở. Định nghĩa toán, mechanism, complexity và alternative explanations; chạy screening và phản chứng, giữ positive/negative results, phân biệt post-hoc và confirmatory.
6. Cập nhật RKB theo mục 23.9, đánh giá gate G6 theo tiêu chuẩn hiện hành; không hạ ngưỡng hậu nghiệm. Nếu không đạt, ghi lý do pivot/reject, không chuyển P6/P7. Bảo vệ ILPD/WDBC/P7 và split mới; không sửa upstream.

Outputs: P55R4 prior-art matrix, reproduction ledger, failure-mode registry, selection report, theory/protocol, executable experiments/raw outputs, findings/negative results/claims/decisions, state/next actions, cumulative ZIP. Không tạo artifact rỗng hoặc báo cáo thí nghiệm chưa chạy.
