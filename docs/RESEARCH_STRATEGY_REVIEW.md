# Adversarial Strategy Review (mục 19.4)

Ba góc nhìn: **Researcher** (giá trị), **Skeptic** (vì sao thất bại), **Reviewer** (Q1 có tin không). Đây là phản biện do agent mô phỏng, không thay thế chuyên gia thật.

## Strategy A — Method-driven
| Câu hỏi | Trả lời |
|---|---|
| Vì sao có thể thất bại? | Bằng chứng hiện có (PF-01/02/04) không cho thấy PQC đóng góp; xây IQ-KAN là đặt cược vào giả định chưa kiểm chứng. Tabular SOTA khó vượt. |
| Bỏ lỡ cơ hội nào? | Hiểu vì sao hybrid hoạt động/không; contribution lý thuyết; giá trị của negative results. |
| Nhiều thí nghiệm, ít contribution? | **Có** — design-space search rộng (HPO, biến thể) với ít hiểu biết. |
| Quá tập trung kiến trúc gốc? | **Có** — mặc định KAN+Quantum là trục. |
| Quá rộng? | Không; quá hẹp. |
| Tốn tài nguyên trước khi biết giá trị? | **Có** — benchmark/HPO lớn trước khi có tín hiệu. |
| Thiếu chiều sâu? | Lý thuyết mỏng; cơ chế giải thích hậu nghiệm. |
| Chiến lược khác giải quyết? | D làm sạch nền; B kiểm tra cơ chế trước khi xây. |
**Kết luận**: không chọn làm chiến lược chủ đạo; giữ năng lực thiết kế cho Stage III.

## Strategy B — Discovery-driven
| Câu hỏi | Trả lời |
|---|---|
| Thất bại? | Hiện tượng tìm được đã biết (Fourier view, dequantization) → novelty thấp; synthetic không chuyển sang dữ liệu thực. |
| Bỏ lỡ? | Có thể không ra phương pháp → khó Q1 ở venue method; bỏ qua làm sạch nền (PF-03) nếu không ép thứ tự. |
| Nhiều thí nghiệm ít contribution? | Có nguy cơ khi exploratory không có gate. |
| Anchoring? | Thấp. |
| Quá rộng? | **Có nguy cơ** — "hiểu hybrid models" là không gian lớn. |
| Tài nguyên? | Rẻ. |
| Thiếu chiều sâu? | Có thể nếu chỉ quan sát, không lý thuyết. |
| Giải pháp từ chiến lược khác? | D cung cấp nền; E cung cấp hình thức hoá; A chuyển insight thành method. |

## Strategy C — Hybrid adaptive
| Câu hỏi | Trả lời |
|---|---|
| Thất bại? | Phân tán: nhiều track nông; thrashing do điểm information gain chủ quan. |
| Bỏ lỡ? | Câu chuyện khoa học thống nhất; thứ tự logic (nền → cơ chế → method). |
| Nhiều thí nghiệm ít contribution? | **Có** — rủi ro cao nhất ở mục này cùng A. |
| Anchoring? | Trung bình. |
| Quá rộng? | **Có**. |
| Tài nguyên? | Overhead quản lý lớn, khó handoff. |
| Giải pháp? | Giữ cơ chế phân bổ của C nhưng **chỉ trong một stage có trục cố định** và gate cứng giữa stage. |

## Strategy D — Evidence-first
| Câu hỏi | Trả lời |
|---|---|
| Thất bại? | Kết quả "mọi thứ ≈ LR" đúng nhưng ít mới → reject vì novelty. |
| Bỏ lỡ? | Đóng góp phương pháp/lý thuyết; mục tiêu tối thượng. |
| Nhiều thí nghiệm ít contribution? | Có thể (benchmark lớn). |
| Anchoring? | Thấp với kiến trúc, nhưng anchoring vào *công trình gốc* như đối tượng. |
| Quá rộng? | Không. |
| Thiếu chiều sâu? | **Có** — lý thuyết/cơ chế mỏng. |
| Rủi ro đặc thù | PF-03 làm việc tái đánh giá nhạy cảm với nhóm tác giả → cần minh bạch và đồng thuận (Q-01). |
| Giải pháp? | Dùng D như Stage I bắt buộc nhưng có thời hạn, rồi chuyển sang B/E. |

## Strategy E — Theory-first
| Câu hỏi | Trả lời |
|---|---|
| Thất bại? | Kết quả trùng prior art (Fourier PQC, classical surrogates, light-cone arguments) hoặc tầm thường. |
| Bỏ lỡ? | Hiện tượng thực nghiệm không lường trước; giá trị biomedical. |
| Anchoring? | Vào hình thức toán học ban đầu. |
| Thiếu bằng chứng thực nghiệm? | **Có**. |
| Rủi ro đặc thù | Chứng minh do agent tạo có thể sai — cần kiểm tra số + xem xét độc lập. |
| Giải pháp? | Theory là một track (T-THEORY), mỗi proposition phải có dự đoán kiểm chứng trên synthetic. |

## Strategy S — Staged synthesis (tự phản biện chiến lược được đề xuất)
| Câu hỏi | Trả lời & biện pháp |
|---|---|
| Vì sao có thể thất bại? | (1) Stage I kéo dài → hết động lực/thời gian. *Biện pháp*: timebox Stage I (≤ 25% ngân sách), G1 có điều kiện "đủ tốt", không "hoàn hảo". (2) Trục "interaction" không có tín hiệu trên dữ liệu thực. *Biện pháp*: P4 bắt buộc tìm dataset có bằng chứng interaction (kiểm tra GA2M/EBM pairwise gain trước); kịch bản β/γ. (3) Prior art làm T-THEORY mất novelty. *Biện pháp*: P3 kiểm tra novelty của các proposition **trước** khi đầu tư; G1 điều kiện N1. |
| Bỏ lỡ cơ hội? | Hướng không-quantum (vd. tabular foundation models + KAN) — *biện pháp*: P5 bắt buộc một lượt divergent idea generation ngoài trục; RESEARCH_STRATEGY_EVOLUTION cho phép pivot. |
| Nhiều thí nghiệm ít contribution? | Kiểm soát bằng ưu tiên information gain + hypothesis phân biệt; cấm benchmark lớn trước G3. |
| Quá tập trung kiến trúc gốc? | KQML-Liver chỉ là case study; dequantization ladder có thể loại bỏ quantum hoàn toàn (β). |
| Quá rộng? | Trục RQ\* cố định; track mới chỉ mở qua Decision Log. |
| Tốn tài nguyên trước khi biết giá trị? | Stage II dùng synthetic + simulator nhỏ; benchmark lớn chỉ ở Stage IV. |
| Thiếu chiều sâu? | T-THEORY + P9 mechanistic understanding; nhưng nếu kịch bản γ xảy ra, chiều sâu giảm — đây là rủi ro chấp nhận có ý thức. |
| Điểm yếu người thiết kế có thể bỏ qua | (a) **Thiên vị tự đánh giá**: S được chấm sau khi thấy A–E. (b) Phụ thuộc vào câu trả lời của người dùng về PF-03. (c) Phân tích dequantization cho mạch nhiều qubit có thể đắt nếu dùng exact Fourier; cần giới hạn qubit. (d) Tạp chí Q1 biomedical có thể đòi external validation lâm sàng mà dataset công khai không đáp ứng. |
