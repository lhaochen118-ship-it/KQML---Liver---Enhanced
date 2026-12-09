# Reputable Dataset Review — thay thế dataset bị loại (chỉ thị "chỉ dùng dataset uy tín")

| | |
|---|---|
| Ngày | 2026-12-09 |
| Bối cảnh | Phiên chính đã loại DS-03, DS-05, DS-07, DS-09, DS-11, DS-12, DS-13, DS-15. Giữ DS-01 (đối tượng nghiên cứu), DS-08, DS-04, DS-14, DS-02/DS-10 (sanity). Mục tiêu: ≥ 3 development, ≥ 3 confirmatory. |
| Trạng thái | **đề xuất** — chưa thay đổi `DATASET_REGISTRY.md`, `docs/PREREGISTRATION.md` (cần quyết định của phiên chính + addendum, xem §5) |
| Script | `datasets/download_external.py` (thêm hàm `cran`, DS-16..DS-20; DS-19 qua UCI), `datasets/loaders.py` (`_gbsg2`, `_colon`, `_flchain`, `_hungarian`, `_rotterdam`; `DESCRIPTIVE_ONLY`), `datasets/audit_reputable.py` → `datasets/reputable_audit_stats.json` |
| Self-test | `.venv/bin/python -m datasets.loaders --selftest` → **OK** (DS-01..DS-20) |

Mọi con số n/d/prevalence dưới đây lấy từ loader + `reputable_audit_stats.json` (tái tạo được).
Citation "đã xác minh" = đã tra Crossref (DOI → tác giả, năm, tên bài, tạp chí, tập:trang) hoặc PubMed (PMID) ngày 2026-12-09.
`[UNVERIFIED]` = chưa tự xác minh được.

## 1. Tiêu chí

| Mã | Tiêu chí (áp dụng nghiêm) |
|---|---|
| R1 | Nghiên cứu gốc peer-reviewed; citation (tạp chí, năm, DOI/PMID) đã xác minh qua web |
| R2 | Phân phối được tuyển chọn, định danh ổn định (gói CRAN có phiên bản, sách giáo khoa, UCI có DOI, PhysioNet open access) + license cho phép nghiên cứu |
| R3 | Nhãn là chẩn đoán/kết cục lâm sàng có định nghĩa rõ; dữ liệu sống còn → nhãn nhị phân tại mốc cố định, loại kiểm duyệt trước mốc |
| R4 | Không có lỗi thô/leakage không sửa được (cột leakage phải liệt kê và loại) |
| R5 | Được dùng trong tài liệu phương pháp thống kê/ML (prognostic modelling), không chỉ notebook Kaggle |
| P (ưu tiên) | n ≥ 250; 5–40 feature; lớp dương ≥ 10%; không ceiling (không feature đơn nào AUROC > 0.95) |

Ký hiệu: ✅ đạt · ◐ đạt một phần/có điều kiện · ❌ không đạt · — không áp dụng.

**Quy tắc mốc thời gian (a priori, cho mọi dataset sống còn mới):** mốc mặc định 5 năm (mốc lâm sàng quy ước cho
ung thư/tử vong); nếu > 20% bệnh nhân bị kiểm duyệt trước mốc thì dùng số năm nguyên lớn nhất có ≤ 20% bị loại.
Quy tắc chỉ dùng phân bố kiểm duyệt (thời gian + trạng thái), không dùng feature hay hiệu năng mô hình.
y=1: biến cố ≤ mốc; y=0: theo dõi > mốc; loại: kiểm duyệt trước mốc (như DS-04/DS-14).

**Bảo vệ confirmatory:** vùng được gán **trước** khi tính bất cứ thứ gì: DS-16 GBSG2 (ứng viên confirmatory) và DS-20
Rotterdam (reserve, cùng bài toán với GBSG2) → **chỉ thống kê mô tả** (n, d, prevalence, missing, trùng lặp, khoảng
giá trị đơn biến); không fit mô hình, không AUROC (kể cả đơn biến), không liên hệ feature–nhãn. Ràng buộc này được
mã hoá trong `loaders.DESCRIPTIVE_ONLY` và `audit_reputable.py`. Sàng lọc ceiling (AUROC đơn biến, chỉ phát hiện
leakage) chỉ chạy cho ứng viên development DS-17, DS-18, DS-19.

## 2. Ứng viên mới — đã tải và audit

| ID | Dataset | R1 | R2 | R3 | R4 | R5 | P | Kết luận |
|---|---|---|---|---|---|---|---|---|
| DS-16 | GBSG2 (German Breast Cancer Study Group, RCT 1984–89) | ✅ Schumacher et al. 1994 J Clin Oncol 12:2086-2093, doi:10.1200/JCO.1994.12.10.2086 | ✅ CRAN `survival` 3.8-13 (`gbsg`, LGPL ≥ 2) = `TH.data` 1.1-5 (`GBSG2`, GPL-3); giá trị giống hệt (kiểm tra) | ✅ RFS (tái phát hoặc tử vong) ≤ 3 năm; 5 năm loại 40.8% → mốc 3 năm (loại 19.1%) | ✅ loại pid, rfstime, status; không missing, không trùng | ✅ Sauerbrei & Royston 1999 JRSS A 162:71-94 (doi:10.1111/1467-985X.00122); Royston & Altman 2013 BMC MRM 13:33 (doi:10.1186/1471-2288-13-33); Katzman et al. 2018 DeepSurv BMC MRM 18:24 (doi:10.1186/s12874-018-0482-1); Kvamme et al. 2019 JMLR 20(129) | ✅ n=555, d=8, dương 224 (40.4%); ceiling **không kiểm** (bảo vệ) | **Đạt → ứng viên confirmatory** |
| DS-17 | Colon cancer adjuvant trial (NCCTG/Intergroup 0035, levamisole ± 5-FU) | ✅ Moertel et al. 1990 N Engl J Med 322:352-358, doi:10.1056/NEJM199002083220602; Laurie et al. 1989 J Clin Oncol 7:1447-1456 (doi:10.1200/JCO.1989.7.10.1447); Moertel et al. 1995 Ann Intern Med 122:321-326 (doi:10.7326/0003-4819-122-5-199503010-00001) | ✅ CRAN `survival` 3.8-13 (`colon`, LGPL ≥ 2) | ✅ RFS ≤ 5 năm (endpoint của trial); loại 14 kiểm duyệt trước mốc (1.5%) | ◐ 2 bản ghi/bệnh nhân → gộp; `node4` mâu thuẫn `nodes>4` ở 12 bệnh nhân (tài liệu gói, không sửa — giữ cả hai); nodes missing 18, differ 23 | ✅ Lin 1994 Stat Med 13:2233-2247 (doi:10.1002/sim.4780132105) và rất nhiều tài liệu survival | ✅ n=915, d=11, dương 478 (52.2%); max AUROC đơn biến 0.650 (nodes) | **Đạt → development** |
| DS-18 | Serum free light chain (FLC) cohort, Olmsted County | ✅ Dispenzieri et al. 2012 Mayo Clin Proc 87:517-523, doi:10.1016/j.mayocp.2012.03.009 (tài liệu gói ghi "512-523" — Crossref: 517-523); Kyle et al. 2006 N Engl J Med 354:1362-1369 (doi:10.1056/NEJMoa054494) | ✅ CRAN `survival` 3.8-13 (`flchain`, LGPL ≥ 2); mẫu ngẫu nhiên phân tầng 1/2 do PI/nhà thống kê của nghiên cứu cung cấp | ✅ tử vong mọi nguyên nhân ≤ 5 năm; loại 195 (2.5%) | ◐ loại `chapter` (nguyên nhân tử vong → leakage), `flc.grp` (dẫn xuất từ kappa+lambda), futime/death; creatinine missing 17% (AUROC #missing 0.555); 3 người futime=0 | ✅ Kvamme et al. 2019 JMLR 20(129):1-30 (dùng FLCHAIN, bỏ `chapter` — đã đọc PDF) | ◐ n=7679 (lớn — thí nghiệm lượng tử cần subsample khai báo trước), d=7, dương 935 (12.2%); max AUROC đơn biến 0.795 (age) | **Đạt → development** |
| DS-19 | Heart Disease — Hungarian Institute of Cardiology (Budapest) | ✅ Detrano et al. 1989 Am J Cardiol 64:304-310, doi:10.1016/0002-9149(89)90524-9 (dùng chính site này làm validation) | ✅ UCI 45, doi:10.24432/C52P4X, CC BY 4.0 (cùng zip với DS-08, sha256 trùng) | ✅ hẹp > 50% ≥ 1 mạch vành trên angiography (`num > 0`), như DS-08 | ◐ slope/ca/thal missing 65/99/90% → loại (quy tắc a priori > 50%); chol missing 22; 1 dòng trùng đã loại | ✅ Detrano 1989 (external validation đa trung tâm) + tài liệu ML | ✅ n=293, d=10, dương 106 (36.2%); max AUROC đơn biến 0.792 (cp) | **Đạt → development** (cùng nghiên cứu với DS-08, khác quần thể) |
| DS-20 | Rotterdam tumour bank, primary breast cancer | ✅ Foekens et al. 2000 Cancer Res 60:636-643 (PMID 10676647; không có DOI trên PubMed) | ✅ CRAN `survival` 3.8-13 (`rotterdam`, LGPL ≥ 2) | ✅ RFS ≤ 5 năm, định nghĩa "bảo thủ" của tài liệu `survival` (43 ca chết sau khi đã kiểm duyệt tái phát → kiểm duyệt tại rtime); loại 145 (4.9%) | ◐ hormon/chemo là điều trị không ngẫu nhiên; 6 dòng trùng feature (pid khác nhau → giữ) | ✅ Royston & Altman 2013; Katzman 2018; Kvamme 2019 | ✅ n=2837, d=10, dương 1266 (44.6%); ceiling **không kiểm** (bảo vệ) | **Đạt nhưng để RESERVE** (xem §4) |

## 3. Ứng viên đã thẩm định nhưng không tải / không đề xuất

| Ứng viên | R1 | R2 | R3 | R4 | R5 | P | Kết luận |
|---|---|---|---|---|---|---|---|
| WHAS500 (Worcester Heart Attack Study) | ◐ sách Hosmer, Lemeshow & May 2008 *Applied Survival Analysis* 2nd ed. (doi:10.1002/9780470258019, đã xác minh); bài gốc WHAS cho đúng tập con 500 `[UNVERIFIED]` | ❌ tập con sách giáo khoa; nguồn UMass statdata chỉ còn qua web.archive (theo docstring `scikit-survival` 0.28.0); license dữ liệu không rõ | ◐ tử vong theo `lenfol` | ❌ `los`, `dstat` (sau nhập viện) → leakage với mốc ngắn; có thể dữ liệu đã chỉnh sửa vì bảo mật `[UNVERIFIED]` | ◐ sách giáo khoa; DeepSurv dùng một bản WHAS khác `[UNVERIFIED]` | n=500, d=14, tử vong 43% | ❌ không đề xuất (R2) |
| ACTG 320 (AIDS trial) | ✅ Hammer et al. 1997 N Engl J Med 337:725-733 (doi:10.1056/NEJM199709113371101) | ◐ dữ liệu sách Hosmer–Lemeshow–May, bundle trong `scikit-survival` | ✅ AIDS-defining event hoặc tử vong | ✅ | ◐ sách giáo khoa | ❌ dương 96/1151 = 8.3% (< 10%); tử vong 2.3% | ❌ prevalence quá thấp |
| Diabetes 130-US hospitals | ✅ Strack et al. 2014 BioMed Res Int 2014:781670 (doi:10.1155/2014/781670) | ✅ UCI 296, doi:10.24432/C5230J, CC BY 4.0 | ◐ tái nhập viện < 30 ngày (nhãn hành chính) | ❌ nhiều encounter/bệnh nhân (`patient_nbr`) → cần group CV; ICD-9 nhiều mức; weight missing ~97% | ◐ | ❌ n=101 766, > 40 feature sau mã hoá | ❌ không đề xuất |
| HCC Survival (Coimbra) | ✅ Santos et al. 2015 J Biomed Inform 58:49-59 (doi:10.1016/j.jbi.2015.09.012) | ✅ UCI 423, doi:10.24432/C5TS4S, CC BY 4.0 | ✅ sống còn 1 năm | ◐ ~10% ô missing | ◐ chủ yếu bài oversampling/ML | ❌ n=165, d=49 | ❌ (gan — tiếc, nhưng n nhỏ, d lớn) |
| NAFLD Olmsted (`survival::nafld1`) | ✅ Allen et al. 2018 Hepatology 67:1726-1736 (doi:10.1002/hep.29546) | ✅ CRAN `survival` (90% random sample) | ◐ tử vong; NAFLD là trạng thái case/control | ◐ xét nghiệm chỉ ở dạng dọc (`nafld2`) → cần thiết kế trích baseline | ◐ | ❌ baseline chỉ age, male, weight, height, bmi (+ case status) | ⏸ hoãn (gan; cần pre-specify trích xét nghiệm baseline từ `nafld2`) |
| PhysioNet/CinC Challenge 2012 | ✅ Silva et al. 2012 Comput Cardiol 39:245-248 (PMID 24678516) | ✅ PhysioNet open access, ODC-By 1.0 (đã kiểm trang) | ✅ tử vong trong viện | ◐ chuỗi thời gian 48 h → cần trích feature (nhiều bậc tự do của nhà nghiên cứu) | ✅ | ◐ n=4000/bộ; d phụ thuộc trích xuất | ⏸ reserve (chỉ nếu có quy tắc trích feature khai báo trước); không tải |
| SUPPORT2 | ✅ Knaus et al. 1995 Ann Intern Med 122:191-203 (doi:10.7326/0003-4819-122-3-199502010-00007) | ◐ UCI 880 (DOI ICPSR 10.3886/ICPSR02957.v2); trang UCI ghi "See linked dataset for licensing" → license `[UNVERIFIED]` | ✅ tử vong (trong viện / 2–6 tháng) | ◐ nhiều cột hậu nghiệm/dẫn xuất (surv2m/surv6m, prg2m/prg6m, aps/sps ngày 3, avtisst, charges, hospdead, sfdm2, slos, dnr…) phải loại | ✅ Kvamme 2019; Katzman 2018 | ◐ n=9105 | ⏸ reserve development (sau khi xác minh license + danh sách cột loại) |
| GLOW500 (`aplore3`) | ✅ Hooven et al. 2009 Osteoporos Int 20:1107-1116 (doi:10.1007/s00198-009-0958-2); sách Hosmer, Lemeshow & Sturdivant 2013 (doi:10.1002/9781118548387) | ◐ `aplore3` 0.9 GPL-3 là "unofficial companion"; tập con sách | ✅ gãy xương trong năm đầu | ◐ `fracscore` là điểm tổng hợp từ các feature khác (phải loại); có chỉnh sửa vì bảo mật hay không `[UNVERIFIED]` | ◐ sách giáo khoa | n=500, d≈11, dương ~25% (theo tài liệu sách) `[UNVERIFIED]` | ⏸ reserve |
| BURN1000 (`aplore3`) | ◐ Osler et al. 2010 J Trauma 68:690-697 (doi:10.1097/TA.0b013e3181c453b3) — liên hệ với tập 1000 dòng `[UNVERIFIED]` | ◐ như trên | ✅ tử vong trong viện | ◐ | ◐ | ❌ age + TBSA (Baux) gần quyết định → nguy cơ ceiling; d=6 | ❌ |
| MYOPIA (`aplore3`) | ❌ bài gốc Orinda Longitudinal Study cho tập này `[UNVERIFIED]` | ◐ | ✅ | ◐ `diopterhr` là tổng hợp | ◐ | n=618, dương ~13% | ❌ (R1) |
| indo_rct (`medicaldata`) | ✅ Elmunzer et al. 2012 N Engl J Med 366:1414-1422 (doi:10.1056/NEJMoa1111103) | ✅ CRAN `medicaldata` 0.2.0, MIT | ✅ viêm tụy sau ERCP | ◐ `risk` là điểm tổng hợp; nhiều biến thủ thuật | ❌ chưa thấy dùng trong tài liệu phương pháp `[UNVERIFIED]` | n=602, ~30 biến nhị phân, dương ≈ 13% (theo tài liệu gói) | ❌ (R5; mật–tuỵ, gần gan) |
| mgus2 (`survival`) | ✅ Kyle et al. 2002 N Engl J Med 346:564-569 (doi:10.1056/NEJMoa01133202) | ✅ | ✅ | ✅ | ◐ | ❌ d=5 (age, sex, hgb, creat, mspike) | ❌ (P) |
| nwtco (`survival`) | ◐ Breslow & Chatterjee 1999 `[UNVERIFIED]` | ✅ | ✅ tái phát | ◐ | ✅ two-phase sampling | ❌ d≈4 | ❌ (P) |
| Heart Disease Switzerland / VA Long Beach (UCI 45) | ✅ Detrano 1989 | ✅ | ✅ | ❌ Swiss: chol = 0 ở 123/123, fbs missing 61%; VA: trestbps/thalach/oldpeak missing ~28% | ✅ | ❌ Swiss n=123, dương 93.5%; VA n=200, dương 74.5% | ❌ |

Nguồn kiểm tra: tài liệu `.Rd` của gói (lưu trong `data/external/DS-*/`), metadata API UCI (id 880, 296, 423, 45),
trang PhysioNet challenge-2012 1.0.0, wheel `scikit-survival` 0.28.0 (`sksurv/datasets/base.py`, các file ARFF), PDF
Kvamme et al. 2019 (jmlr.org).

## 4. Dataset đang giữ và dataset bị loại

### Giữ
| ID | R1 | R2 | R3 | R4 | R5 | P | Vai trò |
|---|---|---|---|---|---|---|---|
| DS-01 ILPD | ◐ Ramana, Babu, Venkateswarlu 2011 Int J Database Manag Syst 3(2) (doi:10.5121/ijdms.2011.3207, Crossref) — tạp chí uy tín thấp | ✅ UCI 225, CC BY 4.0 | ❌ "labeled by the experts", tiêu chí không công bố | ◐ 13 dòng trùng, 18 dòng loại thủ công (D-010), tuổi cắt 90 | ◐ chủ yếu benchmark ML | ✅ | đối tượng nghiên cứu (exploratory) — giữ vì là đề tài, **không** dùng làm bằng chứng tổng quát |
| DS-02 HCV | ✅ Hoffmann et al. 2018 J Lab Precis Med 3:58 (doi:10.21037/jlpm.2018.06.01, Crossref) | ✅ UCI 571, CC BY 4.0 | ◐ case–control (spectrum bias) | ◐ ALP missing 100% ở bệnh nhân (MNAR) | ◐ | ceiling | sanity |
| DS-04 Mayo PBC | ✅ Dickson et al. 1989 Hepatology 10:1-7 (doi:10.1002/hep.1840100102, Crossref) | ✅ UCI 878, CC BY 4.0 (cũng là `survival::pbc`) | ✅ tử vong ≤ 4 năm, loại kiểm duyệt/ghép gan trước mốc | ✅ N_Days/Status đã loại | ✅ Fleming & Harrington, mô hình Mayo | ✅ n=269 | confirmatory |
| DS-08 Cleveland | ✅ Detrano et al. 1989 (Crossref) | ✅ UCI 45 | ✅ angiography | ✅ | ✅ | ✅ | development |
| DS-10 WDBC | ◐ Street, Wolberg, Mangasarian 1993 SPIE 1905 (doi:10.1117/12.148698 theo registry — Crossref bị rate-limit, `[UNVERIFIED]` lần này) | ✅ UCI 17 | ✅ mô bệnh học | ✅ | ✅ | ceiling | sanity |
| DS-14 Heart Failure | ✅ Ahmad et al. 2017 PLoS ONE 12:e0181001 (doi:10.1371/journal.pone.0181001); Chicco & Jurman 2020 BMC MIDM 20:16 (doi:10.1186/s12911-020-1023-5) — cả hai Crossref | ✅ UCI 519, CC BY 4.0 | ✅ tử vong ≤ 60 ngày, loại kiểm duyệt trước mốc | ◐ `time` leakage đã loại; platelets 263358.03 × 25 (impute ở nguồn?) | ◐ chủ yếu ML; Ahmad 2017 là phân tích sống còn | ✅ n=290 | confirmatory |

### Đã loại (phiên chính), lý do một dòng
| ID | Lý do không đạt |
|---|---|
| DS-03 Hepatitis | R1 ❌ nguồn lâm sàng "unknown"; R3 ❌ khung thời gian tử vong không định nghĩa; n=155 |
| DS-05 BUPA | R3 ❌ nhãn = mức uống rượu (median split), không phải bệnh gan |
| DS-07 CKD | R4 ❌ giá trị phi sinh lý, missingness dự đoán nhãn (AUROC 0.82), gần ceiling (hemo 0.97) |
| DS-09 Pima | R2 ◐ license gốc `[UNVERIFIED]`, không còn trên UCI; R4 ❌ 0 dùng làm missing (insu 49%), nhãn chồng lấn plas |
| DS-11 Haberman | P ❌ d=3; R1 bài gốc 1976 chưa xác minh |
| DS-12 Vertebral | R4 ◐ đẳng thức hình học PI = PT + SS; R1/R3 định nghĩa nhãn của chuyên gia không công bố chi tiết |
| DS-13 Thoracic Surgery | R4 ❌ PRE5 > PRE4 ở 22 dòng (phi sinh lý), 3 feature gần hằng |
| DS-15 Diabetic Retinopathy | R3/R4 ❌ feature là output thuật toán khác; nhiều ảnh/bệnh nhân |

### GBSG2 và Rotterdam — dùng cả hai hay một?
Royston & Altman (2013) dùng Rotterdam để phát triển và GBSG để validation ngoài; cùng biến dự báo, cùng endpoint (RFS).
Nếu Rotterdam vào development và GBSG2 vào confirmatory, kiến trúc/siêu tham số có thể bị chọn theo **đúng bài toán**
của dataset confirmatory → confirmatory trên GBSG2 không còn độc lập về bài toán với development (dữ liệu vẫn mới).
Hai dataset tuyệt đối không được nằm chung một vùng (sẽ được tính như hai lần lặp độc lập trong khi không phải).
**Đề xuất:** chỉ dùng **GBSG2** trong pipeline claim (confirmatory, n=555, RCT có định nghĩa sạch, cùng cỡ với DS-04/DS-14);
**Rotterdam = reserve**, không dùng để tuning; nếu muốn, chỉ làm phân tích transport (train Rotterdam → test GBSG2) *sau*
khi confirmatory đã chạy, đánh dấu post-hoc. Phương án thay thế (nếu phiên chính muốn development lớn hơn): Rotterdam →
development, GBSG2 → confirmatory kèm nhãn "task-matched" trong báo cáo; khi đó nên thêm một dataset confirmatory khác
bài toán (ví dụ đổi vai DS-17 sang confirmatory **trước** khi dùng nó — nhưng DS-17 đã được sàng lọc ceiling, nên phương
án này chỉ còn dùng được với dataset chưa nhìn).

## 5. Đề xuất phân vùng mới

| Vùng | Dataset | n / d / dương | Ghi chú |
|---|---|---|---|
| Exploratory | synthetic seed 0–9; DS-01 ILPD **drop18** | 554 / 10 / 72.7% | như D-024 |
| Development (4) | DS-08 Cleveland; **DS-17 Colon (RFS 5 năm)**; **DS-18 FLChain (tử vong 5 năm)**; **DS-19 Hungarian** | 303/13/45.9%; 915/11/52.2%; 7679/7/12.2%; 293/10/36.2% | DS-18: khai báo trước subsample phân tầng (ví dụ n=1000, seed cố định) cho thí nghiệm lượng tử |
| Confirmatory (3) | DS-04 Mayo PBC (4 năm); DS-14 Heart Failure (60 ngày); **DS-16 GBSG2 (RFS 3 năm)**; synthetic seed 1000–1019 | 269/17/27.9%; 290/11/18.6%; 555/8/40.4% | DS-16: chưa có bất kỳ mô hình/AUROC nào |
| Sanity (ceiling) | DS-02 HCV; DS-10 WDBC | 608/12/12.3%; 569/30/37.3% | không dùng cho claim |
| Reserve | DS-20 Rotterdam (chỉ mô tả); SUPPORT2, PhysioNet 2012, GLOW500, NAFLD (chưa tải) | — | — |

Ràng buộc với `docs/PREREGISTRATION.md` v1.0 (§2 đã khoá): "Không dataset nào được di chuyển giữa các vùng sau khi
khoá. Dataset mới chỉ được vào development hoặc một vùng confirmatory mới được pre-register riêng." Do đó:
(a) bỏ DS-13 khỏi confirmatory và bỏ DS-03/DS-09/DS-12 khỏi development cần **addendum có ngày** + Decision Log;
(b) DS-16 phải vào confirmatory dưới dạng **vùng confirmatory mới được pre-register** (addendum trước khi chạy bất kỳ
mô hình nào trên DS-16); (c) DS-17/18/19 vào development là hợp lệ theo §2. Quyết định thuộc phiên chính.

## 6. Ghi chú kỹ thuật
- Nguồn CRAN: tarball `survival_3.8-13.tar.gz` (md5 `f6593695c00b6ee6f23190fff95691f2`) và `TH.data_1.1-5.tar.gz`
  (md5 `399d57a67a697c40c74a86db3678ae8a`) được kiểm md5 với CRAN PACKAGES, không lưu vào repo (≈ 8.5 MB mỗi gói);
  lưu nguyên byte `data/*.rda`, `man/*.Rd`, `DESCRIPTION` + CSV chuyển định dạng (đã kiểm tra tái tạo byte-đúng).
  Khi CRAN phát hành bản mới, downloader tự thử URL `Archive/`.
- Loader chỉ cần pandas (đọc CSV); gói `rdata` chỉ cần khi chạy lại downloader.
- Dòng trùng: DS-16/17/20 có id bệnh nhân duy nhất → dòng trùng feature là bệnh nhân khác, **không** dedup
  (DS-17: 13 dòng trùng X+y; DS-20: 6); DS-18, DS-19 dedup chính xác (0 và 1 dòng).
- Mạng: mọi host cần thiết truy cập được (CRAN, UCI, PhysioNet, PyPI, Crossref, PubMed, jmlr.org). `github.com` trả 403
  qua proxy (không cần thiết). Crossref thỉnh thoảng 429 (rate-limit) → DOI WDBC chưa xác minh lại.
