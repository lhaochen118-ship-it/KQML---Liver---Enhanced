# Research Risk Register

Thang: Xác suất (L/M/H) × Tác động (L/M/H). Cập nhật tại mỗi gate.

| ID | Rủi ro | P | I | Dấu hiệu sớm | Giảm thiểu | Phương án khi xảy ra | Owner/Phase |
|---|---|---|---|---|---|---|---|
| R-01 | 18 dòng bị loại không có tiêu chí (PF-03) làm kết quả gốc và mọi so sánh với nó không hợp lệ | H | H | đã xảy ra | Hỏi người dùng (Q-01); chạy cả hai nhánh ở P2.2; dùng dữ liệu đầy đủ (chỉ dedup có tiêu chí) làm mặc định | Báo cáo minh bạch; không dùng số gốc làm baseline | P2 |
| R-02 | Không tái lập được kết quả gốc (khác Python 3.10, nondeterminism pykan/pennylane) | M | M | sai lệch confusion matrix | pinned env; seed mọi RNG; nhiều seed | Ghi sai lệch, dùng phân phối nhiều seed | P2 |
| R-03 | Novelty: phân tích Fourier/dequantization PQC đã được nghiên cứu nhiều; Quantum-KAN có thể đã có biến thể tương tự | H | H | P3 tìm thấy công trình trùng | Novelty check sớm (P3.4) là điều kiện N1; định vị contribution vào giao điểm KAN × interaction × clinical tabular | Trigger T1: tái chọn trục | P3 |
| R-04 | Quantum không mang lại lợi ích nào (kịch bản γ/β) | H | M | M1/M3 cho thấy surrogate ≡ PQC | Cây kết quả α/β/γ định trước | Đi nhánh β/γ, viết trung thực | P6–G2 |
| R-05 | Dữ liệu liver ít tín hiệu interaction → trục T-INT không chuyển sang dữ liệu thật | M | H | P4.2 interaction screening yếu | Tìm dataset giàu interaction; dùng tabular tổng quát | Trigger T2 | P4 |
| R-06 | Synthetic benchmark thiên vị phương pháp đề xuất | M | H | chỉ có task có lợi | Bắt buộc adversarial tasks; thiết kế trước khi có method; reviewer simulation | Bổ sung task, báo cáo | P4 |
| R-07 | Overfitting/test reuse trên dataset nhỏ | M | H | kết quả dao động mạnh giữa seed | nested CV; vùng confirmatory khoá | Lập vùng confirmatory mới | Mọi phase |
| R-08 | Chi phí simulator tăng mũ theo qubit | M | M | thời gian/run tăng | giới hạn m ≤ 10–12; simulator vector hoá | Thu hẹp phạm vi qubit, ghi limitation | P6, P8 |
| R-09 | Chứng minh do agent tạo sai | M | H | counterexample số | kiểm tra số, tìm counterexample, review độc lập | Đánh dấu refuted/conjecture | P6 |
| R-10 | Citation sai/không tồn tại | M | H | ID không phân giải | `[UNVERIFIED]` đến khi xác minh; kiểm tra DOI/arXiv | Loại citation | P3, P13 |
| R-11 | Xung đột với paper ACIVS đang review (overlap, duplicate submission) | M | M | — | Q-05; định vị Enhanced là extended/new work; disclosure | Điều chỉnh phạm vi | P13 |
| R-12 | Phân tán nhiều track, không track nào đủ sâu | M | H | nhiều iteration không finding | trục RQ\* cố định; gate track; ≤ 3 track | Simplify/Pause track | P7 |
| R-13 | Mất tri thức khi đổi agent/chat | M | M | state không cập nhật | KB trong repo; cập nhật sau mỗi step; handoff protocol | Khôi phục từ git history | Liên tục |
| R-14 | Container bị thu hồi, mất công việc chưa push | M | M | — | commit/push sau mỗi deliverable | — | Liên tục |
| R-15 | Venue Q1 biomedical đòi external clinical validation không có trong dữ liệu công khai | M | M | P13.3 | chọn venue phù hợp contribution (ML/QML/XAI method vs clinical) | Định vị lại contribution | P13 |
| R-16 | License/điều kiện dữ liệu không cho phép dùng/phân phối | L | M | P4.1 audit | kiểm tra license từng dataset; không phân phối nếu không được phép (chỉ manifest) | Loại dataset | P4 |
