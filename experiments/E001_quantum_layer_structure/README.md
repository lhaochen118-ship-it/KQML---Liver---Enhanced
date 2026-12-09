# E001 — Cấu trúc tầng lượng tử thực thi của KQML-Liver

- Phase: P1 (sơ bộ). Liên quan: PF-01, PF-02, Prop-1, F-001, H-S01, H-S03.
- Câu hỏi: tầng lượng tử *đã chạy* (n_qubits = 1, QAOAEmbedding 13 layers, BasicEntanglerLayers 2 layers) thực hiện lớp hàm nào?
- Phương pháp: khai triển tape PennyLane, đếm cổng; FFT của ⟨Z⟩(z) trên 256 điểm/chu kỳ với 5 bộ tham số ngẫu nhiên.
- Chạy (env pinned): `python experiments/E001_quantum_layer_structure/quantum_layer_structure.py`
- Kết quả (`results.json`): 16 RX + 13 RY, 0 cổng 2-qubit, 14 cổng mã hoá dữ liệu; tần số khác 0 lớn nhất = 14; hệ số trên bậc 14 ≤ 1.3e-16.
- Giới hạn: kiểm tra với tham số ngẫu nhiên, không với trọng số đã huấn luyện (không có checkpoint gốc) — kết luận cấu trúc không phụ thuộc tham số.
