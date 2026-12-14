#!/usr/bin/env python3
"""Rebuild the CIR-05 summary from the pinned indexed-job YAML, without running jobs."""
from __future__ import annotations
import hashlib, json
from decimal import Decimal
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "jobs-index.yaml"
OUTPUT = ROOT / "index-census.json"
EXPECTED_COMMIT = "4c0f4763c92ec74353e8eaa75cf6883f7b2b6946"
EXPECTED_BLOB = "f0dc73753355a6ddf64af0be862d43cc0c4ace10"
raw = SOURCE.read_bytes()
blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + bytes([0]) + raw).hexdigest()
if blob != EXPECTED_BLOB:
    raise SystemExit(f"Git blob mismatch: {blob}")
parsed = yaml.safe_load(raw)
jobs = parsed["jobs"]
def count(predicate):
    return sum(1 for job in jobs if predicate(job))
def dist(key):
    return {value: sum(1 for job in jobs if job.get(key) == value)
            for value in sorted({job.get(key) for job in jobs})}
result = {
    "source": {
        "repository": "CentralInfraCore/cic-factory",
        "commit": EXPECTED_COMMIT,
        "path": "jobs/index.yaml",
        "git_blob_sha": blob,
        "raw_sha256": hashlib.sha256(raw).hexdigest(),
        "generated_at": "2026-12-03T21:55:13Z"
    },
    "unit": "indexed job record; parent-linked records are not independent tasks",
    "n": len(jobs),
    "status": dist("status"),
    "levels": dist("level"),
    "parent_linked": count(lambda job: bool(job.get("parent"))),
    "cost_turn_coverage": {
        "both": count(lambda job: "cost_usd" in job and "turns" in job),
        "turns_only": count(lambda job: "cost_usd" not in job and "turns" in job),
        "neither": count(lambda job: "cost_usd" not in job and "turns" not in job)
    },
    "timestamps": {
        "completed": count(lambda job: bool(job.get("completed"))),
        "start_and_completion": count(lambda job: bool(job.get("started")) and bool(job.get("completed"))),
        "pending_without_start": count(lambda job: job.get("status") == "pending" and not job.get("started"))
    },
    "cost_usd": {
        "sum_of_record_values": str(sum((Decimal(str(job["cost_usd"])) for job in jobs if "cost_usd" in job), Decimal(0))),
        "declared_rounded_total": parsed["totals"]["cost_usd"]
    },
    "limitations": [
        "Not a census of all considered, rejected, deleted, or unrecorded work.",
        "Pending is right-censored; error is heterogeneous.",
        "Missing cost or review fields do not mean zero effort or no review.",
        "No active-time denominator or control group; no causal productivity or agent-independence inference.",
        "Forms-oracle cost/turn and POC-A2 149/150 test-count discrepancies remain unresolved."
    ]
}
OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
