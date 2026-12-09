"""P4.1 — loader thống nhất cho các dataset đã audit (DS-01..DS-15).

    from datasets.loaders import load, DATASETS
    X, y, meta = load("DS-02")

Quy ước (xác định, không ngẫu nhiên):
  * Đọc trực tiếp file raw trong `data/raw/` (ILPD) hoặc `data/external/<DS>/` (đọc từ trong zip, không giải nén);
    kiểm tra sha256 với `SHA256SUMS` trước khi đọc → raw không bị sửa.
  * X: DataFrame chỉ gồm cột số (float64); NaN = missing (KHÔNG impute ở đây — impute thuộc về pipeline
    fit trong train fold). y: Series int {0,1}, 1 = lớp "bệnh/biến cố".
  * Biến nhị phân → {0,1}. Biến nominal nhiều mức → mã số nguyên 0..k-1 (float, NaN giữ nguyên);
    danh sách trong meta["nominal"] và mapping trong meta["nominal_levels"] để pipeline one-hot / khai báo
    categorical. Biến thứ bậc (ordinal) giữ dạng số, liệt kê trong meta["ordinal"].
  * Cột định danh, thời gian theo dõi, cột sinh ra nhãn: loại khỏi X; lý do trong meta["excluded_columns"].
  * Dòng trùng lặp chính xác (feature + nhãn): loại (giữ bản đầu) TRỪ khi dataset có < 3 biến liên tục
    độ phân giải cao (khi đó trùng có thể là bệnh nhân khác thật — Haberman). Số dòng loại ghi trong meta.
  * Mọi lựa chọn nhãn nhị phân là định nghĩa a priori (dựa trên tài liệu nguồn và số lượng nhãn, KHÔNG dựa
    trên hiệu năng mô hình); chi tiết + lý do: `datasets/DATASET_AUDIT_REPORT.md`.
Self-test: `.venv/bin/python -m datasets.loaders --selftest` (từ gốc repo). Xuất bản sạch:
`.venv/bin/python -m datasets.loaders --export` → `data/processed/<DS>.csv` (gitignored).
"""
from __future__ import annotations

import hashlib
import io
import re
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
EXT = ROOT / "data" / "external"
ILPD_RAW_SHA256 = "087742ae192b7391e194eba5b332cadbc230a7f847289a6a1684539a7905bac3"


# ----------------------------------------------------------------------------- helpers
def _sha_ok(folder: Path, fname: str) -> str:
    sums = dict(reversed(line.split("  ", 1)) for line in (folder / "SHA256SUMS").read_text().splitlines() if line)
    h = hashlib.sha256((folder / fname).read_bytes()).hexdigest()
    if sums.get(fname) != h:
        raise RuntimeError(f"sha256 mismatch for {folder.name}/{fname}: raw file changed?")
    return h


def _zip_bytes(folder: str, zname: str, member: str) -> tuple[bytes, str]:
    f = EXT / folder
    h = _sha_ok(f, zname)
    with zipfile.ZipFile(f / zname) as z:
        return z.read(member), h


def _file_bytes(folder: str, fname: str) -> tuple[bytes, str]:
    f = EXT / folder
    return (f / fname).read_bytes(), _sha_ok(f, fname)


def _read_arff(raw: bytes) -> pd.DataFrame:
    """Minimal ARFF reader (numeric + nominal, '?' missing, no sparse format) — đủ cho các file ở đây."""
    names, data, in_data = [], [], False
    for line in raw.decode("utf-8", "replace").splitlines():
        s = line.strip()
        if not s or s.startswith("%"):
            continue
        if in_data:
            data.append([v.strip().strip("'\"") for v in s.split(",")])
        elif s.lower().startswith("@attribute"):
            m = re.match(r"@attribute\s+('([^']*)'|\"([^\"]*)\"|(\S+))\s+(.*)", s, re.I)
            names.append(m.group(2) or m.group(3) or m.group(4))
        elif s.lower().startswith("@data"):
            in_data = True
    return pd.DataFrame(data, columns=names).replace("?", np.nan)


def _num(df: pd.DataFrame, cols) -> pd.DataFrame:
    for c in cols:
        df[c] = pd.to_numeric(df[c], errors="raise").astype(float)
    return df


def _dedup(df: pd.DataFrame, meta: dict, apply: bool) -> pd.DataFrame:
    n_dup = int(df.duplicated().sum())
    meta["exact_duplicates_found"] = n_dup
    if apply and n_dup:
        df = df.drop_duplicates(keep="first")
        meta["rows_removed"]["exact_duplicate"] = n_dup
    return df.reset_index(drop=True)


def _finish(df: pd.DataFrame, target: str, meta: dict) -> tuple[pd.DataFrame, pd.Series, dict]:
    y = df[target].astype(int).rename("y")
    X = df.drop(columns=[target]).astype(float)
    assert set(y.unique()) <= {0, 1} and y.nunique() == 2
    assert X.columns.is_unique
    meta.update(n=int(len(X)), d=int(X.shape[1]), n_pos=int(y.sum()), prevalence=float(y.mean()),
                features=list(X.columns), missing_cells=int(X.isna().sum().sum()),
                rows_with_missing=int(X.isna().any(axis=1).sum()))
    meta.setdefault("nominal", [])
    meta.setdefault("ordinal", [])
    meta["binary"] = [c for c in X.columns if set(X[c].dropna().unique()) <= {0.0, 1.0} and c not in meta["nominal"]]
    meta["continuous"] = [c for c in X.columns if c not in meta["binary"] + meta["nominal"] + meta["ordinal"]]
    return X.reset_index(drop=True), y.reset_index(drop=True), meta


def _base(ds_id, name, organ, folder, raw_file, license_, citation, target_def):
    return {"ds_id": ds_id, "name": name, "organ": organ, "source_dir": f"data/external/{folder}" if folder else "data/raw",
            "raw_file": raw_file, "license": license_, "citation": citation, "target_definition": target_def,
            "rows_removed": {}, "excluded_columns": {}, "cleaning": [], "missing_informative": [], "notes": []}


def _yn(s: pd.Series, yes, no) -> pd.Series:
    return s.map(lambda v: 1.0 if v == yes else (0.0 if v == no else np.nan))


UCI_CC = "CC BY 4.0 (theo trang UCI, xem SOURCE.md)"
OML_PUB = "OpenML licence = 'Public' (xem SOURCE.md); nguồn gốc UCI"


# ----------------------------------------------------------------------------- DS-01 ILPD
def _ilpd(drop_18: bool):
    sys.path.insert(0, str(ROOT))
    from src.kqml.data import ILPD_PATH, load_ilpd  # read-only reuse of the project loader (D-010)
    h = hashlib.sha256(Path(ILPD_PATH).read_bytes()).hexdigest()
    if h != ILPD_RAW_SHA256:
        raise RuntimeError("ILPD raw sha256 mismatch")
    ds = "DS-01" if drop_18 else "DS-01-keep18"
    meta = _base(ds, f"ILPD ({'drop18' if drop_18 else 'keep18'})", "liver", None,
                 "data/raw/IndianLiverPatientDataset(ILPD).csv", "CC BY 4.0 (UCI id 225; xem data/external/DS-01_ILPD_UCI)",
                 "Ramana, Babu, Venkateswarlu (2012) (theo UCI); UCI ILPD doi:10.24432/C5D02C",
                 "Sickness: 1 = liver patient (UCI 'Selector'=1), 0 = non-patient (Selector=2); nhãn 'labeled by the experts' (UCI), tiêu chí không công bố")
    raw_n = len(pd.read_csv(ILPD_PATH))
    df = load_ilpd(drop_18=drop_18, dedup=True)
    meta["sha256"] = h
    meta["rows_removed"] = {"manual_18_rows (D-010)": 18 if drop_18 else 0,
                            "exact_duplicate": raw_n - len(df) - (18 if drop_18 else 0)}
    meta["cleaning"] = ["src.kqml.data.load_ilpd: Gender Male→0 Female→1; nhãn 2→0; drop_duplicates"]
    meta["notes"] = ["Age > 89 bị mã hoá 90 (UCI)", "không có patient ID → không kiểm tra được nhiều bản ghi / bệnh nhân"]
    return _finish(df, "Sickness", meta)


# ----------------------------------------------------------------------------- DS-02 HCV
def _hcv():
    folder = "DS-02_HCV"
    raw, h = _zip_bytes(folder, "hcv_data.zip", "hcvdat0.csv")
    df = pd.read_csv(io.BytesIO(raw))
    meta = _base("DS-02", "HCV data", "liver", folder, "hcv_data.zip:hcvdat0.csv", UCI_CC,
                 "Lichtinghagen, Klawonn, Hoffmann. HCV data. UCI doi:10.24432/C5D612; Hoffmann et al. 2018 JLPM doi:10.21037/jlpm.2018.06.01",
                 "y=1: Category ∈ {1=Hepatitis, 2=Fibrosis, 3=Cirrhosis} (bệnh nhân HCV); y=0: '0=Blood Donor'; loại '0s=suspect Blood Donor' (nhãn mơ hồ)")
    meta["sha256"] = h
    n0 = len(df)
    df = df[df["Category"] != "0s=suspect Blood Donor"].copy()
    meta["rows_removed"]["suspect_blood_donor (label ambiguous)"] = n0 - len(df)
    df["y"] = df["Category"].str[0].astype(int).gt(0).astype(int)
    df["Sex"] = _yn(df["Sex"], "f", "m")
    meta["excluded_columns"] = {"Unnamed: 0": "row id", "Category": "nguồn nhãn"}
    df = df.drop(columns=["Unnamed: 0", "Category"])
    df = _num(df, [c for c in df.columns if c != "y"])
    meta["cleaning"] = ["Sex f→1 m→0"]
    meta["missing_informative"] = ["ALP (18 missing, 100% ở bệnh nhân)", "CHOL", "ALB", "ALT", "PROT"]
    df = _dedup(df, meta, apply=True)
    return _finish(df, "y", meta)


# ----------------------------------------------------------------------------- DS-03 Hepatitis
HEP_COLS = ["Class", "AGE", "SEX", "STEROID", "ANTIVIRALS", "FATIGUE", "MALAISE", "ANOREXIA", "LIVER_BIG",
            "LIVER_FIRM", "SPLEEN_PALPABLE", "SPIDERS", "ASCITES", "VARICES", "BILIRUBIN", "ALK_PHOSPHATE",
            "SGOT", "ALBUMIN", "PROTIME", "HISTOLOGY"]


def _hepatitis():
    folder = "DS-03_Hepatitis"
    raw, h = _zip_bytes(folder, "hepatitis.zip", "hepatitis.data")
    df = pd.read_csv(io.BytesIO(raw), header=None, names=HEP_COLS, na_values="?")
    meta = _base("DS-03", "Hepatitis (UCI)", "liver", folder, "hepatitis.zip:hepatitis.data", UCI_CC,
                 "Hepatitis. UCI doi:10.24432/C5Q59J (donor G. Gong, CMU, 1988; nguồn gốc ghi 'unknown')",
                 "y=1: Class=1 (DIE), y=0: Class=2 (LIVE); thời điểm/khung theo dõi tử vong không được mô tả")
    meta["sha256"] = h
    df["y"] = (df.pop("Class") == 1).astype(int)
    for c in HEP_COLS[2:14] + ["HISTOLOGY"]:  # coded 1/2: SEX male=1 female=2; others no=1 yes=2
        df[c] = df[c].map({1: 0.0, 2: 1.0})
    df = _num(df, [c for c in df.columns if c != "y"])
    meta["cleaning"] = ["mã 1/2 → 0/1 (SEX: male→0, female→1; các biến no/yes: no→0, yes→1)", "'?' → NaN"]
    meta["missing_informative"] = ["PROTIME (67/155 missing)", "ALK_PHOSPHATE (29)", "ALBUMIN (16)"]
    meta["notes"] = ["HISTOLOGY = có làm sinh thiết hay không (biến quy trình, không phải kết quả mô học)"]
    df = _dedup(df, meta, apply=True)
    return _finish(df, "y", meta)


# ----------------------------------------------------------------------------- DS-04 Cirrhosis (Mayo PBC)
CIRR_HORIZON_DAYS = 4 * 365.25


def _cirrhosis():
    folder = "DS-04_Cirrhosis_MayoPBC"
    raw, h = _zip_bytes(folder, "cirrhosis_patient_survival_prediction_dataset-1.zip", "cirrhosis.csv")
    df = pd.read_csv(io.BytesIO(raw))
    meta = _base("DS-04", "Cirrhosis patient survival (Mayo PBC, trial subset)", "liver", folder,
                 "cirrhosis_patient_survival_prediction_dataset-1.zip:cirrhosis.csv", UCI_CC,
                 "Cirrhosis Patient Survival Prediction. UCI doi:10.24432/C5R02G; Dickson, Grambsch, Fleming, Fisher, Langworthy, "
                 "Prognosis in primary biliary cirrhosis: model for decision making, Hepatology 1989 (theo UCI)",
                 "y=1: tử vong (Status=D) với N_Days ≤ 4 năm (1461 ngày); y=0: theo dõi > 4 năm (bất kể Status); "
                 "loại: kiểm duyệt (C) hoặc ghép gan (CL) trước 4 năm (không biết outcome tại mốc). Chỉ 312 bệnh nhân trong RCT")
    meta["sha256"] = h
    n0 = len(df)
    df = df[df["Drug"].notna()].copy()
    meta["rows_removed"]["non_trial_patients (106; thiếu cấu trúc 9 biến)"] = n0 - len(df)
    T = CIRR_HORIZON_DAYS
    pos = (df["Status"] == "D") & (df["N_Days"] <= T)
    neg = df["N_Days"] > T
    meta["rows_removed"]["censored_or_transplant_before_horizon"] = int((~(pos | neg)).sum())
    df = df[pos | neg].copy()
    df["y"] = ((df["Status"] == "D") & (df["N_Days"] <= T)).astype(int)
    meta["excluded_columns"] = {"ID": "id", "N_Days": "thời gian theo dõi (leakage)", "Status": "nguồn nhãn"}
    df = df.drop(columns=["ID", "N_Days", "Status"])
    df["Age"] = df["Age"] / 365.25
    df["Drug"] = _yn(df["Drug"], "D-penicillamine", "Placebo")
    df["Sex"] = _yn(df["Sex"], "F", "M")
    for c in ["Ascites", "Hepatomegaly", "Spiders"]:
        df[c] = _yn(df[c], "Y", "N")
    df["Edema"] = df["Edema"].map({"N": 0.0, "S": 0.5, "Y": 1.0})
    df = _num(df, [c for c in df.columns if c != "y"])
    meta["ordinal"] = ["Edema", "Stage"]
    meta["cleaning"] = ["Age ngày→năm", "Drug D-penicillamine→1 Placebo→0", "Sex F→1", "Y/N→1/0",
                        "Edema N→0, S→0.5 (phù không điều trị lợi tiểu / đã khỏi), Y→1 (như bộ pbc của R survival)"]
    df = _dedup(df, meta, apply=True)
    return _finish(df, "y", meta)


# ----------------------------------------------------------------------------- DS-05 BUPA
BUPA_DRINKS_THRESHOLD = 3.0  # y = 1{drinks >= 3}; median split (median = 3.0), a priori


def _bupa():
    folder = "DS-05_BUPA_LiverDisorders"
    raw, h = _zip_bytes(folder, "liver_disorders.zip", "bupa.data")
    df = pd.read_csv(io.BytesIO(raw), header=None, names=["mcv", "alkphos", "sgpt", "sgot", "gammagt", "drinks", "selector"])
    meta = _base("DS-05", "BUPA Liver Disorders (target = drinks dichotomised)", "liver-related (alcohol)", folder,
                 "liver_disorders.zip:bupa.data", UCI_CC,
                 "Liver Disorders. UCI doi:10.24432/C54G67; McDermott & Forsyth 2016 PRL 73:41–43 (L-024)",
                 "y = 1{drinks ≥ 3 half-pint/ngày} (median split). KHÔNG dùng 'selector' (là biến chia train/test, "
                 "không phải nhãn bệnh — ghi chú UCI). Đây là bài toán dự đoán mức uống rượu từ xét nghiệm, KHÔNG phải chẩn đoán bệnh gan")
    meta["sha256"] = h
    meta["excluded_columns"] = {"selector": "biến chia train/test của BUPA — không phải nhãn (UCI note; L-024)",
                                "drinks": "nguồn nhãn"}
    df = _dedup(df.drop(columns=["selector"]), meta, apply=True)  # duplicates checked incl. drinks
    df["y"] = (df.pop("drinks") >= BUPA_DRINKS_THRESHOLD).astype(int)
    df = _num(df, [c for c in df.columns if c != "y"])
    meta["notes"] = ["bupa.names: 'It appears that drinks>5 is some sort of a selector on this database'",
                     "ngưỡng dichotomise của Turney 1995 / Forsyth & Rada 1986 chưa xác minh [UNVERIFIED]"]
    meta["exact_duplicates_after_label"] = int(df.duplicated().sum())
    return _finish(df, "y", meta)


# ----------------------------------------------------------------------------- DS-07 CKD
def _ckd():
    folder = "DS-07_CKD"
    raw, h = _file_bytes(folder, "uci_data.csv")
    df = pd.read_csv(io.BytesIO(raw))
    meta = _base("DS-07", "Chronic Kidney Disease", "kidney", folder, "uci_data.csv (zip gốc chứa .rar, không giải nén được ở đây)",
                 UCI_CC, "Chronic Kidney Disease. UCI doi:10.24432/C5G020 (Rubini, Soundarapandian, Eswaran 2015)",
                 "y=1: class='ckd', y=0: 'notckd'")
    meta["sha256"] = h
    for c in df.columns:
        if not pd.api.types.is_numeric_dtype(df[c]):
            df[c] = df[c].str.strip()
    meta["cleaning"] = ["strip khoảng trắng/tab trong giá trị chuỗi ('\\tno'→'no', 'ckd\\t'→'ckd')",
                        "rbc/pc: abnormal→1; pcc/ba: present→1; htn/dm/cad/pe/ane: yes→1; appet: poor→1"]
    df["y"] = (df.pop("class") == "ckd").astype(int)
    for c in ["rbc", "pc"]:
        df[c] = _yn(df[c], "abnormal", "normal")
    for c in ["pcc", "ba"]:
        df[c] = _yn(df[c], "present", "notpresent")
    for c in ["htn", "dm", "cad", "pe", "ane"]:
        df[c] = _yn(df[c], "yes", "no")
    df["appet"] = _yn(df["appet"], "poor", "good")
    df = _num(df, [c for c in df.columns if c != "y"])
    meta["ordinal"] = ["sg", "al", "su"]
    meta["missing_informative"] = ["hầu hết cột: tỉ lệ missing ckd ≫ notckd (xem audit)"]
    df = _dedup(df, meta, apply=True)
    return _finish(df, "y", meta)


# ----------------------------------------------------------------------------- DS-08 Cleveland
CLEV_COLS = ["age", "sex", "cp", "trestbps", "chol", "fbs", "restecg", "thalach", "exang", "oldpeak", "slope", "ca", "thal", "num"]


def _cleveland():
    folder = "DS-08_HeartDisease_Cleveland"
    raw, h = _zip_bytes(folder, "heart_disease.zip", "processed.cleveland.data")
    df = pd.read_csv(io.BytesIO(raw), header=None, names=CLEV_COLS, na_values="?")
    meta = _base("DS-08", "Heart Disease (Cleveland, processed 14 attr.)", "heart", folder,
                 "heart_disease.zip:processed.cleveland.data", UCI_CC,
                 "Heart Disease. UCI doi:10.24432/C52P4X; Detrano et al. 1989, Am. J. Cardiology (theo UCI)",
                 "y = 1{num > 0} (hẹp > 50% ít nhất một mạch vành trên angiography); 0 = num 0")
    meta["sha256"] = h
    df["y"] = (df.pop("num") > 0).astype(int)
    levels = {"cp": [1, 2, 3, 4], "restecg": [0, 1, 2], "thal": [3, 6, 7]}
    for c, lv in levels.items():
        df[c] = df[c].map({v: float(i) for i, v in enumerate(lv)})
    df = _num(df, [c for c in df.columns if c != "y"])
    meta["nominal"] = list(levels)
    meta["nominal_levels"] = {c: {i: v for i, v in enumerate(lv)} for c, lv in levels.items()}
    meta["ordinal"] = ["slope", "ca"]
    meta["cleaning"] = ["'?' → NaN (ca: 4, thal: 2)", "cp/restecg/thal → mã 0..k-1 (nominal)"]
    df = _dedup(df, meta, apply=True)
    return _finish(df, "y", meta)


# ----------------------------------------------------------------------------- DS-09 Pima (OpenML 37)
def _pima():
    folder = "DS-09_Pima_OpenML37"
    raw, h = _file_bytes(folder, "diabetes.arff")
    df = _read_arff(raw)
    meta = _base("DS-09", "Pima Indians Diabetes (OpenML 37)", "endocrine", folder, "diabetes.arff", OML_PUB,
                 "Smith et al. 1988 (Proc. SCAMC, 261–265); OpenML d/37",
                 "y=1: class='tested_positive' (tiêu chí WHO, xem mô tả OpenML), 0: 'tested_negative'")
    meta["sha256"] = h
    df["y"] = (df.pop("class") == "tested_positive").astype(int)
    df = _num(df, [c for c in df.columns if c != "y"])
    zero_na = ["plas", "pres", "skin", "insu", "mass"]
    meta["zeros_recoded_missing"] = {c: int((df[c] == 0).sum()) for c in zero_na}
    for c in zero_na:
        df.loc[df[c] == 0, c] = np.nan
    meta["cleaning"] = ["0 không hợp lý sinh lý ở plas/pres/skin/insu/mass → NaN"]
    meta["missing_informative"] = ["insu (0→NaN ~49%)", "skin (~30%)"]
    df = _dedup(df, meta, apply=True)
    return _finish(df, "y", meta)


# ----------------------------------------------------------------------------- DS-10 WDBC
def _wdbc():
    folder = "DS-10_WDBC"
    raw, h = _zip_bytes(folder, "breast_cancer_wisconsin_diagnostic.zip", "wdbc.data")
    feats = [f"{a}_{s}" for s in ("mean", "se", "worst") for a in
             ("radius", "texture", "perimeter", "area", "smoothness", "compactness", "concavity",
              "concave_points", "symmetry", "fractal_dimension")]
    df = pd.read_csv(io.BytesIO(raw), header=None, names=["ID", "Diagnosis"] + feats)
    meta = _base("DS-10", "Breast Cancer Wisconsin (Diagnostic)", "breast", folder,
                 "breast_cancer_wisconsin_diagnostic.zip:wdbc.data", UCI_CC,
                 "Wolberg, Mangasarian, Street, Street. UCI doi:10.24432/C5DW2B; Street et al. 1993 SPIE 1905",
                 "y=1: Diagnosis=M (malignant), 0: B")
    meta["sha256"] = h
    meta["id_duplicates"] = int(df["ID"].duplicated().sum())
    meta["excluded_columns"] = {"ID": "id", "Diagnosis": "nguồn nhãn"}
    df["y"] = (df.pop("Diagnosis") == "M").astype(int)
    df = df.drop(columns=["ID"])
    df = _num(df, feats)
    df = _dedup(df, meta, apply=True)
    return _finish(df, "y", meta)


# ----------------------------------------------------------------------------- DS-11 Haberman (OpenML 43)
def _haberman():
    folder = "DS-11_Haberman_OpenML43"
    raw, h = _file_bytes(folder, "haberman.arff")
    df = _read_arff(raw)
    df.columns = ["age", "year_of_operation", "positive_axillary_nodes", "status"]
    meta = _base("DS-11", "Haberman's Survival (OpenML 43)", "breast (survival)", folder, "haberman.arff", OML_PUB,
                 "Haberman 1976 (theo mô tả OpenML); UCI 'Haberman's Survival' doi:10.24432/C5XK51; OpenML d/43",
                 "y=1: Survival_status=2 (chết trong 5 năm sau mổ), 0: sống ≥ 5 năm")
    meta["sha256"] = h
    df["y"] = (df.pop("status") == "2").astype(int)
    df = _num(df, [c for c in df.columns if c != "y"])
    meta["cleaning"] = ["year_of_operation (nominal trong ARFF) → số"]
    # chỉ 3 biến nguyên độ phân giải thấp → dòng trùng có thể là bệnh nhân khác thật → KHÔNG dedup
    df = _dedup(df, meta, apply=False)
    meta["notes"] = ["dòng trùng giữ lại: 3 biến nguyên, trùng ngẫu nhiên giữa bệnh nhân khác nhau là hợp lý"]
    return _finish(df, "y", meta)


# ----------------------------------------------------------------------------- DS-12 Vertebral column (OpenML 1524)
def _vertebral():
    folder = "DS-12_VertebralColumn_OpenML1524"
    raw, h = _file_bytes(folder, "vertebra-column.arff")
    df = _read_arff(raw)
    df.columns = ["pelvic_incidence", "pelvic_tilt", "lumbar_lordosis_angle", "sacral_slope", "pelvic_radius",
                  "grade_of_spondylolisthesis", "Class"]
    meta = _base("DS-12", "Vertebral Column 2C (OpenML 1524)", "spine", folder, "vertebra-column.arff", OML_PUB,
                 "Barreto, Rocha Neto, da Mota Filho; UCI 'Vertebral Column' (id 212) doi:10.24432/C5K89B; OpenML d/1524",
                 "y=1: Abnormal (Disk Hernia ∪ Spondylolisthesis), 0: Normal. Mã ARFF '1'=Abnormal suy ra từ số lượng (210 vs 100, khớp mô tả)")
    meta["sha256"] = h
    df = _num(df, [c for c in df.columns if c != "Class"])
    vc = df["Class"].value_counts()
    assert vc.get("1") == 210 and vc.get("2") == 100, vc
    df["y"] = (df.pop("Class") == "1").astype(int)
    resid = (df["pelvic_incidence"] - df["pelvic_tilt"] - df["sacral_slope"]).abs()
    meta["identity_PI_eq_PT_plus_SS_max_abs_residual"] = float(resid.max())
    meta["notes"] = ["tên cột theo thứ tự mô tả OpenML/UCI; pelvic_incidence = pelvic_tilt + sacral_slope (đẳng thức hình học)"]
    df = _dedup(df, meta, apply=True)
    return _finish(df, "y", meta)


# ----------------------------------------------------------------------------- DS-13 Thoracic surgery (OpenML 4329)
def _thoracic():
    folder = "DS-13_ThoracicSurgery_OpenML4329"
    raw, h = _file_bytes(folder, "thoracic_surgery.arff")
    df = _read_arff(raw)
    meta = _base("DS-13", "Thoracic Surgery 1-year survival (OpenML 4329)", "lung (surgery)", folder,
                 "thoracic_surgery.arff", OML_PUB,
                 "Zięba, Tomczak, Lubicz, Świątek 2014, Applied Soft Computing (theo UCI); UCI 'Thoracic Surgery Data' (id 277) doi:10.24432/C5Z60N; OpenML d/4329",
                 "y=1: Risk1Yr=T (tử vong trong 1 năm sau mổ), 0: F")
    meta["sha256"] = h
    df["y"] = (df.pop("Risk1Yr") == "T").astype(int)
    for c in ["PRE7", "PRE8", "PRE9", "PRE10", "PRE11", "PRE17", "PRE19", "PRE25", "PRE30", "PRE32"]:
        df[c] = _yn(df[c], "T", "F")
    df["PRE6"] = df["PRE6"].map({"PRZ0": 0.0, "PRZ1": 1.0, "PRZ2": 2.0})
    df["PRE14"] = df["PRE14"].map({"OC11": 0.0, "OC12": 1.0, "OC13": 2.0, "OC14": 3.0})
    dgn = sorted(df["DGN"].dropna().unique())
    df["DGN"] = df["DGN"].map({v: float(i) for i, v in enumerate(dgn)})
    df = _num(df, [c for c in df.columns if c != "y"])
    meta["nominal"] = ["DGN"]
    meta["nominal_levels"] = {"DGN": dict(enumerate(dgn))}
    meta["ordinal"] = ["PRE6", "PRE14"]
    meta["cleaning"] = ["T/F → 1/0", "PRE6 PRZ0..2 → 0..2 (Zubrod)", "PRE14 OC11..14 → 0..3 (kích thước u)", "DGN → mã nominal"]
    df = _dedup(df, meta, apply=True)
    return _finish(df, "y", meta)


# ----------------------------------------------------------------------------- DS-14 Heart failure
HF_HORIZON_DAYS = 60


def _heart_failure():
    folder = "DS-14_HeartFailure"
    raw, h = _zip_bytes(folder, "heart_failure_clinical_records.zip", "heart_failure_clinical_records_dataset.csv")
    df = pd.read_csv(io.BytesIO(raw))
    meta = _base("DS-14", "Heart Failure Clinical Records (60-day mortality)", "heart", folder,
                 "heart_failure_clinical_records.zip:heart_failure_clinical_records_dataset.csv", UCI_CC,
                 "Heart Failure Clinical Records. UCI doi:10.24432/C5Z89R; Chicco & Jurman 2020, BMC Med. Inform. Decis. Mak. (theo UCI); Ahmad et al. 2017 PLoS ONE [UNVERIFIED]",
                 "y=1: DEATH_EVENT=1 với time ≤ 60 ngày; y=0: time > 60 ngày; loại: kiểm duyệt (DEATH_EVENT=0) trước 60 ngày")
    meta["sha256"] = h
    T = HF_HORIZON_DAYS
    pos = (df["DEATH_EVENT"] == 1) & (df["time"] <= T)
    neg = df["time"] > T
    meta["rows_removed"]["censored_before_horizon"] = int((~(pos | neg)).sum())
    df = df[pos | neg].copy()
    df["y"] = ((df["DEATH_EVENT"] == 1) & (df["time"] <= T)).astype(int)
    meta["excluded_columns"] = {"time": "thời gian theo dõi (leakage mạnh)", "DEATH_EVENT": "nguồn nhãn"}
    df = df.drop(columns=["time", "DEATH_EVENT"])
    df = _num(df, [c for c in df.columns if c != "y"])
    meta["notes"] = ["platelets có giá trị thập phân (vd. 263358.03) → có thể đã impute bằng trung bình ở nguồn [UNVERIFIED]"]
    df = _dedup(df, meta, apply=True)
    return _finish(df, "y", meta)


# ----------------------------------------------------------------------------- DS-15 Diabetic retinopathy
DR_NAMES = ["quality", "pre_screening", "ma_a05", "ma_a06", "ma_a07", "ma_a08", "ma_a09", "ma_a10",
            "ex_1", "ex_2", "ex_3", "ex_4", "ex_5", "ex_6", "ex_7", "ex_8",
            "macula_opticdisc_distance", "opticdisc_diameter", "am_fm_classification", "Class"]


def _diabetic_retinopathy():
    folder = "DS-15_DiabeticRetinopathy"
    raw, h = _zip_bytes(folder, "diabetic_retinopathy_debrecen.zip", "messidor_features.arff")
    df = _read_arff(raw)
    df.columns = DR_NAMES
    meta = _base("DS-15", "Diabetic Retinopathy Debrecen (Messidor features)", "eye", folder,
                 "diabetic_retinopathy_debrecen.zip:messidor_features.arff", UCI_CC,
                 "Antal & Hajdu 2014, Knowledge-Based Systems doi:10.1016/j.knosys.2013.12.023 (theo UCI); UCI doi:10.24432/C5XP4P",
                 "y=1: Class=1 (có dấu hiệu DR; Messidor grade 1–3), 0: không")
    meta["sha256"] = h
    df = _num(df, DR_NAMES)
    df["y"] = df.pop("Class").astype(int)
    meta["notes"] = ["feature là output của thuật toán xử lý ảnh (pre_screening, am_fm_classification là output bộ phân loại khác)",
                     "Messidor: có thể nhiều ảnh/bệnh nhân (2 mắt) → không độc lập [UNVERIFIED]"]
    df = _dedup(df, meta, apply=True)
    return _finish(df, "y", meta)


DATASETS = {
    "DS-01": lambda: _ilpd(True),
    "DS-01-keep18": lambda: _ilpd(False),
    "DS-02": _hcv,
    "DS-03": _hepatitis,
    "DS-04": _cirrhosis,
    "DS-05": _bupa,
    "DS-07": _ckd,
    "DS-08": _cleveland,
    "DS-09": _pima,
    "DS-10": _wdbc,
    "DS-11": _haberman,
    "DS-12": _vertebral,
    "DS-13": _thoracic,
    "DS-14": _heart_failure,
    "DS-15": _diabetic_retinopathy,
}


def load(ds_id: str):
    """Return (X: DataFrame float64 with NaN, y: Series int {0,1}, meta: dict). Deterministic."""
    if ds_id not in DATASETS:
        raise KeyError(f"unknown dataset {ds_id}; available: {list(DATASETS)}")
    return DATASETS[ds_id]()


def ebm_feature_types(meta: dict) -> list:
    return ["nominal" if c in meta["nominal"] else "continuous" for c in meta["features"]]


def selftest() -> None:
    for ds in DATASETS:
        X1, y1, m1 = load(ds)
        X2, y2, _ = load(ds)
        assert X1.equals(X2) and y1.equals(y2), f"{ds}: non-deterministic"
        assert len(X1) == len(y1) == m1["n"] and X1.shape[1] == m1["d"]
        assert all(pd.api.types.is_float_dtype(t) for t in X1.dtypes), ds
        assert set(y1.unique()) == {0, 1}, ds
        for c in m1["excluded_columns"]:
            assert c not in X1.columns, f"{ds}: excluded column {c} present"
        for c in m1["nominal"]:
            assert X1[c].dropna().between(0, 254).all() and (X1[c].dropna() % 1 == 0).all(), (ds, c)
        lc = [c.lower() for c in X1.columns]
        for bad in ("class", "status", "selector", "time", "n_days", "drinks", "num", "death_event", "diagnosis", "category"):
            assert bad not in lc, f"{ds}: suspicious column {bad}"
        print(f"{ds:14s} n={m1['n']:4d} d={m1['d']:2d} pos={m1['n_pos']:3d} ({m1['prevalence']:.3f}) "
              f"missing_cells={m1['missing_cells']} removed={m1['rows_removed']}")
    print("selftest OK")


def export_processed() -> None:
    out = ROOT / "data" / "processed"
    out.mkdir(parents=True, exist_ok=True)
    for ds in DATASETS:
        X, y, _ = load(ds)
        X.assign(y=y).to_csv(out / f"{ds}.csv", index=False)
    print("exported to", out)


if __name__ == "__main__":
    if "--export" in sys.argv:
        export_processed()
    selftest()
