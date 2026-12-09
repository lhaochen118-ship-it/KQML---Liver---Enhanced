#!/usr/bin/env python3
"""P3.6 — Đối chiếu 18 bản ghi trong Table 8 (Appendix) của Donaire et al. (2026),
Engineering Applications of Artificial Intelligence 164:113240, DOI 10.1016/j.engappai.2025.113240,
với CSV ILPD gốc (583 dòng) và với danh sách drop_idx của notebook KQML-Liver (cell 11).

Nguồn Table 8: bản PDF toàn văn lấy từ kho Vilnius University
(https://epublications.vu.lt/object/elaba:268901875/268901875.pdf), trích bằng `pdftotext -layout`
ngày 2026-12-09. Cột Gender trong Table 8 KHÔNG được dùng để khớp (mã hoá trong bảng mâu thuẫn với
mô tả "0 = Female" trong §4.2 của paper; xem ILPD_LITERATURE.md). Selector: 1 = sick, 0 = healthy.

Chạy (chỉ đọc data/raw):  python3 literature/scripts/match_donaire_table8.py
"""
import os
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CSV = os.path.join(ROOT, "data", "raw", "IndianLiverPatientDataset(ILPD).csv")

# Age Gender TB DB Alkphos Sgpt Sgot TP ALB A/G Selector  (Table 8, theo thứ tự trong paper)
TABLE8 = """18 0 1.8 0.7 178 35 36 6.8 3.6 1.10 1
17 0 0.9 0.2 224 36 45 6.9 4.2 1.55 1
24 0 1.0 0.2 189 52 31 8.0 4.8 1.50 1
60 0 2.2 1.0 271 45 52 6.1 2.9 0.90 0
60 0 0.8 0.2 215 24 17 6.3 3.0 0.90 0
38 1 2.6 1.2 410 59 57 5.6 3.0 0.80 0
35 0 2.0 1.1 226 33 135 6.0 2.7 0.80 0
11 0 0.7 0.1 592 26 29 7.1 4.2 1.40 0
65 0 0.7 0.2 265 30 28 5.2 1.8 0.52 0
36 0 5.3 2.3 145 32 92 5.1 2.6 1.00 0
48 0 0.7 0.2 208 15 30 4.6 2.1 0.80 0
65 0 1.4 0.6 260 28 24 5.2 2.2 0.70 0
62 0 0.6 0.1 160 42 110 4.9 2.6 1.10 0
65 0 0.8 0.2 201 18 22 5.4 2.9 1.10 0
17 1 0.7 0.2 145 18 36 7.2 3.9 1.18 0
62 0 0.7 0.2 162 12 17 8.2 3.2 0.60 0
65 0 1.9 0.8 170 36 43 3.8 1.4 0.58 0
23 1 2.3 0.8 509 28 44 6.9 2.9 0.70 0"""

# drop_idx trong notebook KQML-Liver (original/notebooks/kqml-liver.ipynb, cell 11)
KQML_DROP = [134, 102, 496, 367, 33, 34, 474, 417, 493, 105, 106, 413, 414, 145, 36, 532, 182, 411]


def main():
    df = pd.read_csv(CSV)
    matched = []
    print("record | CSV idx | CSV gender | label khớp | trong KQML drop")
    for k, line in enumerate(TABLE8.splitlines(), 1):
        v = list(map(float, line.split()))
        m = df[(df.Age == v[0]) & (df.TB == v[2]) & (df.DB == v[3]) & (df.Alkphos == v[4])
               & (df.Sgpt == v[5]) & (df.Sgot == v[6]) & (df.TP == v[7]) & (df.ALB == v[8])
               & ((df["A/G"] - v[9]).abs() < 1e-6)]
        lab = 1 if v[10] == 1 else 2  # CSV: Sickness 1 = bệnh, 2 = không bệnh
        print(f"R{k:02d} | {m.index.tolist()} | {m.Gender.tolist()} | {(m.Sickness == lab).all()} | "
              f"{[i for i in m.index if i in KQML_DROP]}")
        matched += m.index.tolist()
    print("Tổng số dòng CSV khớp với 18 bản ghi:", len(matched), sorted(matched))
    print("Có trong KQML drop nhưng không thuộc Table 8:", sorted(set(KQML_DROP) - set(matched)))
    print("Thuộc Table 8 nhưng KQML không drop:", sorted(set(matched) - set(KQML_DROP)))
    print("Nhãn của 18 dòng KQML drop:", df.loc[KQML_DROP, "Sickness"].value_counts().to_dict())


if __name__ == "__main__":
    main()
