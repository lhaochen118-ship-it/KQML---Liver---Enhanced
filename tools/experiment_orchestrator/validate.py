"""Output validation before a result is recorded (V3.2 §18.3 'Collect'): existence, checksum, schema, row counts,
duplicate keys. A submitted/queued/finished job is NOT a completed experiment until this returns ok=True."""
from __future__ import annotations

import csv
import json
from pathlib import Path

from .spec import OutputSpec, sha256_file


def _match(row: dict, flt: dict) -> bool:
    return all(str(row.get(k)) == str(v) for k, v in flt.items())


def validate_output(path: Path, spec: OutputSpec) -> dict:
    res = {"path": str(path), "ok": False, "errors": []}
    if not path.exists():
        res["errors"].append("missing")
        return res
    res["sha256"] = sha256_file(path)
    res["bytes"] = path.stat().st_size
    rows: list[dict] = []
    try:
        if spec.type == "jsonl":
            for i, line in enumerate(path.read_text().splitlines()):
                if line.strip():
                    rows.append(json.loads(line))
        elif spec.type == "json":
            obj = json.loads(path.read_text())
            rows = obj if isinstance(obj, list) else [obj]
        elif spec.type == "csv":
            with open(path) as f:
                rows = list(csv.DictReader(f))
    except Exception as e:  # malformed file
        res["errors"].append(f"parse: {e!r}")
        return res
    if spec.type != "any":
        sel = [r for r in rows if _match(r, spec.filter)]
        res["rows_total"], res["rows_selected"] = len(rows), len(sel)
        for k in spec.required_keys:
            bad = sum(1 for r in sel if k not in r)
            if bad:
                res["errors"].append(f"{bad} rows missing key {k!r}")
        if spec.unique_keys:
            keys = [tuple(str(r.get(k)) for k in spec.unique_keys) for r in sel]
            dups = len(keys) - len(set(keys))
            if dups:
                res["errors"].append(f"{dups} duplicate rows on {spec.unique_keys}")
            res["rows_unique"] = len(set(keys))
        n = res.get("rows_unique", len(sel))
        if spec.expected_rows is not None and n != spec.expected_rows:
            res["errors"].append(f"expected {spec.expected_rows} rows, found {n}")
        if spec.expected_rows is None and n == 0:
            res["errors"].append("no rows")
    res["ok"] = not res["errors"]
    return res
