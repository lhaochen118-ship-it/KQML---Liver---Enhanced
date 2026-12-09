# E040 — T-INT I2 pilot: topology PQC nhiều qubit khớp/không khớp đồ thị tương tác (synthetic, thăm dò)

- Phase: P6 Stage II **thăm dò, pre-G1** (D-020/D-021/D-022). Giả thuyết: H-S05 (chính), H-S04, Conj-2.
- Trạng thái: ✅ 70/70 unit (7 family × n ∈ {200, 1000} × seed 0–4), chạy trên local + 16 tài khoản Kaggle qua orchestrator.
- Script: `run.py` (unit), `qmodel.py` (PQC torch statevector), `aggregate.py` → `summary.md`, `contrasts.csv`. Dữ liệu thô: `runs/*.jsonl` (630 dòng).
- Không dùng dữ liệu thực; không chọn gì trên test (5000 mẫu mới, `data_seed = 100000 + seed`, chỉ để báo cáo).

## Thiết kế
- Encoding feature-separable: x_q chỉ vào qubit q (d = số feature, 8–10 qubit), L = 2 lớp re-uploading, mỗi lớp Rot·RX(a·x+b) trên từng qubit + CZ theo đồ thị; readout Rot; logit = Σ w_j⟨Z_j⟩ + c. Adam lr 0.05, ≤ 300 epoch, early stop theo BCE trên val 20% của n.
- Mô hình: `pqc_none` (không CZ ≈ additive), `pqc_matched` (CZ trên **đồ thị thật**, oracle), `pqc_mismatched` (cùng số cạnh, chọn ngẫu nhiên ngoài đồ thị thật), `pqc_all2all`; cổ điển `lr`, `ebm_add`, `ebm_auto` (FAST chọn cặp từ dữ liệu), `ebm_matched` (EBM chỉ dùng các cặp thật — surrogate cổ điển cùng cấu trúc, I-09), `ebm_mismatched`.
- Đo: test AUROC; interaction recovery = functional ANOVA Monte-Carlo trên thang logit (`fanova_mc`, n_mc = 500) so với `gt.edges_superset` (AP, recall@|E|).
- So sánh: paired qua 5 seed theo từng (family, n); t-test ghép cặp **không hiệu chỉnh** (thăm dò, chỉ mô tả).

## Kết quả (xem `summary.md`)
1. **Topology khớp giúp PQC rất rõ.** Trên các family có tương tác đủ mạnh (chain, star, pairwise_sparse_low, xor_pairwise, parity3), `pqc_matched` hơn `pqc_mismatched` / `pqc_none` từ +0.08 đến +0.44 AUROC, dương 5/5 seed trong hầu hết ô. Ngoại lệ: pairwise_sparse_high (tín hiệu tương tác yếu, mọi mô hình ≈ 0.56–0.67) và additive_smooth (không có cạnh: matched ≡ none). `pqc_all2all` thường kém `pqc_matched` (−0.08 đến −0.25), trừ parity3 n = 1000 (ngang nhau).
2. **Nhưng surrogate cổ điển cùng cấu trúc thắng PQC trên mọi family pairwise.** `ebm_matched − pqc_matched` từ +0.02 đến +0.07 AUROC (0/5 seed PQC hơn ở chain, star n=1000, xor, pairwise_sparse_high), ngang nhau ở pairwise_sparse_low n=1000 (PQC +0.003). Tức là lợi ích của "topology khớp" là lợi ích của **đưa đúng cấu trúc tương tác vào mô hình**, không phải của mạch lượng tử (đúng phương án thay thế đã đăng ký ở H-S05).
3. **pqc_none ≈ ebm_add** (|Δ| ≤ 0.06, phần lớn ≤ 0.02): PQC không entangle hành xử như mô hình additive; nhất quán F-010 / Prop-1.
4. **Parity3 là ngoại lệ duy nhất có PQC > EBM (+0.38/+0.44), nhưng bị confound:** đồ thị "khớp" của parity3 là tam giác (3 cạnh của bộ ba), nên light-cone của mạch phủ 3 feature và mạch biểu diễn được term bậc 3; EBM (GA2M) về cấu trúc chỉ có term bậc ≤ 2 nên không thể học parity3 thuần. Kết luận về parity3 phải chờ **E041** (đối chứng cổ điển bậc ≥ 3: HistGradientBoosting, HGB giới hạn vào feature của đồ thị thật, MLP).
5. **Interaction recovery của mô hình "matched" là theo cấu trúc, không phải phát hiện.** `pqc_matched` và `ebm_matched` có AP ≈ 1.0 vì chúng chỉ biểu diễn được tương tác trên cạnh cho trước. Mô hình không có oracle: `ebm_auto` phục hồi đồ thị (AP 1.0 ở n = 1000 cho chain/star/pairwise_sparse_low/xor) trong khi `pqc_all2all` phục hồi kém (AP 0.10–0.73; 1.0 chỉ ở parity3 n = 1000). Vậy PQC all-to-all **không** là công cụ phát hiện tương tác tốt hơn EBM trong pilot này.

## Diễn giải và giới hạn
- Hỗ trợ prior âm của H-S05 dạng mạnh ("lợi ích đặc thù lượng tử"): trên tương tác bậc 2, không thấy lợi ích của PQC so với GA2M cùng cấu trúc. Dạng yếu ("topology khớp tốt hơn không khớp trong họ PQC") được hỗ trợ — nhưng đó là hệ quả đã biết của inductive bias cấu trúc, cũng xuất hiện y hệt ở EBM (`ebm_matched − ebm_mismatched` +0.12 đến +0.36).
- Giới hạn: một kiến trúc PQC (L = 2, Adam, early stop), không tune hyperparameter PQC; 5 seed; n ∈ {200, 1000}; edges oracle; p-value không hiệu chỉnh. Chưa có n-sweep đầy đủ (H-S05 yêu cầu n ∈ {50,…,800}) — để cho pha xác nhận nếu G1 giữ nhánh RQ\*-mq.
- Không có claim nào ở đây là confirmatory.
