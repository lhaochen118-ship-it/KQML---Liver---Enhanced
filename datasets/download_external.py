"""P4.1 — tải dataset bên ngoài vào data/external/<DS-ID>_<name>/ (raw, KHÔNG sửa sau khi tải).

Mỗi thư mục nhận:
  - file gốc từ nguồn (zip của UCI; ARFF của OpenML; data.csv do UCI phục vụ),
  - metadata nguyên văn từ API của nguồn (uci_api_metadata.json / openml_description.json),
  - SHA256SUMS (sha256 của mọi file tải về),
  - SOURCE.md (URL chính xác, ngày tải, license theo lời nguồn, trích dẫn) — sinh tự động từ metadata.

Chạy lại an toàn: file đã có thì không ghi đè (idempotent; SOURCE.md đã có cũng giữ nguyên ngày tải gốc).
Lưu ý: metadata API (uci_api_metadata.json) có thể thay đổi phía nguồn theo thời gian; bản lưu là bản ngày tải.
Bổ sung (REPUTABLE_DATASET_REVIEW, 2026-12-09): DS-16..DS-20 lấy từ gói CRAN có phiên bản cố định
(`survival` 3.8-13, `TH.data` 1.1-5). Tarball CRAN được kiểm md5 (theo CRAN PACKAGES ngày tải) nhưng KHÔNG lưu
vào repo (8 MB); chỉ lưu các thành viên cần thiết (data/*.rda, man/*.Rd, DESCRIPTION) nguyên byte + một CSV
chuyển định dạng xác định (rda → csv, cần gói `rdata`, chỉ dùng ở bước tải) mà loader đọc (loader không cần `rdata`).
Usage:  .venv/bin/python datasets/download_external.py [DS-ID ...]
"""
from __future__ import annotations

import datetime as dt
import hashlib
import html
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXT = ROOT / "data" / "external"
UA = {"User-Agent": "research-dataset-downloader/0.1"}

UCI = {  # DS-ID: (folder, uci_id)
    "DS-01": ("DS-01_ILPD_UCI", 225),
    "DS-02": ("DS-02_HCV", 571),
    "DS-03": ("DS-03_Hepatitis", 46),
    "DS-04": ("DS-04_Cirrhosis_MayoPBC", 878),
    "DS-05": ("DS-05_BUPA_LiverDisorders", 60),
    "DS-07": ("DS-07_CKD", 336),
    "DS-08": ("DS-08_HeartDisease_Cleveland", 45),
    "DS-10": ("DS-10_WDBC", 17),
    "DS-14": ("DS-14_HeartFailure", 519),
    "DS-15": ("DS-15_DiabeticRetinopathy", 329),
    "DS-19": ("DS-19_HeartDisease_Hungarian", 45),  # cùng zip UCI 45 với DS-08; loader dùng processed.hungarian.data
}
OPENML = {  # DS-ID: (folder, openml_id)
    "DS-09": ("DS-09_Pima_OpenML37", 37),
    "DS-11": ("DS-11_Haberman_OpenML43", 43),
    "DS-12": ("DS-12_VertebralColumn_OpenML1524", 1524),
    "DS-13": ("DS-13_ThoracicSurgery_OpenML4329", 4329),
}


# DS-ID: (folder, [(pkg, version, md5_tarball, [members trong tarball])], {csv_out: (rda member, R object)}, meta)
CRAN_PKGS = {
    "survival": ("3.8-13", "f6593695c00b6ee6f23190fff95691f2"),
    "TH.data": ("1.1-5", "399d57a67a697c40c74a86db3678ae8a"),
}
CRAN = {
    "DS-16": ("DS-16_GBSG2",
              {"survival": ["data/cancer.rda", "man/gbsg.Rd", "DESCRIPTION"],
               "TH.data": ["data/GBSG2.rda", "man/GBSG2.Rd", "DESCRIPTION"]},
              {"gbsg.csv": ("survival_cancer.rda", "gbsg"), "GBSG2_THdata.csv": ("TH.data_GBSG2.rda", "GBSG2")},
              {"title": "German Breast Cancer Study Group 2 (GBSG2) — 686 bệnh nhân hoàn chỉnh",
               "citation": "Schumacher M, Bastert G, Bojar H, et al. Randomized 2x2 trial evaluating hormonal treatment and the "
                           "duration of chemotherapy in node-positive breast cancer patients. J Clin Oncol 1994;12(10):2086-2093. "
                           "doi:10.1200/JCO.1994.12.10.2086; Sauerbrei W, Royston P. JRSS A 1999;162(1):71-94. "
                           "doi:10.1111/1467-985X.00122; Royston P, Altman DG. BMC Med Res Methodol 2013;13:33. doi:10.1186/1471-2288-13-33"}),
    "DS-17": ("DS-17_Colon_NCCTG",
              {"survival": ["data/cancer.rda", "man/colon.Rd", "DESCRIPTION"]},
              {"colon.csv": ("survival_cancer.rda", "colon")},
              {"title": "Colon cancer adjuvant chemotherapy trial (NCCTG/Intergroup 0035; levamisole ± 5-FU), stage B/C",
               "citation": "Moertel CG, Fleming TR, Macdonald JS, et al. Levamisole and fluorouracil for adjuvant therapy of resected "
                           "colon carcinoma. N Engl J Med 1990;322(6):352-358. doi:10.1056/NEJM199002083220602; Laurie JA et al. "
                           "J Clin Oncol 1989;7(10):1447-1456. doi:10.1200/JCO.1989.7.10.1447; Moertel CG et al. Ann Intern Med "
                           "1995;122(5):321-326. doi:10.7326/0003-4819-122-5-199503010-00001"}),
    "DS-18": ("DS-18_FLChain_Olmsted",
              {"survival": ["data/flchain.rda", "man/flchain.Rd", "DESCRIPTION"]},
              {"flchain.csv": ("survival_flchain.rda", "flchain")},
              {"title": "Serum free light chain & mortality, Olmsted County (50% stratified sample, n=7874)",
               "citation": "Dispenzieri A, Katzmann JA, Kyle RA, et al. Use of nonclonal serum immunoglobulin free light chains to "
                           "predict overall survival in the general population. Mayo Clin Proc 2012;87(6):517-523. "
                           "doi:10.1016/j.mayocp.2012.03.009; Kyle RA et al. N Engl J Med 2006;354:1362-1369. doi:10.1056/NEJMoa054494"}),
    "DS-20": ("DS-20_Rotterdam",
              {"survival": ["data/cancer.rda", "man/rotterdam.Rd", "DESCRIPTION"]},
              {"rotterdam.csv": ("survival_cancer.rda", "rotterdam")},
              {"title": "Rotterdam tumour bank primary breast cancer (n=2982) — RESERVE, không dùng để tuning",
               "citation": "Foekens JA, Peters HA, Look MP, et al. The urokinase system of plasminogen activation and prognosis in "
                           "2780 breast cancer patients. Cancer Res 2000;60(3):636-643. PMID 10676647; Royston P, Altman DG. "
                           "BMC Med Res Methodol 2013;13:33. doi:10.1186/1471-2288-13-33"}),
}


def get(url: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        return r.read()


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def save(folder: Path, name: str, data: bytes, log: list, url: str):
    p = folder / name
    if not p.exists():
        p.write_bytes(data)
    log.append({"file": name, "url": url, "bytes": p.stat().st_size, "sha256": sha256(p)})


def write_sums(folder: Path, files: list):
    lines = [f"{f['sha256']}  {f['file']}" for f in files]
    (folder / "SHA256SUMS").write_text("\n".join(lines) + "\n")


def uci(ds: str, folder_name: str, uci_id: int, today: str):
    folder = EXT / folder_name
    folder.mkdir(parents=True, exist_ok=True)
    files: list = []
    api_url = f"https://archive.ics.uci.edu/api/dataset?id={uci_id}"
    meta_raw = get(api_url)
    save(folder, "uci_api_metadata.json", meta_raw, files, api_url)
    meta = json.loads((folder / "uci_api_metadata.json").read_text())["data"]
    page_url = meta["repository_url"]
    page = get(page_url).decode("utf-8", "replace")
    text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", page)))
    i = text.find("License")
    license_excerpt = text[i:i + 300].split(" Cite ")[0].strip() if i >= 0 else "[không tìm thấy trên trang]"
    m = re.search(r"licensed under a (.+?\)) license", text)
    license_short = m.group(1).strip() if m else "[UNVERIFIED — không trích được từ trang]"
    zips = sorted(set(re.findall(r'href="(/static/public/[^"]+\.zip)"', page)))
    for z in zips:
        url = "https://archive.ics.uci.edu" + z
        save(folder, z.rsplit("/", 1)[1].replace("+", "_"), get(url), files, url)
    if meta.get("data_url"):
        save(folder, "uci_data.csv", get(meta["data_url"]), files, meta["data_url"])
    write_sums(folder, files)
    ip = meta.get("intro_paper") or {}
    cite_paper = (f"{ip.get('authors')} ({ip.get('year')}). {ip.get('title')}. {ip.get('venue')}. "
                  f"DOI: {ip.get('DOI')}") if ip else "(UCI không liệt kê intro paper)"
    creators = ", ".join(meta.get("creators") or []) or "(không liệt kê)"
    src = f"""# SOURCE — {ds} {meta['name']}

> File này sinh tự động bởi `datasets/download_external.py` từ metadata của nguồn. Không sửa file dữ liệu trong thư mục này.

| Trường | Giá trị |
|---|---|
| Nguồn | UCI Machine Learning Repository, dataset id {uci_id} |
| Trang dataset | {page_url} |
| API metadata | {api_url} (lưu nguyên văn: `uci_api_metadata.json`) |
| Ngày tải | {today} |
| DOI dataset | {meta.get('dataset_doi')} |
| Creators (theo UCI) | {creators} |
| Năm tạo (theo UCI) | {meta.get('year_of_dataset_creation')} ; last_updated: {meta.get('last_updated')} |
| n / số feature (theo UCI) | {meta.get('num_instances')} / {meta.get('num_features')} ; has_missing_values: {meta.get('has_missing_values')} |
| License (trích nguyên văn trang UCI) | {license_excerpt} |
| License (rút gọn) | {license_short} |
| Intro paper (theo UCI) | {cite_paper} |
| Trích dẫn dataset (đề xuất theo định dạng UCI) | {creators}. {meta['name']}. UCI Machine Learning Repository. https://doi.org/{meta.get('dataset_doi')} |

## File đã tải
| File | URL | bytes | sha256 |
|---|---|---|---|
""" + "\n".join(f"| `{f['file']}` | {f['url']} | {f['bytes']} | `{f['sha256']}` |" for f in files) + "\n"
    if not (folder / "SOURCE.md").exists():  # giữ nguyên ngày tải gốc khi chạy lại
        (folder / "SOURCE.md").write_text(src)
    print(ds, folder_name, "OK", [f["file"] for f in files], license_short)


def openml(ds: str, folder_name: str, oid: int, today: str):
    folder = EXT / folder_name
    folder.mkdir(parents=True, exist_ok=True)
    files: list = []
    api_url = f"https://www.openml.org/api/v1/json/data/{oid}"
    save(folder, "openml_description.json", get(api_url), files, api_url)
    d = json.loads((folder / "openml_description.json").read_text())["data_set_description"]
    arff_name = f"{d['name']}.arff"
    save(folder, arff_name, get(d["url"]), files, d["url"])
    md5 = hashlib.md5((folder / arff_name).read_bytes()).hexdigest()
    md5_ok = md5 == d.get("md5_checksum")
    write_sums(folder, files)
    src = f"""# SOURCE — {ds} {d['name']} (OpenML {oid})

> File này sinh tự động bởi `datasets/download_external.py` từ metadata OpenML. Không sửa file dữ liệu trong thư mục này.

| Trường | Giá trị |
|---|---|
| Nguồn | OpenML dataset id {oid}, version {d.get('version')}, status {d.get('status')} |
| Trang dataset | https://www.openml.org/d/{oid} |
| API metadata | {api_url} (lưu nguyên văn: `openml_description.json`) |
| File dữ liệu | {d['url']} |
| Ngày tải | {today} |
| License (trường `licence` của OpenML) | {d.get('licence')} |
| original_data_url (theo OpenML) | {d.get('original_data_url')} |
| creator / collection_date (theo OpenML) | {d.get('creator')} / {d.get('collection_date')} |
| citation (theo OpenML) | {d.get('citation')} |
| default_target_attribute | {d.get('default_target_attribute')} |
| md5 ARFF khớp OpenML `md5_checksum` | {md5_ok} (`{md5}`) |

Mô tả đầy đủ (gồm nguồn gốc và trích dẫn yêu cầu bởi người tạo): trường `description` trong `openml_description.json`.

## File đã tải
| File | URL | bytes | sha256 |
|---|---|---|---|
""" + "\n".join(f"| `{f['file']}` | {f['url']} | {f['bytes']} | `{f['sha256']}` |" for f in files) + "\n"
    if not (folder / "SOURCE.md").exists():  # giữ nguyên ngày tải gốc khi chạy lại
        (folder / "SOURCE.md").write_text(src)
    print(ds, folder_name, "OK", [f["file"] for f in files], d.get("licence"), "md5_ok", md5_ok)


def _rda_to_csv(raw: bytes, obj: str) -> bytes:
    """Chuyển một data.frame R trong .rda → CSV (xác định). Factor → nhãn chuỗi; NA → ô trống."""
    import io as _io

    import rdata  # chỉ cần ở bước tải (VIRTUAL_ENV=.venv uv pip install rdata==1.1.0)
    import pandas as pd
    import tempfile
    with tempfile.NamedTemporaryFile(suffix=".rda") as tf:
        tf.write(raw)
        tf.flush()
        df = rdata.read_rda(tf.name)[obj]
    out = pd.DataFrame({c: (df[c].astype(object) if isinstance(df[c].dtype, pd.CategoricalDtype) else df[c]) for c in df.columns})
    buf = _io.StringIO()
    out.to_csv(buf, index=False, na_rep="", lineterminator="\n")
    return buf.getvalue().encode()


def cran(ds: str, folder_name: str, members: dict, csvs: dict, info: dict, today: str):
    import tarfile
    import io as _io
    folder = EXT / folder_name
    folder.mkdir(parents=True, exist_ok=True)
    files: list = []
    tar_rows = []
    for pkg, mems in members.items():
        ver, md5_expected = CRAN_PKGS[pkg]
        urls = [f"https://cran.r-project.org/src/contrib/{pkg}_{ver}.tar.gz",
                f"https://cran.r-project.org/src/contrib/Archive/{pkg}/{pkg}_{ver}.tar.gz"]
        blob, used = None, None
        for u in urls:  # bản hiện hành chuyển vào Archive/ khi CRAN có phiên bản mới
            try:
                blob, used = get(u), u
                break
            except Exception:
                continue
        if blob is None:
            raise RuntimeError(f"cannot fetch {pkg} {ver}")
        md5 = hashlib.md5(blob).hexdigest()
        if md5 != md5_expected:
            raise RuntimeError(f"{pkg}_{ver}.tar.gz md5 {md5} != CRAN {md5_expected}")
        tar_rows.append(f"| `{pkg}_{ver}.tar.gz` | {used} | {len(blob)} | md5 `{md5}` (= CRAN PACKAGES) ; sha256 `{hashlib.sha256(blob).hexdigest()}` |")
        with tarfile.open(fileobj=_io.BytesIO(blob), mode="r:gz") as tf:  # đọc thành viên vào bộ nhớ, không giải nén ra đĩa
            for m in mems:
                data = tf.extractfile(f"{pkg}/{m}").read()
                save(folder, f"{pkg}_{m.rsplit('/', 1)[-1]}", data, files, f"{used}#{pkg}/{m}")
    for out, (rda_file, obj) in csvs.items():
        save(folder, out, _rda_to_csv((folder / rda_file).read_bytes(), obj), files,
             f"chuyển định dạng xác định từ `{rda_file}` (object `{obj}`) bằng rdata==1.1.0")
    write_sums(folder, files)
    lic = {pkg: next((l.split(":", 1)[1].strip() for l in (folder / f"{pkg}_DESCRIPTION").read_text().splitlines()
                      if l.startswith("License:")), "?") for pkg in members}
    src = f"""# SOURCE — {ds} {info['title']}

> Sinh tự động bởi `datasets/download_external.py` (hàm `cran`). Không sửa file dữ liệu trong thư mục này.
> Đánh giá độ tin cậy + định nghĩa nhãn: `datasets/REPUTABLE_DATASET_REVIEW.md`.

| Trường | Giá trị |
|---|---|
| Nguồn | CRAN: {', '.join(f'`{p}` {CRAN_PKGS[p][0]}' for p in members)} (phân phối có phiên bản, md5 tarball khớp CRAN PACKAGES) |
| Ngày tải | {today} |
| License (trường `License` trong DESCRIPTION) | {'; '.join(f'{p}: {l}' for p, l in lic.items())} |
| Trích dẫn nghiên cứu gốc (đã xác minh Crossref/PubMed 2026-12-09) | {info['citation']} |
| Mô tả / biến | file `*.Rd` trong thư mục này (tài liệu gói, nguyên văn) |
| File loader đọc | CSV chuyển định dạng (xem bảng); `.rda` là bản gốc byte-đúng từ tarball |

## Tarball CRAN (không lưu trong repo)
| Tarball | URL | bytes | checksum |
|---|---|---|---|
""" + "\n".join(tar_rows) + """

## File đã lưu
| File | Nguồn | bytes | sha256 |
|---|---|---|---|
""" + "\n".join(f"| `{f['file']}` | {f['url']} | {f['bytes']} | `{f['sha256']}` |" for f in files) + "\n"
    if not (folder / "SOURCE.md").exists():
        (folder / "SOURCE.md").write_text(src)
    print(ds, folder_name, "OK", [f["file"] for f in files], lic)


if __name__ == "__main__":
    want = set(sys.argv[1:]) or set(UCI) | set(OPENML) | set(CRAN)
    today = dt.date.today().isoformat()
    for ds in sorted(want):
        try:
            if ds in UCI:
                uci(ds, *UCI[ds], today)
            elif ds in OPENML:
                openml(ds, *OPENML[ds], today)
            elif ds in CRAN:
                cran(ds, *CRAN[ds], today)
        except Exception as e:  # report and continue; a failed dataset is recorded as not acquired
            print(ds, "FAILED", repr(e))
