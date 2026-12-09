"""E020 post-hoc (KHÔNG khai báo trước — chỉ để diễn giải; không dùng cho selection).

Lý do: trên DS-15, LR (mô hình cộng tính tuyến tính) ≥ EBM_pair, gợi ý Δ(EBM_pair − EBM_main) có thể phản ánh
khó khăn của EBM main-effects với feature cộng tuyến mạnh chứ không phải interaction thật. Kiểm tra thêm:
  * EBM_pair − LR  (pair model so với mô hình cộng tính tuyến tính)
  * HGB_add − LR   (GBDT cộng tính có underfit so với LR không → contrast HGB_full − HGB_add bị phóng đại)
Cùng corrected resampled t-test, cùng fold (rep < n_rep) như run.py. Output: results_posthoc.json.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run  # noqa: E402

rows = [json.loads(l) for l in (HERE / "results_folds.jsonl").read_text().splitlines()]
rows = [r for r in rows if r["rep"] < run.n_rep(r["ds"])]
out = {}
for ds in sorted({r["ds"] for r in rows}):
    rs = [r for r in rows if r["ds"] == ds]
    ntr = sum(r["n_train"] for r in rs) / len(rs)
    nte = sum(r["n_test"] for r in rs) / len(rs)
    out[ds] = {}
    for a, b in (("EBM_pair", "LR"), ("HGB_add", "LR"), ("HGB_full", "LR")):
        out[ds][f"{a}-{b}"] = {
            "auroc": run.nb_test([r["metrics"][a]["auroc"] - r["metrics"][b]["auroc"] for r in rs], ntr, nte),
            "logloss_gain": run.nb_test([r["metrics"][b]["logloss"] - r["metrics"][a]["logloss"] for r in rs], ntr, nte)}
(HERE / "results_posthoc.json").write_text(json.dumps(out, indent=1))
for ds, d in out.items():
    print(ds, {k: f"{v['auroc']['mean']:+.4f} [{v['auroc']['ci95'][0]:+.4f},{v['auroc']['ci95'][1]:+.4f}]" for k, v in d.items()})
