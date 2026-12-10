from pathlib import Path
import json, hashlib
root = Path(__file__).resolve().parent.parent
m = json.loads((root / "HANDOFF_MANIFEST.json").read_text(encoding="utf-8"))
expected = m["files"]
actual = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()} - {"HANDOFF_MANIFEST.json"}
missing = set(expected) - actual
extra = actual - set(expected)
bad = [k for k,v in expected.items() if k in actual and hashlib.sha256((root/k).read_bytes()).hexdigest() != v]
print(f"Verified {len(expected)-len(missing)-len(bad)}/{len(expected)}; missing={sorted(missing)}; mismatched={bad}; extra={sorted(extra)}")
raise SystemExit(bool(missing or bad or extra))
