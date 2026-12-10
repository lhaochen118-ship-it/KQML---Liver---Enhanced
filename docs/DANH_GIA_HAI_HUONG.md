# Đánh giá tóm tắt hai hướng phát triển KQML-Liver-Enhanced

*Ngày: 2026-12-10. Viết cho người đọc không chuyên sâu. Thuật ngữ kỹ thuật giữ tiếng Anh.*

> Bản sao trên nhánh `claude/brave-archimedes-ffum21`. Gói ZIP đầy đủ + mục lục nằm ở nhánh `claude/zip-handoff-p55r11`.

## Hai hướng là gì?

Hai hướng cùng xuất phát từ một bài báo gốc. **KQML-Liver** (arXiv 2611.15241) ghép một mạng KAN với một mạch lượng tử (PQC) để phân loại bệnh gan trên bộ dữ liệu ILPD (583 bệnh nhân). Bài báo tuyên bố mô hình lai lượng tử vượt các mô hình cổ điển.

| | **Hướng A: nhánh ZIP** (chat độc lập) | **Hướng B: nhánh repo** (`claude/happy-thompson-819fjn`) |
|---|---|---|
| Nơi lưu | Nhánh `claude/zip-handoff-p55r11` | Nhánh `claude/happy-thompson-819fjn`; `main` là một nhánh con khác, dừng sớm ở P2.5 |
| Master Prompt | V3.3 | V3.2 |
| Tiến độ | P0 → P5.5-RP Round 11 | P0 → P8 vòng 1 |
| Số lượng | 165 findings, 84 hypotheses, 87 ideas | 16 findings (F-001..F-016), 19 negative results, thí nghiệm E000–E050 |
| Gate | **G6 chưa qua**: chưa có phương pháp nào được chốt | **G1 ✅, G2 = β**; P8 vòng 1 chưa có ứng viên qua |
| Câu hỏi nghiên cứu hiện tại | Không cố định: mỗi round thử một chủ đề AI khác nhau | Cố định (RQ\*): phần lượng tử có tạo lợi thế mà mô hình cổ điển cùng cấu trúc không làm được không? |
| Còn gắn với gan / lâm sàng? | Gần như không, từ R1 trở đi | Có: ILPD và 14 dataset y sinh |

## Cả hai cùng kết luận gì về bài báo gốc?

Đây là phần **đáng tin nhất**, vì hai hướng làm độc lập với nhau mà vẫn ra cùng kết quả:

1. **Phần "lượng tử" thực ra chỉ có 1 qubit, không có entanglement.** Bài báo mô tả mạch "2–3 qubit". Về toán học, mạch này tương đương một chuỗi Fourier lượng giác bậc ~14, tức là một hàm cổ điển. Hai hướng chứng minh cùng một điều theo hai cách: A sai số < 1e-14, B qua F-001/F-009.
2. **Mô hình cổ điển đơn giản không thua, thậm chí thắng.**
   - Hướng A (dev): Logistic Regression AUC 0.757, Random Forest 0.770.
   - Hướng B, trên đúng split gốc: LR đạt AUROC 0.815, KQML chỉ 0.700. Với cross-validation 5×5, LR vẫn vượt KQML rõ rệt (p_Holm ≈ 0.01).
3. **18 dòng dữ liệu bị loại thủ công** trước khi chia train/test. Hầu hết là ca âm khó, nên kết quả đẹp lên.
   - Hướng B truy ra nguồn: danh sách 18 dòng lấy từ lỗi phân loại trên test set của một bài khác. Bài gốc lại trích DOI sai.
4. **Con số gốc che giấu điểm yếu.** Accuracy 0.82, nhưng Recall = 1.0 và Specificity = 0.33. Mô hình gần như đoán "có bệnh" cho mọi bệnh nhân.
5. **Class weighting (ENS) có lỗi hoặc gần như không tác dụng.** Cả hai hướng đều phát hiện.
6. **Tái lập.** Hướng B tái lập chính xác từng con số (TP81/FN0/TN10/FP20). Hướng A không dựng được môi trường gốc (thiếu PyKAN/PennyLane), nên chỉ tái lập bằng surrogate.

➡️ **Kết luận chung: bài báo gốc không chứng minh được lợi ích của lượng tử.** Đây là kết quả chắc chắn nhất của cả dự án.

## Hướng A (ZIP): "tìm đột phá ở bất cứ đâu"

**Đã làm gì:**
- Sau khi kết luận phần lượng tử vô ích, hướng A thử lần lượt nhiều ý tưởng phương pháp mới, theo thứ tự:
  - P3–P5.2: identifiability và cấu trúc;
  - P5.3–P5.4: ordinal;
  - P5.5: "Radical Pivot" do người dùng duyệt, **bỏ ràng buộc gan/lâm sàng**.
- Trong P5.5, 11 round liên tiếp, mỗi round một chủ đề AI khác hẳn nhau: model merging, plasticity/NTK, test-time adaptation, noisy labels, missingness shift, conformal prediction, audit benchmark TabFSBench...
- Mọi phương pháp ứng viên đều **không qua** gate. Thường là không vượt baseline cổ điển, hoặc gain dưới ngưỡng 15%, hoặc trùng prior art.

**Điểm mạnh:**
- Kỷ luật kiểm chứng rất cao. Protocol được khóa trước khi chạy, mọi file có hash SHA-256 (gói tự kiểm tra 568/568 file), giữ protected holdout, ghi trung thực mọi thất bại.
- Phần audit bài gốc có giá trị thực.
- Có vài kết quả toán học/chẩn đoán nhỏ, ví dụ các phản ví dụ "hidden world" và Simpson.

**Điểm yếu:**
- **Trôi khỏi mục tiêu.** Từ R1 trở đi gần như không còn dữ liệu gan; các round dùng Digits/Wine/synthetic.
- **Phân tán.** Khoảng 15 lần đổi hướng, mỗi lần chỉ là một screen nhỏ (5–16 seeds), nên không lần nào tích lũy thành đóng góp.
- Ngưỡng 15% đặt khá tùy ý. Số "findings" bị phình lên (165), nhiều mục chỉ là chẩn đoán phụ.
- Tài liệu trạng thái (RESEARCH_STATE, CHANGELOG) dồn lịch sử chồng lên nhau, khó đọc. Prior art chủ yếu ở mức abstract.
- Bị chặn hạ tầng: không clone được code/data official (DNS), chưa xác minh được Kaggle.
- Chính hướng A đã tự đề nghị **tạm dừng** các screen giá trị thấp từ R10.

## Hướng B (repo): "kiểm chứng kỹ một câu hỏi"

**Đã làm gì:**
- Giữ một câu hỏi xuyên suốt: *lượng tử có thật sự mang lại gì không?* Câu hỏi này được đào sâu theo ba hướng:
  - **Lý thuyết.** Định lý "light cone": tập tương tác mà PQC biểu diễn được đúng bằng các lân cận trên đồ thị entangler. Định lý đã được chứng minh, có hai lượt review, và kiểm bằng số với 0/2280 vi phạm.
  - **Thực nghiệm synthetic (E040–E047).** Topology mạch khớp với cấu trúc dữ liệu giúp PQC, nhưng **mô hình cổ điển "song sinh" cùng cấu trúc luôn ≥ PQC**.
  - **Thực nghiệm thật (E044).** Trên 5 dataset y sinh, PQC 1 qubit ≈ FourierLink cổ điển (0/60 khác biệt có ý nghĩa).
- Từ đó kết luận **G2 = β**: không có phương pháp lai lượng tử vượt trội.
- P8 vòng 1 thử hai mô hình cổ điển lấy cảm hứng lượng tử (LCAM, AFLR). Cả hai **không qua** sàng lọc; LR vẫn mạnh nhất ở 3/4 dataset.
- Hạ tầng mạnh:
  - orchestrator chạy song song local và Kaggle CPU (16 tài khoản);
  - kết quả trên Kaggle trùng kết quả local tới 1e-6;
  - đã đóng băng pre-registration v1.0;
  - giữ nguyên vùng dữ liệu confirmatory, chưa ai chạm vào.

**Điểm mạnh:**
- Tập trung và tích lũy: mỗi thí nghiệm trả lời tiếp câu hỏi của thí nghiệm trước.
- Có kết quả lý thuyết đã chứng minh, kèm kiểm chứng số.
- Bám dữ liệu y sinh thật.
- Kiểm soát so sánh công bằng: cùng ngân sách tuning giữa các arm, nested CV, hiệu chỉnh Holm.

**Điểm yếu:**
- Vẫn chưa có phương pháp mới nào thắng. Dữ liệu y sinh uy tín gần như cộng tính, nên LR khó bị vượt.
- Nhiều kết quả cơ chế chỉ trên synthetic, còn ở mức exploratory. RQ\*-1q mới đóng "về thực chất", chưa đóng chính thức vì TOST thiếu power.
- Novelty lý thuyết ở mức trung bình. Có rủi ro chồng lấn với một paper đang review (ACIVS 2026).
- **Bản thân repo có hai nhánh phân kỳ.** `main` dừng ở P2.5 nhưng có thêm E014; nhiều mã ID bị trùng mà khác nghĩa với happy-thompson (F-010..012, D-015..019, E020/021). Câu hỏi có merge hay không (Q-02) vẫn chờ người dùng quyết.

## So sánh nhanh

| Tiêu chí | Hướng A (ZIP) | Hướng B (repo) |
|---|---|---|
| Độ tin cậy của audit bài gốc | Cao (surrogate) | **Rất cao** (tái lập chính xác) |
| Tính tập trung | Thấp (nhiều pivot) | **Cao** (một RQ xuyên suốt) |
| Kết quả lý thuyết | Vài chẩn đoán nhỏ | **Định lý light-cone đã chứng minh** |
| Bám bài toán gan / y sinh | Thấp | **Cao** |
| Độ rộng khám phá | **Rộng** (11 chủ đề AI) | Hẹp |
| Kỷ luật hash / gate / negative results | **Rất cao** | Cao |
| Hạ tầng chạy thí nghiệm | Chỉ CPU local, Kaggle chưa xác minh | **Orchestrator + Kaggle đã chạy thật** |
| Phương pháp mới vượt trội | Không | Không |
| Dễ đọc / dễ tiếp tục | Trung bình (state chồng lớp) | Khá (nhưng phải xử lý phân kỳ với `main`) |

## Nhận định và khuyến nghị

1. **Chưa hướng nào có "phương pháp mới vượt trội".** Mục tiêu bài Q1/A* với phương pháp mới hiện chưa có cơ sở ở cả hai hướng.
2. **Sản phẩm khả thi nhất: một bài báo kiểu "kiểm chứng trước khi tuyên bố"** (audit + dequantization). Nội dung:
   - audit tái lập KQML-Liver: 1 qubit tương đương Fourier, 18 dòng bị loại, specificity 0.33, LR thắng;
   - lý thuyết light-cone;
   - chứng nhận bằng "twin" cổ điển: mô hình cổ điển cùng cấu trúc ≥ PQC.

   **Hướng B là nền tảng tốt hơn** cho bài báo này. Hướng A đóng góp thêm bằng chứng audit độc lập, nhờ đó kết luận về bài gốc vững hơn.
3. **Hướng A nên được lưu trữ như một kho bằng chứng âm (negative results).** Không nên tiếp tục các round screen ngẫu nhiên. Đây cũng là khuyến nghị của chính hướng A từ R10. Chỉ nên mở lại khi có code/data official chạy được và một khoảng trống nghiên cứu cụ thể.
4. **Việc cần người dùng quyết:**
   - Chọn hướng chính. Đề xuất: lấy B (happy-thompson) làm gốc.
   - Xử lý phân kỳ `main` ↔ happy-thompson (Q-02).
   - Với B: chọn P8 vòng 2 hay chuyển sang kịch bản γ. Agent trước khuyến nghị γ.
   - Có trích dẫn hoặc gộp phần audit độc lập của A vào bài báo hay không.

*Nguồn:*
- Hướng A: `KQML-Liver-Enhanced-Handoff/RESEARCH_STATE.md`, `19_phase_reports/`, `17_claim_evidence/`, `13_results/test_metrics.json`, `23_transfer/HO_SO_CHUYEN_GIAO.md`.
- Hướng B: `RESEARCH_STATE.md`, `claims/CLAIM_EVIDENCE_MATRIX.md`, `reports/BASELINE_VERIFICATION_REPORT.md`, `reports/G2_GATE_REVIEW.md`, `handoff/PHU_LUC_DAY_DU.md` trên nhánh `claude/happy-thompson-819fjn`.

Đây là đánh giá tổng hợp từ tài liệu của hai hướng; không có thí nghiệm mới nào được chạy cho bản đánh giá này.
