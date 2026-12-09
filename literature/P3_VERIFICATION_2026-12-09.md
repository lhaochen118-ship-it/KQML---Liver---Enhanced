# P3 Verification — 2026-12-09

| | |
|---|---|
| Phạm vi | Task B: xác minh seed literature L-001..L-027 (`LITERATURE_REGISTRY.md`). Task C: novelty check P3.4 cho **Prop-1** |
| Ngày truy cập | 2026-12-09 (mọi URL dưới đây) |
| Công cụ | arXiv API (`export.arxiv.org`), Crossref API, OpenAlex API, doi.org handle API, OpenReview search API, PMLR pages, UCI API, tải PDF arXiv + `pdftotext` để grep toàn văn |
| Không truy cập được | DBLP (bot challenge), Semantic Scholar API (HTTP 429), OpenReview note API (challenge 403, chỉ search API hoạt động), SCImago (403). **Google Scholar không dùng** (không có API hợp lệ) |
| Script | `literature/scripts/lit_query.py` (dự án) với `LIT_QUERYLOG` trỏ ra scratch — **không ghi** vào `literature/search_raw/querylog.tsv`; log truy vấn được chép ở §C.1 |
| Quy ước "Đã đọc" | metadata / abstract / full (toàn văn) / full-grep (chỉ grep các đoạn liên quan trong toàn văn) |

---

## Task B — Xác minh seed literature

### B.0 Tổng kết
- Đã kiểm: **27** (L-001..L-027).
- **Verified: 25** (trong đó 10 mục được *bổ sung* trường thiếu: venue/DOI/tiêu đề đầy đủ — L-001, L-002, L-007, L-011, L-013, L-016, L-019, L-022, L-024, L-025).
- **Corrected: 2** — **L-004** (tiêu đề), **L-010** (tiêu đề bản NeurIPS có thêm chữ "typical").
- **Not found: 0**.
- Ngoài phạm vi nhưng liên quan: **L-028 / Donaire et al.** — trích dẫn trong paper KQML sai (DOI không tồn tại) → xem `ILPD_LITERATURE.md` §1.1.

Định nghĩa: *verified* = mọi trường registry ghi đều khớp nguồn (tiêu đề rút gọn/"…" chấp nhận được); *corrected* = có trường mà nếu chép nguyên sẽ thành trích dẫn sai.

### B.1 Bảng xác minh

| ID | Trích dẫn đã hiệu chỉnh | Identifier | Trạng thái | Đã đọc | URL |
|---|---|---|---|---|---|
| L-001 | Liu, Z., Wang, Y., Vaidya, S., Ruehle, F., Halverson, J., Soljačić, M., Hou, T. Y., Tegmark, M. (2024). KAN: Kolmogorov–Arnold Networks. ICLR 2025 (Oral) | arXiv:2404.19756; OpenReview Ozo7qJ5vZi | verified (+venue) | metadata | https://arxiv.org/abs/2404.19756 · https://openreview.net/forum?id=Ozo7qJ5vZi |
| L-002 | Liu, Z., Ma, P., Wang, Y., Matusik, W., Tegmark, M. (2024). KAN 2.0: Kolmogorov-Arnold Networks Meet Science. Preprint | arXiv:2408.10205 | verified (+tiêu đề đầy đủ) | metadata | https://arxiv.org/abs/2408.10205 |
| L-003 | Yu, R., Yu, W., Wang, X. (2024). KAN or MLP: A Fairer Comparison. Preprint (OpenReview chỉ có bản ghi CoRR) | arXiv:2407.16674 | verified | metadata | https://arxiv.org/abs/2407.16674 |
| L-004 | Schuld, M., Sweke, R., Meyer, J. J. (2021). **Effect of data encoding on the expressive power of variational quantum-machine-learning models.** Phys. Rev. A 103(3), 032430 | DOI 10.1103/PhysRevA.103.032430; arXiv:2008.08605 | **corrected** (tiêu đề; registry ghi "…variational QML models") | **abstract** | https://doi.org/10.1103/PhysRevA.103.032430 · https://arxiv.org/abs/2008.08605 |
| L-005 | Pérez-Salinas, A., Cervera-Lierta, A., Gil-Fuster, E., Latorre, J. I. (2020). Data re-uploading for a universal quantum classifier. Quantum 4, 226 | DOI 10.22331/q-2020-02-06-226; arXiv:1907.02085 | verified | **abstract** | https://doi.org/10.22331/q-2020-02-06-226 |
| L-006 | Schreiber, F. J., Eisert, J., Meyer, J. J. (2023). Classical surrogates for quantum learning models. Phys. Rev. Lett. 131(10), 100803 | DOI 10.1103/PhysRevLett.131.100803; arXiv:2206.11740 | verified | **abstract** + full-grep (arXiv v1, footnote [19], dùng ở Task C) | https://doi.org/10.1103/PhysRevLett.131.100803 · https://arxiv.org/abs/2206.11740 |
| L-007 | Landman, J., Thabet, S., Dalyac, C., Mhiri, H., Kashefi, E. (2023). Classically approximating variational quantum machine learning with random Fourier features. ICLR 2023 (poster) | arXiv:2210.13200; OpenReview ymFhZxw70uz | verified (+venue) | **abstract** | https://arxiv.org/abs/2210.13200 · https://openreview.net/forum?id=ymFhZxw70uz |
| L-008 | Bowles, J., Ahmed, S., Schuld, M. (2024). Better than classical? The subtle art of benchmarking quantum machine learning models. Preprint (không thấy journal_ref) | arXiv:2403.07059 | verified | **abstract** | https://arxiv.org/abs/2403.07059 |
| L-009 | McClean, J. R., Boixo, S., Smelyanskiy, V. N., Babbush, R., Neven, H. (2018). Barren plateaus in quantum neural network training landscapes. Nat. Commun. 9, 4812 | DOI 10.1038/s41467-018-07090-4 | verified | metadata | https://doi.org/10.1038/s41467-018-07090-4 |
| L-010 | Grinsztajn, L., Oyallon, E., Varoquaux, G. (2022). **Why do tree-based models still outperform deep learning on typical tabular data?** NeurIPS 35, pp. 507–520. (Bản arXiv v1 không có chữ "typical".) Track Datasets & Benchmarks: **[UNVERIFIED]** | DOI 10.52202/068431-0037; OpenReview JSITEp19f1; arXiv:2207.08815 | **corrected** (tiêu đề) | metadata | https://doi.org/10.52202/068431-0037 · https://openreview.net/forum?id=JSITEp19f1 |
| L-011 | Hollmann, N., Müller, S., Purucker, L., Krishnakumar, A., Körfer, M., Hoo, S. B., Schirrmeister, R. T., Hutter, F. (2025). Accurate predictions on small data with a tabular foundation model. Nature 637(8045), 319–326. (Nhãn "TabPFN v2" chưa kiểm từ nội dung) | DOI 10.1038/s41586-024-08328-6 | verified (+vol/pages/DOI) | metadata | https://doi.org/10.1038/s41586-024-08328-6 |
| L-012 | Lou, Y., Caruana, R., Gehrke, J., Hooker, G. (2013). Accurate intelligible models with pairwise interactions. KDD '13, pp. 623–631 | DOI 10.1145/2487575.2487579 | verified | metadata | https://doi.org/10.1145/2487575.2487579 |
| L-013 | Nori, H., Jenkins, S., Koch, P., Caruana, R. (2019). InterpretML: A Unified Framework for Machine Learning Interpretability. Preprint | arXiv:1909.09223 | verified (+tiêu đề đầy đủ) | metadata | https://arxiv.org/abs/1909.09223 |
| L-014 | Agarwal, R., Melnick, L., Frosst, N., Zhang, X., Lengerich, B., Caruana, R., Hinton, G. (2021). Neural Additive Models: Interpretable Machine Learning with Neural Nets. NeurIPS 2021 (Spotlight) | arXiv:2004.13912; OpenReview wHkKTW2wrmm | verified | metadata | https://openreview.net/forum?id=wHkKTW2wrmm |
| L-015 | Friedman, J. H., Popescu, B. E. (2008). Predictive learning via rule ensembles. Ann. Appl. Stat. 2(3), 916–954 | DOI 10.1214/07-AOAS148 | verified | metadata | https://doi.org/10.1214/07-AOAS148 |
| L-016 | Hooker, G. (2007). Generalized Functional ANOVA Diagnostics for High-Dimensional Functions of Dependent Variables. J. Comput. Graph. Stat. 16(3), 709–732 | DOI 10.1198/106186007X237892 | verified (+tiêu đề đầy đủ) | metadata | https://doi.org/10.1198/106186007X237892 |
| L-017 | Tsang, M., Cheng, D., Liu, Y. (2018). Detecting Statistical Interactions from Neural Network Weights. ICLR 2018 (poster) | arXiv:1705.04977; OpenReview (bản ghi DBLP) qa0lg7vngE | verified | metadata | https://arxiv.org/abs/1705.04977 |
| L-018 | Sundararajan, M., Dhamdhere, K., Agarwal, A. (2020). The Shapley Taylor Interaction Index. ICML 2020, PMLR 119. (Bản arXiv xếp tác giả: Dhamdhere, Agarwal, Sundararajan — trích bản ICML) | PMLR v119 sundararajan20a; arXiv:1902.05622 | verified | metadata (PMLR page) | https://proceedings.mlr.press/v119/sundararajan20a.html |
| L-019 | Cui, Y., Jia, M., Lin, T.-Y., Song, Y., Belongie, S. (2019). Class-Balanced Loss Based on Effective Number of Samples. CVPR 2019, pp. 9260–9269 (IEEE). Paper KQML ghi pp. 9268–9277 (có thể là phân trang CVF — **[UNVERIFIED]**) | DOI 10.1109/CVPR.2019.00949; arXiv:1901.05555 | verified (+pages) | metadata | https://doi.org/10.1109/CVPR.2019.00949 |
| L-020 | Kapoor, S., Narayanan, A. (2023). Leakage and the reproducibility crisis in machine-learning-based science. Patterns 4(9), 100804 | DOI 10.1016/j.patter.2023.100804 | verified | metadata | https://doi.org/10.1016/j.patter.2023.100804 |
| L-021 | Varma, S., Simon, R. (2006). Bias in error estimation when using cross-validation for model selection. BMC Bioinformatics 7, 91 | DOI 10.1186/1471-2105-7-91 | verified | metadata | https://doi.org/10.1186/1471-2105-7-91 |
| L-022 | Collins, G. S., Moons, K. G. M., Dhiman, P., Riley, R. D., Beam, A. L., Van Calster, B., et al. (2024). TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ 385, e078378 | DOI 10.1136/bmj-2023-078378 | verified (+tiêu đề đầy đủ) | metadata | https://doi.org/10.1136/bmj-2023-078378 |
| L-023 | Nadeau, C., Bengio, Y. (2003). Inference for the Generalization Error. Machine Learning 52(3), 239–281 | DOI 10.1023/A:1024068626366 | verified | metadata | https://doi.org/10.1023/A:1024068626366 |
| L-024 | McDermott, J., Forsyth, R. S. (2016). Diagnosing a disorder in a classification benchmark. Pattern Recognit. Lett. 73, 41–43. Nội dung "BUPA target misuse": **[UNVERIFIED]** (không lấy được abstract) | DOI 10.1016/j.patrec.2016.01.004 | verified (metadata) | metadata | https://doi.org/10.1016/j.patrec.2016.01.004 |
| L-025 | Hoffmann, G., Bietenbeck, A., Lichtinghagen, R., Klawonn, F. (2018). Using machine learning techniques to generate laboratory diagnostic pathways—a case study. J. Lab. Precis. Med. 3, 58. UCI "HCV data" (id 571; creators Lichtinghagen, Klawonn, Hoffmann) liệt kê đây là introductory paper | DOI 10.21037/jlpm.2018.06.01; UCI dataset 571 | verified (+tiêu đề/DOI) | metadata (Crossref + UCI API) | https://doi.org/10.21037/jlpm.2018.06.01 · https://archive.ics.uci.edu/dataset/571 |
| L-026 | Rahaman, N., Baratin, A., Arpit, D., Draxler, F., Lin, M., Hamprecht, F., Bengio, Y., Courville, A. (2019). On the Spectral Bias of Neural Networks. ICML 2019, PMLR 97 | PMLR v97 rahaman19a; arXiv:1806.08734 | verified | metadata (PMLR page) | https://proceedings.mlr.press/v97/rahaman19a.html |
| L-027 | Tancik, M., Srinivasan, P. P., Mildenhall, B., Fridovich-Keil, S., Raghavan, N., Singhal, U., Ramamoorthi, R., Barron, J. T., Ng, R. (2020). Fourier Features Let Networks Learn High Frequency Functions in Low Dimensional Domains. NeurIPS 2020 | arXiv:2006.10739 | verified | metadata | https://arxiv.org/abs/2006.10739 |

### B.2 Tóm tắt abstract (L-004..L-008) — chỉ những gì abstract nói
- **L-004**: mô hình PQC viết được thành *partial Fourier series* theo dữ liệu; tần số truy cập được do encoding gates quyết định; lặp encoding gate → phổ phong phú hơn; tồn tại mô hình hiện thực mọi bộ hệ số Fourier → universal nếu phổ đủ giàu.
- **L-005**: một qubit + classical subroutine + *data re-uploading* nhiều lần đủ tạo universal quantum classifier; mở rộng nhiều qubit với entanglement.
- **L-006**: định nghĩa *classical surrogate* lấy được hiệu quả từ mô hình lượng tử đã huấn luyện; "large classes of well-analyzed re-uploading models have a classical surrogate"; thí nghiệm không thấy lợi thế về hiệu năng/trainability.
- **L-007**: dùng Random Fourier Features để xấp xỉ cổ điển VQC với Hamiltonian encoding; số mẫu cần tăng thuận lợi theo kích thước phổ; đặt dấu hỏi về quantum advantage của VQC.
- **L-008**: benchmark 12 mô hình QML trên 6 tác vụ (160 dataset); mô hình cổ điển out-of-the-box thắng; bỏ entanglement thường cho kết quả bằng hoặc tốt hơn.

---

## Task C — Novelty check P3.4 cho Prop-1

**Prop-1 (của dự án, đã kiểm chứng số):** KAN cho output scalar *z(x)*; *z* được đưa vào mạch 1 qubit re-upload RX(*z*) *r* lần xen kẽ các rotation trainable ⇒ mô hình **đúng bằng** KAN ∘ đa thức lượng giác trainable bậc *r* theo *z* ("Fourier link"), nên phần lượng tử dequantize được với chi phí tầm thường.

### C.1 Nhật ký tìm kiếm (2026-12-09)

arXiv API (`export.arxiv.org/api/query`, sortBy=relevance):

| # | Truy vấn | Tổng | Kết quả liên quan |
|---|---|---|---|
| 1 | `ti:"Kolmogorov-Arnold" AND ti:quantum` | 27 | QKAN (Ivashkov), Daskin, VQKAN-family, DARUAN, QuKAN, KACQ-DCNN, QKAN-LSTM, HQKAN, KQML-Liver |
| 2 | `abs:QKAN` | 9 | Ivashkov; Jiang (DARUAN); QKAN-LSTM; QKAN-FWP |
| 3 | `abs:"quantum Kolmogorov-Arnold"` | 10 | VQKAN-family, Ivashkov |
| 4 | `abs:"Kolmogorov-Arnold" AND abs:"re-uploading"` | 6 | **QuIRK 2510.08650**, **DARUAN 2509.14026**, QKAN-LSTM, Gated QKAN-FWP |
| 5 | `abs:"Kolmogorov-Arnold" AND abs:"variational quantum"` | 7 | VQKAN-family, DARUAN |
| 6 | `abs:"Kolmogorov-Arnold" AND abs:"quantum circuit"` | 11 | QuKAN, QCPIKAN, KQML-Liver |
| 7 | `ti:"Variational Quantum Kolmogorov"` | 5 | EVQKAN, VarQITE-VQKAN, GAN-VQKAN |
| 8 | `ti:KAN AND ti:quantum` | 1 | QuIRK |
| 9 | `abs:KAN AND abs:quantum AND abs:hybrid` | 6 | KACQ-DCNN, HQKAN, KQML-Liver |
| 10 | `abs:"Kolmogorov Arnold" AND abs:quantum AND abs:classification` | 5 | HQKAN federated ECG |
| 11 | `abs:"Kolmogorov-Arnold" AND abs:quantum AND (abs:medical OR abs:disease OR abs:clinical)` | 2 | chỉ KQML-Liver |
| 12 | `abs:hybrid AND abs:dequantiz` | 0 | — |
| 13 | `abs:"classical surrogate" AND abs:hybrid` | 5 | Chen et al. 2611.10801 (finance); Gillani et al. 2608.18155 (NIDS) |
| 14 | `abs:"dressed quantum circuit"` | 1 | không liên quan |
| 15–16 | `abs:"classical pre(-)processing" AND abs:Fourier AND abs:quantum` | 1 / 1 | không liên quan |
| 17 | `abs:"trigonometric polynomial" AND abs:"quantum neural network"` | 1 | Neufeld et al. 2511.16149 (approximation rates) |
| 18 | `abs:"single-qubit" AND abs:"Fourier series" AND abs:"re-uploading"` | 3 | **Yu et al. 2205.07848**, Pérez-Salinas 2102.04032, **Poppel et al. 2610.21778** |
| 19 | `abs:"hybrid quantum" AND abs:"Fourier series" AND abs:classical` | 3 | **Kordzanganeh et al. 2303.03227** |
| 20 | `abs:"trainable frequency" AND abs:quantum` | 3 | **Jaderberg et al. 2309.03279** |
| 21 | `abs:"quantum layer" AND abs:"Fourier" AND abs:"classically simulable"` | 0 | — |
| 22 | `abs:"hybrid quantum-classical" AND abs:"classically simulable" AND abs:"neural network"` | 9 | theo tiêu đề: không liên quan trực tiếp (abstract không đọc) |
| 23–25 | tra tiêu đề: single-qubit native QNN; parallel hybrid networks; one qubit as universal approximant | 1/2/1 | xác nhận ID |
| 26 | `abs:"neural network" AND abs:encoding AND abs:Fourier AND abs:"re-uploading"` | 2 | Yu et al.; Panadero et al. 2311.06090 |
| 27 | `abs:"classical neural network" AND abs:"Fourier" AND abs:"quantum circuit" AND abs:hybrid` | 2 | không liên quan |
| 28–30 | learnable embedding+Fourier; Fourier+hybrid+surrogate; "Fejer-Riesz" | 0 | — |
| 31 | `abs:quantum AND abs:liver` | 6 | KQML-Liver; Lusnig et al. (hepatic steatosis, ảnh) |
| 32 | `abs:"quantum machine learning" AND (medical/clinical/healthcare) AND abs:"classical baselines"` | 9 | theo tiêu đề: không có bài về dequantization (abstract không đọc) |
| 33 | `abs:"quantum" AND (medical/clinical) AND abs:leakage` | 8 | chỉ KQML-Liver liên quan |
| 34 | `abs:"quantum" AND (medical/clinical/healthcare) AND abs:"classical surrogate"` | 1 | không liên quan |
| 35 | `abs:"quantum" AND abs:"tabular" AND abs:"classical" AND abs:"simulable"` | 7 | **"Fourier Wall" 2607.15815**; Cajas Ordóñez 2604.24597 |
| 36–37 | `ti:Fourier AND ti:"Kolmogorov-Arnold"`; `ti:FourierKAN` | 6 / 2 | FourierKAN (Xu et al. 2406.01034) — KAN với cạnh là chuỗi Fourier |
| 38 | `au:Thabet AND au:Landman AND au:Monbroussou` | 2 | **Thabet et al. 2411.04940**; Mhiri et al. 2403.09417 |
| 39 | `abs:"quantum layer" AND abs:ablation AND (medical/clinical/disease)` | 1 | không liên quan |
| 40 | `abs:"single-qubit" AND abs:hybrid AND abs:"classical neural network" AND abs:Fourier` | 0 | — |
| 41 | `abs:"Kolmogorov-Arnold" AND abs:"Fourier series" AND abs:quantum` | 1 | không liên quan |
| 42 | `abs:"quantum" AND abs:"dequantiz" AND (medical/clinical/healthcare)` | 0 | — |
| 43 | `abs:"preprocessing" AND abs:"Hamiltonian encoding" AND abs:"random features"` | 0 | — |

OpenAlex (`/works?search=` hoặc `filter=title.search:`; chỉ xem 8–15 kết quả đầu theo tiêu đề, abstract đọc cho các mục nêu ở C.2–C.4):

| Truy vấn | Tổng | Kết quả liên quan |
|---|---|---|
| title.search "variational quantum Kolmogorov-Arnold network" | 7 | VQKAN (QIP 2026) |
| title.search "quantum Kolmogorov-Arnold" | 51 | HQKAN autoencoder (QCNC 2026); QKAN npj QI 2026 |
| title.search "Kolmogorov-Arnold quantum hybrid" | 5 | AHQC-KAN (ISVLSI 2025) |
| title.search "KAN quantum" / "quantum KAN" | 21 / 21 | quantum wavelet KAN (QMI 2026); QuIRK |
| search "Indian Liver Patient Dataset quantum" | 1731 | Donaire 2026; Safriandono 2024; KQML-Liver; không có bài phê bình |
| search "quantum machine learning liver disease" | 12817 | review 2026 (Abdel-Fattah et al.); không có bài phê bình dequantization |
| search "hybrid quantum classical neural network classical surrogate medical tabular" | 263 | Ghisoni et al. Sci Rep 2026; KACQ-DCNN |
| search "quantum machine learning healthcare critical assessment classical baselines" | 5706 | survey; không có phân tích dequantization |
| search "dequantization hybrid quantum neural network" | 461 | Gil-Fuster et al. ICLR 2025; Sweke et al. Quantum 2025; **Monbroussou et al. review 2608.01194** |
| search "Fourier series hybrid quantum classical neural network classical preprocessing single qubit" | 572 | Kordzanganeh 2023; **Freinberger & Moser 2601.04732** |

OpenReview search API: dùng cho xác minh venue (Task B). Toàn văn đã tải và grep: 2608.01194, 2509.14026, 2510.08650, 2206.11740, 2411.04940, 2611.15241.

Giới hạn: không có Google Scholar/Semantic Scholar; tìm kiếm arXiv theo từ khoá có thể bỏ sót bài dùng thuật ngữ khác; bài journal không có trên arXiv chỉ phủ qua OpenAlex.

### C.2 (i) Phát biểu đã có cho hybrid classical-NN → PQC (Fourier link / dequantization)

| Công trình | ID | Nội dung liên quan | Đã đọc | Quan hệ với Prop-1 |
|---|---|---|---|---|
| Schuld, Sweke, Meyer 2021 (L-004) | PRA 103:032430; arXiv:2008.08605 | PQC = partial Fourier series theo dữ liệu; lặp encoding → phổ rộng hơn | abstract | nền tảng cho phần mạch đơn |
| Yu, Yao, Li, Wang 2022 | NeurIPS 35:27810–27823; arXiv:2205.07848 | "single-qubit quantum neural networks can approximate any univariate function by mapping the model to a partial Fourier series"; quan hệ chính xác tham số ↔ hệ số Fourier | abstract | đặc trưng lớp hàm của head 1 qubit |
| Poppel et al. 2026 | arXiv:2610.21778 | "For one-dimensional inputs, a single qubit with E re-uploading layers represents exactly the same functions as a two-qubit circuit with the same encoding: all real trigonometric polynomials of degree E bounded by one." | abstract | **đúng lớp hàm** "trig-poly bậc r, \|f\|≤1" của Prop-1 (với single-qubit gates đủ tổng quát) |
| Schreiber, Eisert, Meyer 2023 (L-006) | PRL 131:100803; arXiv:2206.11740 | re-uploading models có classical surrogate; footnote [19] (arXiv v1 p.5): "If pre-processing needs to be considered, then one could always use the different functions of the input variables as new parameters." | abstract + full-grep | nói rõ pre-processing được hấp thụ bằng cách coi hàm của input là biến mới |
| Thabet, Monbroussou, Mamon, Landman 2026 | npj Quantum Inf. 12:81, DOI 10.1038/s41534-026-01217-y; arXiv:2411.04940 | xét U(x;θ) = Π exp(−i g_ℓ(x) H_ℓ) V_ℓ(θ_ℓ) với "preprocessing functions" g_ℓ (p.2); mô hình tuyến tính trong feature space; RFF áp dụng cho "any Hamiltonian encoding with any pre-processing g" (p.4) | full-grep | **gần nhất về hình thức**: encoding một hàm cổ điển g(x) → khai triển chuỗi; khác ở chỗ g cố định, không huấn luyện chung |
| Monbroussou et al. 2026 (review HQNN) | arXiv:2608.01194 | footnote [112] (p.29): "A classical preprocessing of the data still lead to truncated series expansion in another basis as explained in [129]" ([129] = Thabet et al.); mô tả topology sequential (VQC giữa pre-/post-processing cổ điển) | full-grep | phát biểu tổng quát, một câu chú thích, không chứng minh/không dequantize mô hình cụ thể |
| Jaderberg et al. 2024 | PRA 109:042421; arXiv:2309.03279 | trainable-frequency model (tham số trainable trong generator ≈ tiền xử lý tuyến tính trainable) | abstract | trường hợp riêng tuyến tính của "NN → encoding" |
| Kordzanganeh, Kosichkina, Melnikov 2023 | Intell. Comput. 2:0028; arXiv:2303.03227 | hybrid *song song* MLP ∥ VQC; QNN tạo nền sinusoidal | abstract | dùng Fourier view cho hybrid, nhưng parallel, không dequantize |
| Jiang, Huang, Chen, Goan 2025 (QVAF/DARUAN, QKAN) | arXiv:2509.14026 | mạch re-upload 1 qubit làm activation trong KAN; "To instantiate an efficient and classically simulable QVAF, we adopt a single-qubit data re-uploading circuit" (Fig. 1 caption, p.3); "efficiently simulable on classical hardware" (p.7); gọi là "quantum-inspired" | abstract + full-grep | **cùng lớp hàm đơn biến** (Fourier) nhưng đặt *trên cạnh* KAN; thừa nhận mô phỏng cổ điển |
| Sharma et al. 2025 (QuIRK) | arXiv:2510.08650 | "since the model utilizes only single-qubit circuits, it remains classically tractable to simulate with straightforward GPU acceleration" | abstract | như trên |
| Hsu et al. 2025 (QKAN-LSTM) | arXiv:2512.05049 | DARUAN trong cổng LSTM; "fully executable on classical hardware" | abstract | như trên |

**Không tìm thấy** công trình nào (a) phát biểu/chứng minh rằng NN/KAN huấn luyện **chung** → scalar → head re-upload 1 qubit **bằng đúng** NN/KAN ∘ trig-poly bậc r bị chặn, và (b) dùng điều đó để dequantize một classifier hybrid y khoa đã công bố. Cũng **không có** bài nào phân tích KQML-Liver (arXiv:2611.15241, đăng 2026-11-11).

### C.3 (ii) Các paper "quantum KAN" / hybrid KAN–quantum 2024–2026

| ID | Tác giả, năm, venue | Phần lượng tử làm gì (1 dòng) | Đã đọc |
|---|---|---|---|
| arXiv:2410.04435 | Ivashkov, Huang, Koor, Pira, Rebentrost; npj Quantum Inf. 12:73 (2026), DOI 10.1038/s41534-026-01202-5 | QKAN bằng block-encoding + QSVT; neuron = eigenvalue của ma trận block-encoded (thuật toán kiểu fault-tolerant) | abstract |
| arXiv:2410.04218 | Daskin 2024 | xếp lớp các mạch quantum signal processing để hiện thực KAN | abstract |
| DOI 10.1007/s11128-026-05284-0 | Wakaura, Mulyawan, Suksmono; Quantum Inf. Process. 25(9):288 (2026) | VQKAN: ansatz biến phân mô phỏng ma trận lớp KAN | abstract (OpenAlex) |
| arXiv:2503.22604 | Wakaura et al. 2025 (EVQKAN) | tiling controlled rotations / sum-operator mô phỏng lớp KAN 2^Nq chiều; abstract nói KAN cổ điển vẫn chính xác hơn | abstract |
| arXiv:2503.21336, 2506.22801, 2512.11014, 2509.22752, 2603.02818 | Wakaura et al. 2025–2026 | các biến thể VQKAN (adaptive, VarQITE, GAN, TSP, Chebyshev + amplitude encoding) | metadata |
| arXiv:2509.14026 | Jiang, Huang, Chen, Goan 2025 | DARUAN: mạch re-upload 1 qubit với trainable pre-processing weights làm activation; QKAN/HQKAN; classically simulable | abstract + full-grep |
| arXiv:2510.08650 | Sharma et al. 2025 (QuIRK) | thay B-spline bằng single-qubit data re-uploading model; classically tractable | abstract |
| arXiv:2512.05049; 2605.06734; 2607.27945; 2606.27821 | Hsu/Peng et al. 2025–2026 | DARUAN/QKAN trong LSTM / fast-weight programmers (quantum-inspired) | abstract (2512.05049), metadata (còn lại) |
| arXiv:2608.13914 | Lin et al. 2026 | HQKAN (quantum-inspired) cho federated ECG | abstract |
| arXiv:2605.04604 | Lin et al. 2026 | Generative quantum-inspired KA eigensolver | metadata |
| arXiv:2506.22340 | Werner et al. 2025 (QuKAN) | residual function của KAN hiện thực bằng Quantum Circuit Born Machine; bản hybrid và fully quantum | abstract |
| arXiv:2410.07446 | Jahin et al.; Comput. Biol. Med. 2025, DOI 10.1016/j.compbiomed.2025.110976 | KACQ-DCNN: kênh KAN cổ điển ∥ VQC 4 qubit, chẩn đoán bệnh tim (**tương tự y khoa gần nhất**) | abstract |
| arXiv:2606.20326; 2608.08782 | Rao & Shen 2026 (QCPIKAN) | Chebyshev-KAN + PQC cho physics-informed PDE | abstract / metadata |
| arXiv:2609.21567 | Sarkar et al. 2026 | Weighted QSP để xấp xỉ đa thức độ sâu thấp, ứng dụng KAN | abstract |
| DOI 10.1109/qcnc69040.2026.00112 | Hdaib, Rajasegarar, Pan; QCNC 2026 | KAN autoencoder với PQC encoding + "quantum B-spline basis functions" cho anomaly detection | abstract (OpenAlex) |
| DOI 10.1109/isvlsi65124.2025.11130333 | Chaudhury et al.; ISVLSI 2025 | tổng hợp mạch cho approximate hybrid KAN (Chebyshev, O(log n) qubits) | abstract (OpenAlex) |
| DOI 10.1007/s42484-026-00381-w | Geng et al.; Quantum Mach. Intell. 8:43 (2026) | quantum transformer + "quantum wavelet KAN" | metadata (không có abstract) |
| arXiv:2611.15241 | Nguyen, Dinh, Pham 2026 (KQML-Liver) | paper đang được tái kiểm; mô tả PQC đa qubit, trong khi code chạy 1 qubit (F-001 của dự án) | full-grep |
| arXiv:2406.17630 (EPJ QT 11:76, 2024); 2606.11814; 2506.01891; 2606.09584; 2607.03187; 2610.41608 | Kundu et al.; Wu et al.; Shamim et al.; Dzhenzher | KAN cổ điển áp dụng cho bài toán lượng tử (QAS, tomography, NQS) hoặc định lý KA cho phép đo/unitary — không phải hybrid KAN→PQC | metadata |

### C.4 (iii) Phê bình classifier hybrid quantum–classical y khoa / tabular về dequantizability

**Không tìm thấy** bài nào phê bình một classifier hybrid trên **ILPD** (hoặc dữ liệu gan dạng bảng) về khả năng dequantize. Gần nhất:

| Công trình | ID | Nội dung | Đã đọc |
|---|---|---|---|
| Bowles, Ahmed, Schuld 2024 (L-008) | arXiv:2403.07059 | benchmark tổng quát; classical thắng, bỏ entanglement không hại | abstract |
| Freinberger & Moser 2026 | arXiv:2601.04732 | HQNN trên 3 tác vụ phân loại y khoa (tín hiệu, ảnh 2D/3D); thay lớp cổ điển bằng QNN thường làm giảm metric | abstract |
| Mancilla & Tagliani 2026 ("The Fourier Wall") | arXiv:2607.15815 | lập luận dựa trên Fourier series vì sao QML thua trên benchmark tabular công khai | abstract |
| Gillani et al. 2026 | arXiv:2608.18155 | "quantum-attribution audit" (parameter-matched classical controls, random-feature kernel) cho QML-NIDS | abstract |
| Chen et al. 2026 | arXiv:2611.10801 | ablation circuit trained/frozen/absent + classical surrogate (tài chính) | abstract |
| Cajas Ordóñez et al. 2026 | arXiv:2604.24597 | QSVM trên embedding y khoa; nhãn thật: không khác RBF SVM | abstract |
| Ghisoni, Borrotti, Mariani 2026 | Sci. Rep. 16:3719, DOI 10.1038/s41598-025-33825-7 | so sánh 460 QNN vs 4480 NN (bệnh tim) — nghiêng về QNN, *không* phải phê bình | abstract |
| Raubitzek & Mallinger 2023 | Entropy 25(7), DOI 10.3390/e25070992 | có dùng ILPD (theo tóm tắt của Donaire et al.); "do not consistently outperform classical ML" | **chỉ qua mô tả trong Donaire et al.** — bản gốc chưa mở |

### C.5 Kết luận novelty cho Prop-1

**Verdict: PARTIALLY KNOWN** — về nội dung toán học, Prop-1 là **hệ quả trực tiếp** của các kết quả đã biết; phần mới nằm ở ứng dụng/audit.

Lập luận:
1. Phần mạch: head 1 qubit, input scalar, *r* lần re-upload ⇒ lớp hàm = đa thức lượng giác thực bậc ≤ *r* (bị chặn bởi 1) — đã có ở Schuld et al. 2021 (Fourier view), Yu et al. 2022 (single-qubit ↔ Fourier, NeurIPS), và được phát biểu **đúng nguyên dạng** ở Poppel et al. 2026 (arXiv:2610.21778, abstract).
2. Phần hợp thành: encoding một hàm cổ điển g(x) vẫn cho khai triển chuỗi theo g — đã nêu ở Schreiber et al. 2023 (footnote [19]), Thabet et al. 2026 (g_ℓ(x) là preprocessing tuỳ ý, RFF-dequantizable) và review Monbroussou et al. 2026 (footnote [112]). Thay g bằng KAN trainable chỉ là áp dụng "trên từng giá trị tham số" của KAN.
3. Phần dequantize: các paper QKAN dạng DARUAN/QuIRK/QKAN-LSTM đã **tự gọi** khối re-upload 1 qubit là "quantum-inspired", "classically simulable". "KAN → head 1 qubit" tương đương KAN cộng thêm một cạnh đơn biến dạng chuỗi Fourier ở đầu ra (cùng họ FourierKAN).
4. Chưa thấy ai: (a) viết tường minh đẳng thức hybrid **jointly-trained** NN/KAN ∘ head re-upload 1 qubit = NN/KAN ∘ trig-poly bậc *r* như một công cụ audit; (b) áp dụng để dequantize một classifier y khoa đã công bố (KQML-Liver) hay trên ILPD.

Khuyến nghị (đề xuất): trình bày Prop-1 như **Observation/Corollary** (không phải theorem mới), trích Schuld 2021, Yu 2022, Poppel 2026, Schreiber 2023, Thabet 2026; nhấn mạnh đóng góp là **audit + dequantization chính xác của mô hình KQML-Liver thực thi**. Lưu ý kỹ thuật: chiều "mọi trig-poly bậc *r* bị chặn đều hiện thực được" cần các single-qubit trainable gate đủ tổng quát (Yu 2022; Poppel 2026); chiều "mô hình ⊆ trig-poly bậc *r*" luôn đúng — nên kiểm tra tập gate thực trong notebook KQML trước khi viết "exactly".

**3 công trình gần nhất:**
1. Thabet, Monbroussou, Mamon, Landman (2026), npj QI 12:81 — arXiv:2411.04940 (kèm review Monbroussou et al. 2026, arXiv:2608.01194, footnote [112]).
2. Yu, Yao, Li, Wang (2022), NeurIPS — arXiv:2205.07848; và Poppel et al. (2026) — arXiv:2610.21778.
3. Jiang, Huang, Chen, Goan (2025) QVAF/DARUAN-QKAN — arXiv:2509.14026 (cùng Sharma et al. 2025 QuIRK, arXiv:2510.08650).
(Cùng nền tảng: Schuld, Sweke, Meyer 2021 — arXiv:2008.08605; Schreiber, Eisert, Meyer 2023 — arXiv:2206.11740.)
