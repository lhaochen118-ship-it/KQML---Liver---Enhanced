# Literature Registry

> Cập nhật 2026-12-09 (P3.1 + P3.4 + P3.6). Chi tiết xác minh, URL và nhật ký truy vấn: `literature/P3_VERIFICATION_2026-12-09.md`; Q-07/Donaire: `literature/ILPD_LITERATURE.md`.
> Trạng thái: **verified** (mọi trường khớp nguồn), **corrected** (registry cũ sai một trường, đã sửa), **[UNVERIFIED]** (chưa mở nguồn — không được trích dẫn trước khi xác minh).
> Trường "Đã đọc": metadata / abstract / full / full-grep (chỉ grep đoạn liên quan trong toàn văn).

## A. Seed literature (L-001..L-028)

| ID | Trích dẫn (đã xác minh) | Identifier | Trục | Liên quan | Trạng thái | Đã đọc |
|---|---|---|---|---|---|---|
| L-001 | Liu et al. (2024). KAN: Kolmogorov–Arnold Networks. ICLR 2025 | arXiv:2404.19756 | KAN | nền tảng KAN, pykan | verified | metadata |
| L-002 | Liu, Ma, Wang, Matusik, Tegmark (2024). KAN 2.0: Kolmogorov-Arnold Networks Meet Science | arXiv:2408.10205 | KAN | multiplication nodes | verified | metadata |
| L-003 | Yu, Yu, Wang (2024). KAN or MLP: A Fairer Comparison | arXiv:2407.16674 | KAN | baseline công bằng | verified | metadata |
| L-004 | Schuld, Sweke, Meyer (2021). Effect of data encoding on the expressive power of variational quantum-machine-learning models. Phys. Rev. A 103, 032430 | DOI 10.1103/PhysRevA.103.032430 | QML function class | PQC = partial Fourier series; Prop-1 | **corrected** (tiêu đề) | abstract |
| L-005 | Pérez-Salinas et al. (2020). Data re-uploading for a universal quantum classifier. Quantum 4, 226 | DOI 10.22331/q-2020-02-06-226 | QML | re-uploading 1 qubit | verified | abstract |
| L-006 | Schreiber, Eisert, Meyer (2023). Classical surrogates for quantum learning models. PRL 131, 100803 | DOI 10.1103/PhysRevLett.131.100803 | dequantization | surrogate; footnote [19]: pre-processing hấp thụ thành biến mới | verified | abstract + full-grep |
| L-007 | Landman, Thabet, Dalyac, Mhiri, Kashefi (2023). Classically approximating variational quantum machine learning with random Fourier features. ICLR 2023 | arXiv:2210.13200 | dequantization | RFF surrogate | verified | abstract |
| L-008 | Bowles, Ahmed, Schuld (2024). Better than classical? The subtle art of benchmarking quantum machine learning models | arXiv:2403.07059 | QML benchmark | classical thắng; bỏ entanglement không hại | verified | abstract |
| L-009 | McClean et al. (2018). Barren plateaus in quantum neural network training landscapes. Nat. Commun. 9, 4812 | DOI 10.1038/s41467-018-07090-4 | trainability | | verified | metadata |
| L-010 | Grinsztajn, Oyallon, Varoquaux (2022). Why do tree-based models still outperform deep learning on typical tabular data? NeurIPS 35, 507–520 (track D&B: [UNVERIFIED]) | DOI 10.52202/068431-0037 | tabular | baseline mạnh | **corrected** (tiêu đề có "typical") | metadata |
| L-011 | Hollmann et al. (2025). Accurate predictions on small data with a tabular foundation model. Nature 637, 319–326 | DOI 10.1038/s41586-024-08328-6 | tabular FM | TabPFN (nhãn "v2" chưa kiểm) | verified | metadata |
| L-012 | Lou, Caruana, Gehrke, Hooker (2013). Accurate intelligible models with pairwise interactions. KDD '13, 623–631 | DOI 10.1145/2487575.2487579 | interaction | GA2M/EBM, FAST | verified | metadata |
| L-013 | Nori, Jenkins, Koch, Caruana (2019). InterpretML: A Unified Framework for Machine Learning Interpretability | arXiv:1909.09223 | EBM | | verified | metadata |
| L-014 | Agarwal et al. (2021). Neural Additive Models. NeurIPS 2021 | arXiv:2004.13912 | additive NN | | verified | metadata |
| L-015 | Friedman, Popescu (2008). Predictive learning via rule ensembles. Ann. Appl. Stat. 2(3), 916–954 | DOI 10.1214/07-AOAS148 | interaction measure | H-statistic | verified | metadata |
| L-016 | Hooker (2007). Generalized Functional ANOVA Diagnostics for High-Dimensional Functions of Dependent Variables. JCGS 16(3), 709–732 | DOI 10.1198/106186007X237892 | functional ANOVA | | verified | metadata |
| L-017 | Tsang, Cheng, Liu (2018). Detecting Statistical Interactions from Neural Network Weights. ICLR 2018 | arXiv:1705.04977 | interaction discovery | | verified | metadata |
| L-018 | Sundararajan, Dhamdhere, Agarwal (2020). The Shapley Taylor Interaction Index. ICML 2020, PMLR 119 | PMLR v119 | interaction attribution | | verified | metadata |
| L-019 | Cui et al. (2019). Class-Balanced Loss Based on Effective Number of Samples. CVPR 2019, 9260–9269 (CVF pages [UNVERIFIED]) | DOI 10.1109/CVPR.2019.00949 | imbalance | dùng trong gốc | verified | metadata |
| L-020 | Kapoor, Narayanan (2023). Leakage and the reproducibility crisis in machine-learning-based science. Patterns 4(9), 100804 | DOI 10.1016/j.patter.2023.100804 | integrity | | verified | metadata |
| L-021 | Varma, Simon (2006). Bias in error estimation when using cross-validation for model selection. BMC Bioinformatics 7, 91 | DOI 10.1186/1471-2105-7-91 | nested CV | | verified | metadata |
| L-022 | Collins et al. (2024). TRIPOD+AI statement. BMJ 385, e078378 | DOI 10.1136/bmj-2023-078378 | reporting | | verified | metadata |
| L-023 | Nadeau, Bengio (2003). Inference for the Generalization Error. Machine Learning 52(3), 239–281 | DOI 10.1023/A:1024068626366 | statistics | corrected t | verified | metadata |
| L-024 | McDermott, Forsyth (2016). Diagnosing a disorder in a classification benchmark. Pattern Recognit. Lett. 73, 41–43 | DOI 10.1016/j.patrec.2016.01.004 | dataset validity | nội dung "BUPA target misuse" [UNVERIFIED] | verified (metadata) | metadata |
| L-025 | Hoffmann, Bietenbeck, Lichtinghagen, Klawonn (2018). Using machine learning techniques to generate laboratory diagnostic pathways—a case study. J. Lab. Precis. Med. 3, 58 | DOI 10.21037/jlpm.2018.06.01; UCI 571 | dataset | HCV | verified | metadata |
| L-026 | Rahaman et al. (2019). On the Spectral Bias of Neural Networks. ICML 2019, PMLR 97 | arXiv:1806.08734 | spectral bias | H-S03 | verified | metadata |
| L-027 | Tancik et al. (2020). Fourier Features Let Networks Learn High Frequency Functions in Low Dimensional Domains. NeurIPS 2020 | arXiv:2006.10739 | Fourier features | | verified | metadata |
| L-028 | Table 1 paper gốc (ILPD baselines): Quadir/Md 2023; Amin 2023; Alyasin & Ata 2024; Kumar & Thakur 2021; Safriandono 2024 — **[UNVERIFIED]**; Donaire → L-030 | — | ILPD baselines | P3.6 | partial | — |

## B. Bổ sung từ P3.4/P3.6 (2026-12-09)

| ID | Trích dẫn | Identifier | Vai trò | Trạng thái | Đã đọc |
|---|---|---|---|---|---|
| L-029 | Nguyen, Dinh, Pham (2026). KQML-Liver (paper được tái kiểm) | arXiv:2611.15241 v1 | đối tượng tái kiểm; ref [7] trích Donaire **sai** (DOI …2025.109327 không tồn tại) | verified | full-grep |
| L-030 | Donaire, Ortega, Orts, Martín Garzón, Filatovas (2026). A hybrid quantum-classical approach for liver disease detection using quantum machine learning. EAAI 164, 113240. CC BY-NC 4.0; code github.com/LauraMDonaire/QML-Liver @ e50928c | DOI 10.1016/j.engappai.2025.113240 | **nguồn Table 8** (Q-07); tiêu chí = test records misclassified across 10 runs; code có train/test overlap 100/146 (F-008) | verified | full |
| L-031 | Thabet, Monbroussou, Mamon, Landman (2026). npj Quantum Inf. 12:81 | DOI 10.1038/s41534-026-01217-y; arXiv:2411.04940 | gần nhất với Prop-1: encoding của preprocessing g(x) bất kỳ → khai triển chuỗi, RFF-dequantizable | verified | full-grep |
| L-032 | Monbroussou et al. (2026). (review hybrid QNN) | arXiv:2608.01194 | footnote [112]: preprocessing cổ điển vẫn cho truncated series | verified | full-grep |
| L-033 | Yu, Yao, Li, Wang (2022). NeurIPS 35, 27810–27823 (tiêu đề đầy đủ: chép từ nguồn khi trích) | arXiv:2205.07848 | single-qubit ↔ partial Fourier series | verified | abstract |
| L-034 | Poppel et al. (2026) | arXiv:2610.21778 | 1 qubit, E re-uploads = mọi trig-poly thực bậc E bị chặn bởi 1 (đúng lớp hàm Prop-1) | verified | abstract |
| L-035 | Jiang, Huang, Chen, Goan (2025). (QVAF / DARUAN, QKAN) | arXiv:2509.14026 | re-upload 1 qubit làm activation KAN; tự nhận "classically simulable" | verified | abstract + full-grep |
| L-036 | Sharma et al. (2025). QuIRK | arXiv:2510.08650 | KAN với single-qubit re-uploading; "classically tractable" | verified | abstract |
| L-037 | Jaderberg et al. (2024). PRA 109, 042421 (trainable-frequency feature maps) | arXiv:2309.03279 | preprocessing tuyến tính trainable trong generator | verified | abstract |
| L-038 | Kordzanganeh, Kosichkina, Melnikov (2023). Intell. Comput. 2, 0028 (parallel hybrid MLP ∥ VQC) | arXiv:2303.03227 | Fourier view cho hybrid song song | verified | abstract |
| L-039 | Jahin et al. (2025). KACQ-DCNN. Comput. Biol. Med. | DOI 10.1016/j.compbiomed.2025.110976; arXiv:2410.07446 | KAN ∥ VQC chẩn đoán bệnh tim — tương tự y khoa gần nhất | verified | abstract |
| L-040 | Mancilla, Tagliani (2026). The Fourier Wall | arXiv:2607.15815 | lập luận Fourier vì sao QML thua trên tabular | verified | abstract |
| L-041 | Freinberger, Moser (2026) | arXiv:2601.04732 | HQNN y khoa: thay lớp cổ điển bằng QNN thường giảm metric | verified | abstract |
| L-042 | Gillani et al. (2026) | arXiv:2608.18155 | "quantum-attribution audit" (parameter-matched classical controls) | verified | abstract |
| L-043 | Chen et al. (2026) | arXiv:2611.10801 | ablation circuit trained/frozen/absent + surrogate | verified | abstract |
| L-044 | Raubitzek, Mallinger (2023). Entropy 25(7) | DOI 10.3390/e25070992 | QML trên ILPD (theo mô tả của L-030) | [UNVERIFIED] nội dung | none |
| L-045 | Xu et al. (2024). FourierKAN | arXiv:2406.01034 | KAN với cạnh chuỗi Fourier — KQML ≡ KAN + 1 cạnh Fourier ở đầu ra | verified | metadata |

Danh sách đầy đủ các paper "quantum KAN" 2024–2026 (Ivashkov QKAN, Daskin, VQKAN-family, QuKAN, QCPIKAN, …): `P3_VERIFICATION_2026-12-09.md` §C.3.

## Không truy cập được (2026-12-09)
DBLP (bot challenge), Semantic Scholar (429), OpenReview note API, SCImago (→ EAAI Q1 **[UNVERIFIED]**), Google Scholar (không dùng). Tìm kiếm phủ bằng arXiv API + Crossref + OpenAlex; có thể bỏ sót bài dùng thuật ngữ khác.

## Trục tìm kiếm còn mở (P3.2)
Interaction-aware QML encodings; entanglement topology ↔ interaction structure (Conj-2 novelty); light-cone bounds cho PQC; ILPD re-evaluation studies; QML on clinical tabular (diabetes, heart).
