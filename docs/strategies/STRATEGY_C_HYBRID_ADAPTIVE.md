# Strategy C — Hybrid Adaptive Research

## 1. Triết lý
Không cam kết sớm. Duy trì **nhiều luồng song song** (literature-, theory-, method-, hypothesis-, phenomenon-, failure-, data-driven), cập nhật phân bổ tài nguyên mỗi vòng theo bằng chứng mới nhất (portfolio management).

## 2. Mục tiêu
- O-C1: Tối đa hoá xác suất tìm ra ít nhất một contribution mạnh, thay vì tối ưu một hướng.
- O-C2: Liên tục: Knowledge → Questions → Ideas → Hypotheses → Theory → Methods → Experiments → Findings → Knowledge.

## 3. Quy trình
Không tuyến tính. Chu kỳ **sprint** (đơn vị: 1 iteration ≈ 1 khung chat/agent session):
| Bước mỗi iteration | Nội dung |
|---|---|
| C-i.1 Portfolio review | trạng thái 5–7 track, bằng chứng mới |
| C-i.2 Information-gain scoring | ước lượng giá trị thông tin của thí nghiệm kế tiếp mỗi track |
| C-i.3 Allocation | chia ngân sách (vd. 50/30/20 exploit/explore/high-risk) |
| C-i.4 Execute | chạy thí nghiệm mỗi track được cấp ngân sách |
| C-i.5 Synthesize | findings, hypotheses mới, cross-track transfer |
| C-i.6 Decide | Continue/Refine/Expand/Combine/Simplify/Pivot/Pause/Reject per track |

Tracks khởi đầu: T1 re-baseline & benchmark; T2 mechanism/Fourier; T3 interaction discovery; T4 architecture; T5 theory; T6 datasets & generalization; T7 failure analysis.

```mermaid
flowchart TB
K[Knowledge base]-->Q[Questions]-->I[Ideas]-->H[Hypotheses]-->T[Theory]-->M[Methods]-->E[Experiments]-->F[Findings]-->K
F-->P[Portfolio review & allocation]-->E
```

## 4. Cơ chế
Mọi cơ chế (RQ, idea, hypothesis, method) đều có, nhưng được kích hoạt theo điểm information gain; cross-track transfer chủ động.

## 5. Decision gates
Gate mỗi iteration cho từng track; gate portfolio mỗi 3 iteration (cắt track kém nhất, mở track mới nếu có hiện tượng). Dừng khi một contribution đạt tiêu chí mục 17 với bằng chứng confirmatory.

## 6. Tài nguyên
Chi phí overhead quản lý cao; compute trung bình. Đòi hỏi KB rất kỷ luật.

## 7. Deliverables
Portfolio state per iteration; findings; method(s) tuỳ hướng thắng.

## 8. Contribution tiềm năng
Bất kỳ loại nào — phụ thuộc track thắng.

## 9. Ưu điểm
Linh hoạt, tránh local optimum, song song hoá tốt, chịu được kết quả âm.

## 10. Hạn chế, rủi ro, failure modes
- **Phân tán**: nhiều track nông, không track nào đủ sâu cho Q1.
- Information-gain scoring chủ quan; có thể dao động (thrashing).
- Khó chuyển giao giữa agent vì trạng thái phức tạp; dễ mất mạch câu chuyện khoa học.
- Không có "nền móng bắt buộc" — có thể xây track phương pháp trên baseline chưa sạch (PF-03/04).
- Failure mode: 10 iteration, 7 track, không track nào confirmatory.

## 11. Tận dụng & mở rộng
Tận dụng mọi khía cạnh KQML-Liver như input cho các track; mở rộng rộng nhất nhưng nông nhất nếu không kiểm soát.
