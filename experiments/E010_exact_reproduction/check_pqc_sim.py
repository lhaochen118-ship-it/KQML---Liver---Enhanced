"""Verify PQCSim (pure-torch statevector) == PennyLane TorchLayer: init, outputs, gradients; n=1..4."""
import json, sys, time
from pathlib import Path
import torch
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from src.kqml.models import PQCSim, make_pqc_layer  # noqa: E402

out = {}
for n in [1, 2, 3, 4]:
    torch.manual_seed(0); ref = make_pqc_layer(n, 13, 2)
    torch.manual_seed(0); sim = PQCSim(n, 13, 2)
    same_init = all(torch.equal(dict(ref.named_parameters())[k], v) for k, v in sim.named_parameters())
    x = (torch.rand(32, n) * 6 - 3).requires_grad_(True)
    x2 = x.detach().clone().requires_grad_(True)
    y_ref, y_sim = ref(x), sim(x2)
    g = torch.randn_like(y_sim)
    (y_ref * g).sum().backward(); (y_sim * g).sum().backward()
    d = {"same_init": same_init, "max_abs_out": (y_ref.double() - y_sim.double()).abs().max().item(),
         "max_abs_grad_x": (x.grad - x2.grad).abs().max().item(),
         "max_abs_grad_w": max((dict(ref.named_parameters())[k].grad - v.grad).abs().max().item()
                               for k, v in sim.named_parameters()),
         "dtype_ref": str(y_ref.dtype), "dtype_sim": str(y_sim.dtype)}
    for name, m in [("t_ref", ref), ("t_sim", sim)]:
        t = time.time()
        for _ in range(14): m(x.detach()).sum().backward()
        d[name] = round(time.time() - t, 4)
    out[n] = d
    print(n, d)
Path(__file__).with_name("check_pqc_sim.json").write_text(json.dumps(out, indent=2))
