# KQML-Liver-Enhanced — Nhánh ZIP độc lập (P5.5-RP Round 11, Master Prompt V3.3)

Nhánh này lưu **nguyên vẹn** gói chuyển giao ZIP từ một nhánh chat đã phát triển ý tưởng độc lập với nhánh repo.
Đây là nhánh **orphan**: không chung lịch sử git với `main` hay `claude/happy-thompson-819fjn`.

## Cấu trúc

```
README.md                       ← file này
MUC_LUC.md                      ← mục lục ĐẦY ĐỦ 569 file: lộ trình đọc, theo lớp thư mục, theo dòng thời gian
DANH_GIA_HAI_HUONG.md           ← đánh giá tóm tắt, so sánh hướng ZIP với hướng repo
tools/gen_index.py              ← script sinh MUC_LUC.md (kiểm tra không sót file)
KQML-Liver-Enhanced-Handoff/    ← nội dung ZIP, giữ nguyên byte-by-byte
  ├─ README_CHUYEN_GIAO.md, RESEARCH_STATE.md, EXECUTIVE_SUMMARY.md, ...   (điểm vào)
  ├─ 00_project_context … 09_datasets   (bối cảnh, kế hoạch, tri thức nền)
  ├─ 11_methods, 12_experiments          (phương pháp, thí nghiệm theo phase/round)
  ├─ 13_results … 18_decision_history    (kết quả, findings, negative, claims, quyết định)
  ├─ 19_phase_reports, 20_source_code    (báo cáo, notebook gốc)
  └─ 22_next_actions, 23_transfer        (việc tiếp theo, hồ sơ chuyển giao, snapshot lịch sử)
```

Thư mục đánh số 00–23 theo vòng đời nghiên cứu; không có số 10 và 21 vì bản gốc vốn không có.
Không di chuyển file nào, vì `HANDOFF_MANIFEST.json` ghi đường dẫn và SHA-256 của từng file. Thứ tự đọc và thứ tự thời gian xem trong `MUC_LUC.md`.

## Kiểm tra toàn vẹn

```bash
python KQML-Liver-Enhanced-Handoff/23_transfer/verify_handoff.py
# → Verified 568/568; missing=[]; mismatched=[]; extra=[]
```

- ZIP gốc: `KQML_Liver_Enhanced_Handoff_P55_RP_Round11_MasterPrompt_V3.3 (1).zip` (58,2 MB, 569 file), SHA-256 `5e20216c0985631ce26c1ff14a9b7b94a191ea22de8177861d0aae8500d6d335`.
- Số file trên nhánh: 569 = 569 file trong ZIP.

## Trạng thái của hướng này
P5.5-RP Round 11 hoàn tất; 165 findings, 84 hypotheses, 87 ideas; **G6 NOT PASSED**. Không có P6/P7, không freeze, chưa chạm protected holdout.
Xem `DANH_GIA_HAI_HUONG.md` để so sánh với hướng repo.
