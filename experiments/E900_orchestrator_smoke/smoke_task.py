"""E900 — orchestrator smoke task: exercises the full dependency chain in < 1 min on 1 CPU.

Checks (written to experiments/E900_orchestrator_smoke/out/<run_id>.json):
  ILPD sha256 matches the registry value; project package imports; logistic-regression 5-fold AUROC on ILPD
  (deterministic, should be ~0.75); one forward/backward pass of the torch PQC simulator (2 qubits) and of a
  small hybrid model; library versions. Any exception -> non-zero exit (job marked failed).
"""
import hashlib
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
t0 = time.time()
from src.kqml.data import ILPD_PATH, load_ilpd, xy  # noqa: E402

res = {"run_id": os.environ.get("KQML_RUN_ID", "manual"), "cpu_arg": sys.argv[1] if len(sys.argv) > 1 else None}
res["ilpd_sha256_ok"] = hashlib.sha256(ILPD_PATH.read_bytes()).hexdigest() == (
    "087742ae192b7391e194eba5b332cadbc230a7f847289a6a1684539a7905bac3")
from sklearn.linear_model import LogisticRegression  # noqa: E402
from sklearn.model_selection import StratifiedKFold, cross_val_score  # noqa: E402
from sklearn.pipeline import make_pipeline  # noqa: E402
from sklearn.impute import SimpleImputer  # noqa: E402
from sklearn.preprocessing import StandardScaler  # noqa: E402

X, y = xy(load_ilpd(drop_18=True))
pipe = make_pipeline(SimpleImputer(), StandardScaler(), LogisticRegression(max_iter=2000, class_weight="balanced"))
res["lr_auc_5fold"] = float(cross_val_score(pipe, X, y, cv=StratifiedKFold(5, shuffle=True, random_state=0),
                                            scoring="roc_auc").mean())
import torch  # noqa: E402
from src.kqml.models import HybridModel  # noqa: E402

m = HybridModel(9, latent_dim=2, backbone="kan", head="pqc", seed=0, kan_fast=True, pqc_backend="torch")
xb = torch.randn(8, 9)
loss = m(xb).sum()
loss.backward()
res["hybrid_forward_ok"] = bool(torch.isfinite(loss).item())
import importlib.metadata as md  # noqa: E402
res["versions"] = {p: md.version(p) for p in ("torch", "pykan", "pennylane", "scikit-learn", "numpy")}
res["python"] = sys.version.split()[0]
res["seconds"] = round(time.time() - t0, 2)
assert res["ilpd_sha256_ok"] and res["hybrid_forward_ok"] and 0.6 < res["lr_auc_5fold"] < 0.9, res
out = ROOT / "experiments/E900_orchestrator_smoke/out"
out.mkdir(parents=True, exist_ok=True)
(out / f"{res['run_id']}.json").write_text(json.dumps(res, indent=2))
print(json.dumps(res))
