# Strategy D — Evidence-first / Falsification-first Research

## 1. Triết lý
Trước khi xây cái mới, **làm sạch và kiểm định nền**: tái lập, re-baseline, chuẩn hoá giao thức, cố gắng bác bỏ các claim hiện có. Contribution có thể là *giao thức đánh giá + benchmark + kết quả bác bỏ có hệ thống* cho hybrid QML/KAN trên dữ liệu lâm sàng dạng bảng. Phương pháp mới chỉ được phát triển nếu sống sót qua kiểm định.

## 2. Mục tiêu
- O-D1: Tái lập chính xác KQML-Liver; đo ảnh hưởng của từng lựa chọn (18-row removal, split, seed, threshold, epochs, feature pipeline).
- O-D2: Xây **giao thức leakage-free, pre-registered** (nested CV, nhiều seed, CI, kiểm định thống kê, calibration) và benchmark liver/y sinh đa dataset.
- O-D3: Đánh giá lại có hệ thống các mô hình QML/KAN được báo cáo trên ILPD và dataset tương tự; định lượng mức "inflation".
- O-D4: Phát biểu điều kiện cần để claim lợi thế quantum/KAN là hợp lệ.

## 3. Quy trình
| # | Phase | Nội dung | Output |
|---|---|---|---|
| D0 | Init | env pin, KB | repo |
| D1 | Exact reproduction | chạy notebook gốc, khớp số | Repro report |
| D2 | Perturbation audit | seeds × splits × 18-row on/off × threshold × epochs | Sensitivity report |
| D3 | Protocol design | pre-registration, metrics chính (AUROC, balanced acc, Brier) | Protocol doc |
| D4 | Dataset registry | ILPD, HCV, Hepatitis, Cirrhosis, … + audit | Dataset audit |
| D5 | Re-evaluation | KQML-Liver + baselines mạnh + các QML baseline | Benchmark |
| D6 | Literature inflation audit | so số báo cáo vs số tái lập | Audit table |
| D7 | Claims | claim-evidence | Matrix |
| D8 | Paper | "Benchmarking/re-evaluating hybrid QML for clinical tabular data" | Manuscript |

```mermaid
flowchart LR
D0-->D1-->D2-->D3-->D4-->D5-->D6-->D7-->D8
D2-.new artifact.->D3
```

## 4. Cơ chế
Hypotheses dạng bác bỏ: "lợi thế báo cáo của X biến mất dưới protocol P"; mọi claim được kiểm tra adversarial trước khi chấp nhận. Novelty chủ yếu ở protocol/benchmark và phạm vi đánh giá.

## 5. Decision gates
- GD1 (sau D2): xác định lượng biến thiên do artifact; nếu kết quả gốc không tái lập được → báo cáo trung thực, thảo luận với tác giả.
- GD2 (sau D5): nếu một hybrid model có lợi thế thật → chuyển sang nghiên cứu cơ chế (thành Strategy B/A); nếu không → paper benchmark/negative.

## 6. Tài nguyên
Thấp–trung bình (chủ yếu model nhỏ × nhiều seed). Ước lượng 40–150 CPU-giờ.

## 7. Deliverables
Repro report, sensitivity analysis, protocol, benchmark suite, audit table, manuscript.

## 8. Contribution tiềm năng
Benchmark & protocol có giá trị cộng đồng; negative results có hệ thống. Q1 khả thi ở venue chấp nhận reproducibility/benchmark studies, nhưng **tính mới phương pháp thấp**.

## 9. Ưu điểm
Bằng chứng mạnh nhất, tái lập cao, rủi ro thấp, dễ chuyển giao; bảo vệ dự án khỏi xây trên nền sai (PF-03/04 cho thấy rủi ro này là thật).

## 10. Hạn chế, rủi ro, failure modes
- Ít đột phá; reviewer có thể xem là "re-evaluation".
- Nhạy cảm quan hệ với nhóm tác giả gốc (PF-03) — cần minh bạch, đồng thuận.
- Không tạo kiến trúc/lý thuyết mới; không đáp ứng mục tiêu tối thượng nếu đứng một mình.
- Failure mode: benchmark lớn nhưng thông điệp "mọi thứ ≈ logistic regression" — đúng nhưng ít mới (đã có literature tương tự cho tabular DL và QML benchmarking).

## 11. Tận dụng & mở rộng
Tận dụng tối đa công trình gốc (tái lập, khôi phục dữ liệu); mở rộng sang chuẩn đánh giá của cả lĩnh vực nhỏ.
