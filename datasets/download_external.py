"""P4.1 — tải dataset bên ngoài vào data/external/<DS-ID>_<name>/ (raw, KHÔNG sửa sau khi tải).

Mỗi thư mục nhận:
  - file gốc từ nguồn (zip của UCI; ARFF của OpenML; data.csv do UCI phục vụ),
  - metadata nguyên văn từ API của nguồn (uci_api_metadata.json / openml_description.json),
  - SHA256SUMS (sha256 của mọi file tải về),
  - SOURCE.md (URL chính xác, ngày tải, license theo lời nguồn, trích dẫn) — sinh tự động từ metadata.

Chạy lại an toàn: file đã có thì không ghi đè (idempotent; SOURCE.md đã có cũng giữ nguyên ngày tải gốc).
Lưu ý: metadata API (uci_api_metadata.json) có thể thay đổi phía nguồn theo thời gian; bản lưu là bản ngày tải.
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
}
OPENML = {  # DS-ID: (folder, openml_id)
    "DS-09": ("DS-09_Pima_OpenML37", 37),
    "DS-11": ("DS-11_Haberman_OpenML43", 43),
    "DS-12": ("DS-12_VertebralColumn_OpenML1524", 1524),
    "DS-13": ("DS-13_ThoracicSurgery_OpenML4329", 4329),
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


if __name__ == "__main__":
    want = set(sys.argv[1:]) or set(UCI) | set(OPENML)
    today = dt.date.today().isoformat()
    for ds in sorted(want):
        try:
            if ds in UCI:
                uci(ds, *UCI[ds], today)
            elif ds in OPENML:
                openml(ds, *OPENML[ds], today)
        except Exception as e:  # report and continue; a failed dataset is recorded as not acquired
            print(ds, "FAILED", repr(e))
