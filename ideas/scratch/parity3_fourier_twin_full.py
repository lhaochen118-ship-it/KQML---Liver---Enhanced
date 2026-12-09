"""Scratch biến thể công bằng hơn: twin = Fourier main effects trên MỌI feature (như pqc_matched thấy mọi feature)
+ tích tensor trên feature của hyperedge thật. Cùng split/test E040; C chọn trên val. Seeds 0-4. Không đăng ký."""
import sys, json
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from parity3_fourier_twin import feats, setup
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

def F(X, cols, K):
    mains = [feats(X, [c], K) for c in range(X.shape[1]) if c not in cols]
    return np.hstack([feats(X, cols, K)] + mains)

for n in (200, 1000):
    out = []
    for s in range(5):
        S = setup("parity3", n, s)
        X, y, tr, va = S["X"], S["y"], S["tr"], S["va"]
        Xte, yte = np.nan_to_num(S["test"].X), S["test"].y.astype(int)
        cols = sorted({int(i) for h in S["task"].gt.hyperedges for i in h})
        best = max(((roc_auc_score(y[va], LogisticRegression(C=C, max_iter=5000).fit(F(X[tr], cols, 1), y[tr]).predict_proba(F(X[va], cols, 1))[:, 1]), C) for C in [0.01, 0.03, 0.1, 0.3, 1, 3, 10]))
        m = LogisticRegression(C=best[1], max_iter=5000).fit(F(np.vstack([X[tr], X[va]]), cols, 1), np.concatenate([y[tr], y[va]]))
        out.append(roc_auc_score(yte, m.predict_proba(F(Xte, cols, 1))[:, 1]))
    print(json.dumps({"n": n, "K": 1, "variant": "mains_all+tensor_hyperedge", "test_auroc": [round(v, 4) for v in out], "mean": round(float(np.mean(out)), 4)}))
