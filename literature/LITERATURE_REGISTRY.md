# Literature Registry (seed)

> **Tất cả mục dưới đây là `[UNVERIFIED]`**: liệt kê từ kiến thức nền của agent để định hướng tìm kiếm ở P3; chưa mở nguồn để xác minh ID, năm, nội dung. **Không được trích dẫn trong paper trước khi P3.1 xác minh.**
> Trường "Đã đọc": none / abstract / full.

| ID | Công trình (tác giả, năm, venue/ID dự kiến) | Trục | Liên quan | Đã đọc |
|---|---|---|---|---|
| L-001 | Liu et al., 2024, "KAN: Kolmogorov–Arnold Networks", arXiv:2404.19756 | KAN | nền tảng KAN, pykan | none |
| L-002 | Liu et al., 2024, "KAN 2.0", arXiv:2408.10205 | KAN | KAN cho khoa học, multiplication nodes | none |
| L-003 | Yu et al., 2024, "KAN or MLP: A Fairer Comparison", arXiv:2407.16674 | KAN | baseline công bằng KAN vs MLP | none |
| L-004 | Schuld, Sweke, Meyer, 2021, "Effect of data encoding on the expressive power of variational QML models", Phys. Rev. A 103, 032430 | QML function class | PQC = Fourier series; cơ sở PF-02 | none |
| L-005 | Pérez-Salinas et al., 2020, "Data re-uploading for a universal quantum classifier", Quantum 4, 226 | QML | re-uploading 1 qubit | none |
| L-006 | Schreiber, Eisert, Meyer, 2023, "Classical surrogates for quantum learning models", PRL 131, 100803 | dequantization | surrogate cổ điển | none |
| L-007 | Landman et al., 2022, "Classically approximating variational QML with random Fourier features", arXiv:2210.13200 | dequantization | RFF surrogate | none |
| L-008 | Bowles, Ahmed, Schuld, 2024, "Better than classical? The subtle art of benchmarking QML models", arXiv:2403.07059 | QML benchmark | QML thường thua baseline đơn giản | none |
| L-009 | McClean et al., 2018, "Barren plateaus in quantum neural network training landscapes", Nat. Commun. 9, 4812 | trainability | | none |
| L-010 | Grinsztajn, Oyallon, Varoquaux, 2022, "Why do tree-based models still outperform deep learning on tabular data?", NeurIPS D&B | tabular | baseline mạnh | none |
| L-011 | Hollmann et al., 2025, "Accurate predictions on small data with a tabular foundation model", Nature (TabPFN v2) | tabular FM | baseline small-data | none |
| L-012 | Lou, Caruana, Gehrke, Hooker, 2013, "Accurate intelligible models with pairwise interactions", KDD (GA2M) | interpretable/interaction | EBM baseline | none |
| L-013 | Nori et al., 2019, "InterpretML", arXiv:1909.09223 | EBM | | none |
| L-014 | Agarwal et al., 2021, "Neural Additive Models", NeurIPS | additive NN | | none |
| L-015 | Friedman & Popescu, 2008, "Predictive learning via rule ensembles" (H-statistic), Ann. Appl. Stat. | interaction measure | | none |
| L-016 | Hooker, 2007, "Generalized functional ANOVA diagnostics…", JCGS | functional ANOVA | identifiability của interaction | none |
| L-017 | Tsang, Cheng, Liu, 2018, "Detecting statistical interactions from neural network weights", ICLR | interaction discovery | | none |
| L-018 | Sundararajan, Dhamdhere, Agarwal, 2020, "The Shapley Taylor Interaction Index", ICML | interaction attribution | | none |
| L-019 | Cui et al., 2019, "Class-balanced loss based on effective number of samples", CVPR | imbalance | dùng trong gốc | none |
| L-020 | Kapoor & Narayanan, 2023, "Leakage and the reproducibility crisis in ML-based science", Patterns | integrity | | none |
| L-021 | Varma & Simon, 2006, "Bias in error estimation when using cross-validation for model selection", BMC Bioinformatics | nested CV | | none |
| L-022 | Collins et al., 2024, "TRIPOD+AI statement", BMJ | reporting | | none |
| L-023 | Nadeau & Bengio, 2003, "Inference for the generalization error", Machine Learning | statistics | corrected t-test | none |
| L-024 | McDermott & Forsyth, 2016, "Diagnosing a disorder in a classification benchmark", Pattern Recognit. Lett. | dataset validity | BUPA target misuse | none |
| L-025 | Hoffmann et al., 2018 (HCV data, UCI) — nguồn gốc dataset HCV | dataset | | none |
| L-026 | Rahaman et al., 2019, "On the spectral bias of neural networks", ICML | spectral bias | H-S03 | none |
| L-027 | Tancik et al., 2020, "Fourier features let networks learn high frequency functions…", NeurIPS | Fourier features | surrogate | none |
| L-028 | Các công trình trong Table 1 paper gốc: Quadir/Md et al. 2023; Amin et al. 2023; Alyasin & Ata 2024; Kumar & Thakur 2021; Safriandono et al. 2024; Donaire et al. 2025 | ILPD baselines | P3.6 | DOI có trong paper gốc |

## Trục tìm kiếm cần mở rộng ở P3.2
Quantum-KAN / variational quantum activation functions for KAN; quantum-enhanced KAN; Fourier-KAN (FourierKAN, Chebyshev/wavelet KAN); interaction-aware QML encodings; entanglement topology ↔ correlation/interaction structure; light-cone/causal-cone bounds cho PQC; dequantization của hybrid models; QML on clinical tabular (liver, diabetes, heart); ILPD re-evaluation studies.
