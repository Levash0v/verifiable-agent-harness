#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path

VALID_STATUSES = {"todo", "in_progress", "blocked", "done", "cancelled"}
VALID_PRIORITIES = {"low", "medium", "high", "critical"}


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> int:
    path = Path("feature_list.json")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"cannot read {path}: {exc}")
    if data.get("schema_version") != "agent-harness/v1":
        fail("schema_version must be agent-harness/v1")
    if not isinstance(data.get("project"), str) or not data["project"].strip():
        fail("project must be a non-empty string")
    features = data.get("features")
    if not isinstance(features, list):
        fail("features must be a list")
    seen = set()
    in_progress = 0
    for idx, f in enumerate(features):
        if not isinstance(f, dict):
            fail(f"features[{idx}] must be an object")
        fid = f.get("id")
        if not isinstance(fid, str) or not fid.strip():
            fail(f"features[{idx}].id must be a non-empty string")
        if fid in seen:
            fail(f"duplicate feature id: {fid}")
        seen.add(fid)
        if f.get("status") not in VALID_STATUSES:
            fail(f"{fid}.status must be one of {sorted(VALID_STATUSES)}")
        if f.get("priority") not in VALID_PRIORITIES:
            fail(f"{fid}.priority must be one of {sorted(VALID_PRIORITIES)}")
        if not isinstance(f.get("passes"), bool):
            fail(f"{fid}.passes must be boolean")
        verification = f.get("verification", [])
        if not isinstance(verification, list) or not all(isinstance(v, str) and v.strip() for v in verification):
            fail(f"{fid}.verification must be a list of non-empty strings")
        if f["status"] == "done" and (f["passes"] is not True or not verification):
            fail(f"{fid} is done but lacks passes=true or verification")
        if f["status"] == "in_progress":
            in_progress += 1
    if in_progress > 1:
        print(f"WARN: {in_progress} features are in_progress; prefer one active feature per session")
    print(f"OK: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
