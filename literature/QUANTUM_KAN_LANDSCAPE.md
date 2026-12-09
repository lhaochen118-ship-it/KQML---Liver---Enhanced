# Quantum / Hybrid KAN Landscape (P3.2 trục QK + P3.5 contrarian)

| | |
|---|---|
| Ngày | 2026-12-09 |
| Nguồn | arXiv API, OpenAlex (truy vấn trong `literature/search_raw/querylog.tsv`; kết quả thô `search_raw/axis_a*.txt`, `qkan_abs.txt`, `p35_qkan_*.txt`) |
| Mức đọc | phần lớn **abstract**; "full (targeted)" = WebFetch toàn văn với câu hỏi cụ thể; "title" = chỉ metadata từ danh sách kết quả |
| Lưu ý | Cột "#qubit / entanglement / vị trí" chỉ điền khi nguồn nói rõ; "?" = không nêu trong phần đã đọc. Không suy đoán chi tiết kiến trúc. |

Phân loại kiến trúc [Interp]: **(A)** activation 1 qubit data re-uploading (Fourier activation, không entanglement); **(B)** block-encoding / QSP (hướng fault-tolerant); **(C)** variational nhiều qubit mô phỏng lớp KAN; **(D)** pipeline lai: KAN cổ điển + VQC/PQC ở trước/sau/song song.

## 1. Bảng công trình

| ID | Công trình (năm) | Loại | Phần lượng tử làm gì (#qubit, entanglement, vị trí) | Dataset / task | So với surrogate cổ điển cùng ngân sách? | Quan hệ với RQ\* | Đọc |
|---|---|---|---|---|---|---|---|
| L-073 | KQML-Liver (Nguyen, Dinh, Pham; arXiv:2611.15241, 2026) | A+D | Bản đã chạy: **1 qubit**, 14 cổng mã hoá re-uploading trên **scalar** KAN output, không entanglement; đứng **sau** KAN như link function (audit F-001/Prop-1) | ILPD (single split) | Không; Table 1 dùng số liệu "reproduced" của baseline (một số trùng khớp số gốc, xem ILPD_LITERATURE.md) | Đối tượng audit; PQC không thể thêm tương tác ngoài f(x) | full |
| L-053 | DARUAN / QKAN (Jiang, Huang, Chen, Goan; arXiv:2509.14026, 2025) | A | 1 qubit / cạnh, r lần re-upload, trọng số tiền xử lý trainable (phổ tần số tăng theo hàm mũ với lựa chọn hình học); không entanglement; thay activation trên **mọi cạnh** KAN; HQKAN thay MLP trong mô hình lớn | Feynman regression (nhiễu), MNIST, CIFAR-10/100, WebText (LM) | **Có một phần**: FourierKAN, GeometricFourierKAN (Appendix C) + MLP, KAN; cách khớp tham số chưa kiểm tra | Gần nhất về kiến trúc với KQML; tự nhận lợi thế "quantum-inspired", mô phỏng cổ điển hiệu quả | full (targeted) |
| L-054 | QuIRK (Sharma et al.; arXiv:2510.08650, 2025) | A | mô hình DR 1 qubit thay B-spline | regression khoa học, hàm tuần hoàn | so với KAN (không rõ Fourier-surrogate) | Cùng họ (A); "classically tractable" | abstract |
| L-064 | QKAN-LSTM (Hsu et al.; arXiv:2512.05049, 2025; QCNC 2026) | A | DARUAN trong cổng LSTM, "without multi-qubit entanglement" | damped SHM, Bessel, urban telecom | so với LSTM cổ điển (ít tham số hơn 79%), không phải Fourier-surrogate | (A) | abstract |
| L-065 | HQKAN federated ECG (Lin et al.; arXiv:2608.13914, 2026) | A | HQKAN (DARUAN) | MIT-BIH, INCART | vs MLP | (A), biomedical nhưng không tabular | abstract |
| — | Gated QKAN-FWP (Peng et al.; arXiv:2605.06734, 2026); Complementary Matrix-Gated QKAN FWP (arXiv:2607.27945); QI FWP traffic-matrix (arXiv:2606.27821) | A | ? (họ DARUAN, cùng nhóm tác giả) | sequence learning / forecasting | ? | (A) | title |
| L-067 | Quantum-inspired activations & quantum Chebyshev-polynomial network (Li et al.; arXiv:2404.05901, 2024) | A/D | activation lượng tử trong CNN; QCPN | MNIST, Fashion-MNIST, Letter | so với CNN; nhận thấy activation "quantum-inspired" cổ điển cho cải thiện tương tự | Gợi ý lợi ích không cần lượng tử | abstract |
| L-055 | QKAN (Ivashkov et al.; npj Quantum Inf. 12, 73, 2026; arXiv:2410.04435) | B | block-encoding + QSVT, eigenvalue của ma trận block-encoded làm "neuron" | lý thuyết; chuẩn bị trạng thái Gaussian đa biến | không áp dụng | Hướng fault-tolerant, ngoài phạm vi NISQ/tabular | abstract |
| L-061 | QKAN via QSP (Daskin; arXiv:2410.04218, 2024) | B | ghép mạch QSP theo lớp | ? | ? | (B) | abstract |
| L-066 | Weighted QSP for KAN (Sarkar et al.; arXiv:2609.21567, 2026) | B | WQSP làm activation học được | xấp xỉ đa thức; KAN đa biến | ? | (B) | abstract |
| L-056 | VQKAN (Wakaura et al.; QIP 25:288, 2026) | C | ansatz variational biểu diễn ma trận lớp KAN | function fitting | ? | (C) | abstract |
| L-057 | EVQKAN (Wakaura et al.; arXiv:2503.22604, 2025) | C | 2^{N_q}-dim lớp KAN bằng controlled rotations; 3 lớp ⇒ 4110 cổng 2-qubit sau phân rã | fitting hàm sơ cấp; phân loại 2D (leak-free) | so với QNN, VQKAN, **classical KAN (chính xác hơn)**; QNN ít hơn 5× tham số thắng ở phân loại | Contrarian; rút lại kết quả cũ do label leak | abstract |
| L-058 | Adaptive VQKAN few-sample (Wakaura et al.; arXiv:2503.21336, 2025) | C | ansatz mọc từng toán tử Pauli; 4 qubit; chạy trên IBM 156 qubit | benchmark 4 qubit; target 12-/16-chiều học từ 10 điểm | **Có**: QNN cùng số tham số; 4 regressor cổ điển; kernel ridge LOOCV (bắt kịp); pre-registered | **Rất gần RQ\***: lợi ích = implicit regularization, không phải expressivity | abstract |
| L-059 | QKAN classically reproducible (Wakaura; Research Square 2026) | B/C | đo bond dimension TN cần để sao chép QKAN ở độ chính xác đạt được | các QKAN (Chebyshev amplitude, VQKAN all-to-all controlled rotations) | **Có** (TN surrogate) | Gần RQ\*: QKAN tái tạo cổ điển ở độ chính xác đạt được | abstract |
| L-060 | Merged amplitude encoding Chebyshev QKAN (Wakaura; arXiv:2603.02818, 2026) | B | amplitude encoding + SWAP test | 10 cấu hình mạng × 16 seeds | parameter-matched single-qubit DR baseline | "No quantum advantage is claimed" | abstract |
| — | GAN-VQKAN (arXiv:2512.11014), VarQITE adaptive VQKAN (arXiv:2506.22801), TSP VQKAN (arXiv:2509.22752) — Wakaura et al. | C | ? | generative / optimisation | ? | ngoài tabular | abstract (một phần, `axis_a.txt`) |
| L-062 | QuKAN (Werner et al.; Sci. Rep. 15:35239, 2025) | C/D | Quantum Circuit Born Machine cho residual functions; bản hybrid và fully quantum | ? (không nêu trong abstract) | ? | (C/D) | abstract |
| L-063 | KACQ-DCNN (Jahin et al.; Comput. Biol. Med. 197:110976, 2025) | D | **4 qubit, 1 layer**, kênh lượng tử song song kênh cổ điển KAN | heart disease (tên dataset không nêu trong abstract) | so với 16 NN cổ điển + 12 QNN; ablation vs MLP (~2%); **không thấy** Fourier-surrogate cùng ngân sách | Gần nhất về **clinical tabular**; claim mạnh (AUC 0.9477) chưa có đối chứng dequantization | abstract |
| L-070 | H-QKAN / F-QKAN (Campanile et al.; Computers 15:65, 2026) | D/C | H-QKAN: spline features + VQC classifier; F-QKAN fully quantum | LFW (ảnh) | vs CNN, KAN, CKAN, QCNN; CNN vẫn tốt nhất | (D) | abstract |
| L-071 | QNN + KAN lung nodule (Islam et al.; RAAICON 2025) | D | ? | LIDC-IDRI | ? | (D), medical imaging | abstract |
| L-069 | Hybrid QKAN autoencoder (Hdaib et al.; QCNC 2026) | D | PQC mã hoá + "quantum B-spline basis" | anomaly detection benchmarks | so với baseline cổ điển (không rõ cùng ngân sách) | (D) | abstract |
| L-072 | SMoQKE-IDS (Sahoo et al.; IEEE OJ-COMS 2026) | D | PQC feature mapping + KAN experts trong sparse MoE, federated | IDS Edge-IIoT | ? | (D) | abstract |
| L-068 | QCPIKAN (Rao & Shen; arXiv:2606.20326, 2026) | D | Chebyshev-KAN + PQC, physics-informed | PDE (thấm trong môi trường xốp) | vs quantum-classical PINN | ngoài tabular | abstract |
| — | Dzhenzher: KA representation cho đo lượng tử (arXiv:2606.09584), cho ánh xạ unitary (arXiv:2607.03187), Quantum Bernstein–KA (arXiv:2610.41608), 2026 | lý thuyết | định lý kiểu Kolmogorov–Arnold trong bối cảnh lượng tử | — | — | nền lý thuyết, không thực nghiệm tabular | abstract (một phần) |
| — | Quantum Circuit Synthesis of an Approximate Hybrid KAN (Chaudhury et al., ISVLSI 2025, DOI 10.1109/isvlsi65124.2025.11130333); Quantum Fusion Learning for 6G with KAN (Paracha et al., IEEE TNSE 2026, DOI 10.1109/tnse.2026.3725065) | ? | ? | ? | ? | ? | title |

Không tính là quantum KAN (KAN cổ điển dùng cho bài toán lượng tử): KANQAS (Kundu et al., EPJ Quantum Technol. 11:76, 2024, DOI 10.1140/epjqt/s40507-024-00289-z), KAN entanglement witness, KAN wavefunctions — loại khỏi bảng.

### Nhận xét [Interp]
1. Họ (A) — gồm KQML-Liver — là **Fourier activation** về bản chất (L-004, L-053 Thm 2.2a); nhóm tác giả DARUAN tự gọi là "quantum-inspired". Câu hỏi "PQC đóng góp lớp hàm gì" đối với (A) đã có câu trả lời: chuỗi Fourier bậc r với tham số hoá đặc thù.
2. Chỉ nhóm Wakaura (L-058, L-059, L-060) và DARUAN (vs FourierKAN) có đối chứng surrogate/cùng ngân sách. **Không** công trình nào phân tích *cấu trúc tương tác (ANOVA)* mà phần lượng tử đóng góp trong hybrid KAN, và không công trình nào trên clinical tabular có đối chứng dequantization → GAP-01 được xác nhận một phần (xem `research_gaps/RESEARCH_GAP_MAP.md`).
3. Công trình clinical-tabular gần nhất (L-063 KACQ-DCNN) dùng 4 qubit có entanglement? — abstract không nói rõ entanglement `[UNVERIFIED]`; đáng đọc toàn văn ở P3.3 làm baseline/đối tượng so sánh.

## 2. Contrarian / bằng chứng QML (và KAN) không thắng baseline đơn giản trên tabular

| ID | Công trình | Kết luận chính [Fact, abstract trừ khi ghi khác] |
|---|---|---|
| L-008 | Bowles, Ahmed, Schuld (arXiv:2403.07059, 2024) | 12 mô hình QML × 160 dataset: classical out-of-the-box thắng; bỏ entanglement thường "as good or better" |
| L-038 | Mancilla & Tagliani (arXiv:2607.15815, 2026) | Public tabular datasets "refuse" advantage; điều kiện cấu trúc (interaction order ≥ 3, off-grid, tần số cao…); twin Fourier cổ điển khớp support [full targeted] |
| L-039 | Knitter et al. (arXiv:2610.00841, 2026) | Surrogate cổ điển cùng support Fourier ≈ QNN re-uploading trên tabular benchmark |
| L-058 | Wakaura et al. (arXiv:2503.21336, 2025) | VQKAN = QNN cùng tham số; thua regressor cổ điển; lợi ích ở 10 điểm = implicit regularization; kernel ridge bắt kịp |
| L-059 | Wakaura (Research Square, 2026) | QKAN tái tạo được bằng TN bond dimension thấp ở độ chính xác đạt được |
| L-057 | Wakaura et al. (arXiv:2503.22604, 2025) | classical KAN chính xác hơn EVQKAN; QNN nhỏ hơn thắng ở phân loại; rút lại kết quả cũ vì label leak |
| L-051 | Kurt (Front. Quantum Sci. Technol., 2026) | Feature map dựa trên tương quan/MI + 3 topology: không thắng nhất quán; không hơn Angle-RY hay SVM RBF có ý nghĩa |
| L-074 | Raubitzek & Mallinger (Entropy, 2023) | VQC/QKE hơn Ridge/Lasso nhưng thua XGBoost/LightGBM/CatBoost (có ILPD) |
| L-075 | Pere (arXiv:2509.16410, 2025) | pre-specified test thất bại; "quantum edge" bám theo sai số baseline yếu (LR) và biến mất với best-of-6 classical |
| L-076 | Leither et al. (arXiv:2608.11373, 2026) | không có bằng chứng quantum advantage trên dữ liệu ung thư (tabular, omics, spatial) |
| L-077 | Gillani et al. (arXiv:2608.18155, 2026) | RF/XGBoost tuned ≥ QML trên 4 dataset NIDS; attribution audit với parameter-matched controls |
| L-003 | Yu, Yu, Wang (arXiv:2407.16674, 2024) | KAN vs MLP cùng tham số/FLOPs: "except for symbolic formula representation tasks, MLP generally outperforms KAN"; lợi thế symbolic đến từ B-spline (áp cho MLP cũng được) |
| L-080 | Wodziński & Szczerbiak (arXiv:2611.02856, 2026) | 9 biến thể KAN vs MLP vs RF trên 7 dataset y tế, nested CV + ROPE ±0.01 |
| L-081 | Yadav & Vijay (IEEE TETCI, 2026) | KAN thiên lệch lớp đa số; **Focal Loss gần như không giúp** (liên quan trực tiếp tới cấu hình KQML: focal + class weight) |
| L-010 | Grinsztajn et al. (NeurIPS 2022) | tree-based > deep learning trên tabular cỡ vừa |

Phản ví dụ (ủng hộ quantum, protocol yếu hơn): L-078 Chen & Kuo (2026) — FC-VQC > MLP cùng capacity (trung bình 3 seeds); L-063 KACQ-DCNN — vượt 37 mô hình (paired t-test, Bonferroni) nhưng không có đối chứng Fourier-surrogate.

## 3. Hệ quả cho RQ\* [Interp]
- Đối thủ trực tiếp của dự án là **L-058/L-059** (kết luận "implicit regularization" và "classically reproducible" cho QKAN) và **L-038** (khung ANOVA + twin cổ điển cho tabular). Bất kỳ claim nào về "PQC đóng góp tương tác" phải vượt qua đối chứng kiểu GA2M/JOINT (L-038) và RFF/NFS (L-039, L-040).
- Một kết quả âm có kiểm soát (ví dụ: "trong hybrid KAN–PQC, mọi lợi ích trên synthetic có ground-truth interaction được giải thích bởi surrogate cổ điển khớp tập tương tác") vẫn có giá trị vì chưa ai làm ở dạng interaction-structured + clinical tabular.
