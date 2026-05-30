from __future__ import annotations

import json
from pathlib import Path
from typing import Any

VALID_STATUSES = {"todo", "in_progress", "blocked", "done", "cancelled"}
VALID_PRIORITIES = {"low", "medium", "high", "critical"}


class ValidationError(Exception):
    """Raised when feature_list.json does not match the harness contract."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def load_feature_list(path: str | Path) -> dict[str, Any]:
    p = Path(path)
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValidationError(f"invalid JSON: {exc}") from exc
    _require(isinstance(data, dict), "root must be an object")
    return data


def validate_feature_list(data: dict[str, Any]) -> list[str]:
    warnings: list[str] = []
    _require(data.get("schema_version") == "agent-harness/v1", "schema_version must be agent-harness/v1")
    _require(isinstance(data.get("project"), str) and data["project"].strip(), "project must be a non-empty string")
    features = data.get("features")
    _require(isinstance(features, list), "features must be a list")

    seen_ids: set[str] = set()
    active_count = 0
    for idx, feature in enumerate(features):
        prefix = f"features[{idx}]"
        _require(isinstance(feature, dict), f"{prefix} must be an object")
        fid = feature.get("id")
        _require(isinstance(fid, str) and fid.strip(), f"{prefix}.id must be a non-empty string")
        _require(fid not in seen_ids, f"duplicate feature id: {fid}")
        seen_ids.add(fid)
        _require(isinstance(feature.get("title"), str) and feature["title"].strip(), f"{prefix}.title must be a non-empty string")
        status = feature.get("status")
        _require(status in VALID_STATUSES, f"{prefix}.status must be one of {sorted(VALID_STATUSES)}")
        priority = feature.get("priority")
        _require(priority in VALID_PRIORITIES, f"{prefix}.priority must be one of {sorted(VALID_PRIORITIES)}")
        _require(isinstance(feature.get("passes"), bool), f"{prefix}.passes must be boolean")
        verification = feature.get("verification", [])
        _require(isinstance(verification, list), f"{prefix}.verification must be a list")
        _require(all(isinstance(v, str) and v.strip() for v in verification), f"{prefix}.verification entries must be non-empty strings")
        if status == "done":
            _require(feature["passes"] is True, f"{prefix} is done but passes is not true")
            _require(len(verification) > 0, f"{prefix} is done but has no verification evidence")
        if status == "in_progress":
            active_count += 1

    if active_count > 1:
        warnings.append(f"{active_count} features are in_progress; prefer one active feature per agent session")
    return warnings


def validate_file(path: str | Path) -> list[str]:
    return validate_feature_list(load_feature_list(path))
