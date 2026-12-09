"""Job manifest (Master Prompt V3.2 §18.3): one JobSpec per independently runnable unit.

A jobset is a YAML file under experiments/registry/jobsets/. Every job carries the fields required by §18.3
(experiment/hypothesis IDs, method, dataset version, split, seed policy, config hash, commit hash, dependencies,
resource estimate, priority, timeout, output schema). The job id is deterministic: <name>-<config_hash[:8]>,
so re-planning the same job never creates a duplicate (idempotency, §18.6).
"""
from __future__ import annotations

import hashlib
import json
import subprocess
from dataclasses import asdict, dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]

# fields that define *what is computed*; changing any of them changes the config hash (and the job id)
HASHED_FIELDS = ("experiment", "method", "dataset", "split", "seed", "entry", "args", "env", "outputs")


@dataclass
class OutputSpec:
    remote: str                      # path relative to the repo root where the entry script writes the file
    dest: str | None = None          # where the validated file is stored locally (default: same as remote)
    type: str = "jsonl"              # jsonl | json | csv | any
    required_keys: list[str] = field(default_factory=list)
    unique_keys: list[str] = field(default_factory=list)
    filter: dict = field(default_factory=dict)       # only rows matching these key=value are counted
    expected_rows: int | None = None                 # after filter; None = at least one row


@dataclass
class JobSpec:
    name: str
    experiment: str
    hypothesis: str
    method: str
    dataset: str
    split: str
    seed: str
    entry: str                        # script path relative to repo root
    args: list[str] = field(default_factory=list)
    run_args: list[str] = field(default_factory=list)  # execution-only args (e.g. n_jobs): appended, NOT hashed
    env: dict = field(default_factory=dict)          # non-secret env vars only
    outputs: list[OutputSpec] = field(default_factory=list)
    depends_on: list[str] = field(default_factory=list)   # job names in the same jobset
    executor: str = "any"             # local | kaggle | any
    priority: int = 50                # higher runs first
    timeout_s: int = 6 * 3600
    max_retries: int = 2
    resources: dict = field(default_factory=dict)    # cpus, ram_gb, est_cpu_hours
    commit: str = ""                  # filled at plan time (git HEAD)
    notes: str = ""

    @property
    def config_hash(self) -> str:
        d = asdict(self)
        blob = json.dumps({k: d[k] for k in HASHED_FIELDS}, sort_keys=True, default=str)
        return hashlib.sha256(blob.encode()).hexdigest()

    @property
    def job_id(self) -> str:
        return f"{self.name}-{self.config_hash[:8]}"

    def manifest(self) -> dict:
        d = asdict(self)
        d.update(job_id=self.job_id, config_hash=self.config_hash)
        return d


def git_head() -> str:
    return subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()


def git_dirty(paths: list[str]) -> list[str]:
    out = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "--", *paths], capture_output=True,
                         text=True).stdout
    return [line[3:] for line in out.splitlines() if line.strip()]


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_jobset(path: str | Path) -> tuple[str, list[JobSpec]]:
    """Expand a jobset YAML. Supports `matrix` blocks: {vars: {k: [..]}, template: {...}} with {k} placeholders."""
    raw = yaml.safe_load(Path(path).read_text())
    name = raw["jobset"]
    defaults = raw.get("defaults", {})
    jobs: list[JobSpec] = []

    def build(d: dict) -> JobSpec:
        d = {**defaults, **d}
        outs = [OutputSpec(**o) for o in d.pop("outputs", [])]
        return JobSpec(outputs=outs, **d)

    for item in raw.get("jobs", []):
        if "matrix" in item:
            m = item["matrix"]
            keys = list(m["vars"])
            combos = [{}]
            for k in keys:
                combos = [{**c, k: v} for c in combos for v in m["vars"][k]]
            for c in combos:
                jobs.append(build(_fmt(m["template"], c)))
        else:
            jobs.append(build(item))
    names = [j.name for j in jobs]
    dup = {n for n in names if names.count(n) > 1}
    if dup:
        raise ValueError(f"duplicate job names in {path}: {sorted(dup)}")
    for j in jobs:
        missing = set(j.depends_on) - set(names)
        if missing:
            raise ValueError(f"{j.name}: unknown dependencies {missing}")
    _check_acyclic(jobs)
    return name, jobs


def _fmt(obj, ctx):
    if isinstance(obj, str):
        return obj.format(**ctx)
    if isinstance(obj, list):
        return [_fmt(v, ctx) for v in obj]
    if isinstance(obj, dict):
        return {k: _fmt(v, ctx) for k, v in obj.items()}
    return obj


def _check_acyclic(jobs: list[JobSpec]):
    deps = {j.name: set(j.depends_on) for j in jobs}
    seen, stack = set(), set()

    def visit(n):
        if n in stack:
            raise ValueError(f"dependency cycle at {n}")
        if n in seen:
            return
        stack.add(n)
        for m in deps[n]:
            visit(m)
        stack.discard(n)
        seen.add(n)

    for n in deps:
        visit(n)
