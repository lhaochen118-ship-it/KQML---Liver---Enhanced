# Research Strategy Comparison (mục 19.3)

Chiến lược so sánh: A Method-driven, B Discovery-driven, C Hybrid-adaptive, D Evidence-first, E Theory-first (`strategies/`), và S Staged synthesis (thiết kế sau so sánh).
Điểm 1–5, **cao hơn = tốt hơn** (tiêu chí 19: 5 = rủi ro thấp nhất). Điểm là **phán đoán chủ quan của agent**, có lý do bên dưới; không dùng tổng điểm làm căn cứ duy nhất.
Tái tạo: `python docs/strategies/scoring/strategy_scores.py` → `docs/strategies/scoring/strategy_scores_results.json`.

## 1. Ma trận

| # | Tiêu chí | A | B | C | D | E | S* |
|---|---|---|---|---|---|---|---|
| 1 | Tiềm năng contribution Q1 | 3 | 3 | 4 | 2 | 3 | 4 |
| 2 | Tiềm năng breakthrough | 3 | 3 | 3 | 1 | 4 | 3 |
| 3 | Khám phá hướng mới | 2 | 4 | 4 | 2 | 3 | 4 |
| 4 | Kiến trúc/thuật toán mới | 5 | 2 | 3 | 1 | 3 | 4 |
| 5 | Chiều sâu toán học | 2 | 3 | 3 | 1 | 5 | 4 |
| 6 | Khám phá cơ chế học | 2 | 5 | 4 | 2 | 4 | 5 |
| 7 | Phát hiện hiện tượng bất ngờ | 2 | 5 | 4 | 3 | 2 | 4 |
| 8 | Tổng quát hoá | 4 | 3 | 3 | 3 | 4 | 4 |
| 9 | Tận dụng công trình gốc | 4 | 4 | 4 | 5 | 3 | 5 |
| 10 | Kiểm chứng hypothesis | 3 | 4 | 4 | 5 | 3 | 5 |
| 11 | Chất lượng bằng chứng | 2 | 4 | 3 | 5 | 3 | 5 |
| 12 | Thích nghi kết quả âm | 1 | 4 | 4 | 5 | 3 | 5 |
| 13 | Tránh anchoring | 1 | 4 | 3 | 4 | 3 | 4 |
| 14 | Tránh local optimum | 2 | 3 | 4 | 2 | 3 | 4 |
| 15 | Hiệu quả compute | 2 | 4 | 3 | 4 | 5 | 4 |
| 16 | Hiệu quả thời gian | 2 | 3 | 2 | 5 | 3 | 3 |
| 17 | Song song hoá | 3 | 3 | 5 | 4 | 2 | 4 |
| 18 | Tái lập | 3 | 4 | 3 | 5 | 4 | 5 |
| 19 | Rủi ro (5 = thấp) | 1 | 3 | 3 | 4 | 2 | 4 |
| 20 | Thuyết phục reviewer | 2 | 3 | 3 | 4 | 3 | 4 |
| 21 | Ứng dụng thực tế | 4 | 2 | 3 | 4 | 1 | 3 |
| 22 | Chuyển giao đa agent | 4 | 3 | 2 | 5 | 3 | 4 |
| 23 | Tích luỹ/tái sử dụng tri thức | 3 | 4 | 4 | 4 | 4 | 5 |
| 24 | Mở rộng công trình tương lai | 3 | 4 | 4 | 2 | 4 | 5 |
| | **Trung bình (uniform)** | 2.63 | **3.50** | 3.42 | 3.42 | 3.21 | 4.21* |

\* S được thiết kế sau khi thấy điểm yếu A–E → điểm **thiên vị theo cấu trúc**; chỉ dùng để kiểm tra S không có điểm yếu nghiêm trọng mới, không để "chứng minh" S tốt nhất.

## 2. Cơ sở chấm (các điểm quyết định)
- **Bằng chứng audit chi phối**: PF-01/02/04 cho thấy PQC trong bản gốc không làm điều paper mô tả và mô hình thua LR. Chiến lược đặt cược sớm vào kiến trúc Quantum-KAN (A) bị trừ mạnh ở 11, 12, 13, 19.
- **D** cao nhất về evidence/reproducibility/handoff nhưng thấp ở novelty (2, 4, 5) — một mình không đạt mục tiêu tối thượng (mục 3 prompt).
- **B** cao ở cơ chế/hiện tượng; thấp ở method (4) và ứng dụng (21).
- **E** cao ở toán (5) và compute (15) nhưng rủi ro novelty (19 = 2) do prior art dày về Fourier PQC/dequantization.
- **C** cao ở song song/không local optimum nhưng thấp ở handoff (22) và thời gian (16) do overhead portfolio.

## 3. Sensitivity analysis của trọng số
| Hồ sơ trọng số | Thứ hạng A–E |
|---|---|
| uniform | B 3.50 > C 3.42 = D 3.42 > E 3.21 > A 2.63 |
| q1_value (×2: 1,2,4,5,6,11,20) | B 3.45 > C 3.39 > E 3.29 > D 3.16 > A 2.65 |
| risk_averse (×3: 11,12,15,16,18,19) | D 3.83 > B 3.56 > C 3.28 > E 3.25 > A 2.36 |
| ambition (×3: 2,3,4,5,7,24) | B 3.50 > C 3.44 > E 3.31 > D 2.83 > A 2.69 |

**Dirichlet(1) ngẫu nhiên 20 000 bộ trọng số**, tỉ lệ thắng trong A–E: B 38.5%, D 35.6%, C 20.4%, E 5.4%, A 0.1%.
**Leave-one-criterion-out**: người thắng chỉ dao động giữa B và D.

### Diễn giải
1. **Không có chiến lược đơn lẻ áp đảo**: B và D gần hoà, thứ hạng phụ thuộc trọng số → chọn một trong hai là quyết định *giá trị* (tham vọng vs an toàn), không phải dữ liệu.
2. B và D **bổ sung nhau** gần như hoàn hảo: điểm yếu của B (4, 16, 21, 22) là điểm mạnh của D và ngược lại (2, 3, 5, 6, 7, 24).
3. A gần như không bao giờ thắng — xác nhận rằng tiếp cận "build-then-benchmark" không phù hợp với trạng thái bằng chứng hiện tại; nhưng *năng lực thiết kế phương pháp* của A vẫn cần ở giai đoạn sau để đạt Q1 (tiêu chí 4).
4. E thắng ít nhưng là nguồn duy nhất của tiêu chí 5 ở mức 5 → nên là một track, không phải chiến lược chủ đạo.

→ Hệ quả thiết kế: kết hợp **D (nền) → B (lõi) + E (track) → A (hội tụ)** với cơ chế phân bổ của C trong giai đoạn khám phá = Strategy S. Phản biện S: `RESEARCH_STRATEGY_REVIEW.md`.

## 4. Rủi ro chưa định lượng được & phụ thuộc giữa tiêu chí
- Tiêu chí 1 phụ thuộc mạnh vào 11 và 20 (bằng chứng yếu → không thuyết phục reviewer → không Q1); chấm độc lập sẽ đếm trùng.
- Novelty (2, 3, 5) chưa được kiểm tra literature thực (Phase P3) → điểm có thể thay đổi; G1 có điều kiện tái chấm.
- Điều kiện xem xét lại ma trận: sau G1 (literature + re-baseline), sau G2.
