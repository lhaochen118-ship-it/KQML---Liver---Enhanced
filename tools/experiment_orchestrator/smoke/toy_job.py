"""Toy experiment for orchestrator tests: writes N JSONL rows to the given path (relative to cwd)."""
import json
import os
import sys
from pathlib import Path

out, n = Path(sys.argv[1]), int(sys.argv[2])
if os.environ.get("TOY_FAIL") == "1":
    sys.exit(3)
out.parent.mkdir(parents=True, exist_ok=True)
with open(out, "w") as f:
    for i in range(n):
        f.write(json.dumps({"i": i, "job": os.environ.get("ORCH_JOB_ID")}) + "\n")
