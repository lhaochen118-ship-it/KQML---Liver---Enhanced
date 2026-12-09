"""Scratch (P5, KHÔNG phải experiment đăng ký): Fourier twin cổ điển trên support khả đạt cho parity3.

Câu hỏi thông tin cho P5: trên đúng task/split/test của E040 (setup() import từ E040), một mô hình tuyến tính-logistic
trên tích tensor đặc trưng Fourier {1, cos k u, sin k u}, k <= K, u = (pi/2) x, của các feature trong light-cone
(oracle: feature của hyperedge thật) có đạt AUROC gần pqc_matched (E040: 0.887 @n=200, 0.941 @n=1000) không?
Chọn C trên val split của E040 (không nhìn test); test chỉ để báo cáo. Seeds 0-4 (exploratory).
Usage: .venv/bin/python ideas/scratch/parity3_fourier_twin.py
"""
import itertools, sys, json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "experiments" / "E040_tint_topology"), str(ROOT)]
from run import setup  # E040
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score


def feats(X, cols, K):
    per = []
    for c in cols:
        u = (np.pi / 2) * X[:, c]
        b = [np.ones_like(u)] + [f(k * u) for k in range(1, K + 1) for f in (np.cos, np.sin)]
        per.append(np.stack(b, 1))
    out = per[0]
    for P in per[1:]:
        out = np.einsum("ni,nj->nij", out, P).reshape(len(X), -1)
    return out[:, 1:]  # drop constant


def run(family, n, seed, K):
    S = setup(family, n, seed)
    X, y, tr, va = S["X"], S["y"], S["tr"], S["va"]
    Xte, yte = np.nan_to_num(S["test"].X), S["test"].y.astype(int)
    hyper = [tuple(h) for h in S["task"].gt.hyperedges] or S["true_edges"]
    cols = sorted({int(i) for h in hyper for i in h})
    Ftr, Fva, Fte = feats(X[tr], cols, K), feats(X[va], cols, K), feats(Xte, cols, K)
    best = None
    for C in [0.01, 0.03, 0.1, 0.3, 1, 3, 10, 30]:
        m = LogisticRegression(C=C, max_iter=5000).fit(Ftr, y[tr])
        s = roc_auc_score(y[va], m.predict_proba(Fva)[:, 1])
        if best is None or s > best[0]:
            best = (s, C)
    m = LogisticRegression(C=best[1], max_iter=5000).fit(np.vstack([Ftr, Fva]), np.concatenate([y[tr], y[va]]))
    return dict(family=family, n=n, seed=seed, K=K, cols=cols, n_feat=Ftr.shape[1], C=best[1],
                test_auroc=float(roc_auc_score(yte, m.predict_proba(Fte)[:, 1])))


if __name__ == "__main__":
    rows = [run("parity3", n, s, K) for n in (200, 1000) for K in (1, 2) for s in range(5)]
    for r in rows:
        print(json.dumps(r))
    for n in (200, 1000):
        for K in (1, 2):
            v = [r["test_auroc"] for r in rows if r["n"] == n and r["K"] == K]
            print(f"parity3 n={n} K={K}: mean AUROC {np.mean(v):.3f} (min {np.min(v):.3f}, max {np.max(v):.3f})")
