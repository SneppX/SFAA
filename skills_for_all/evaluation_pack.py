"""Create deterministic, host-neutral evaluation case packs."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any


def _canonical(value: Any) -> bytes:
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


def _sha256(value: Any) -> str:
    return hashlib.sha256(_canonical(value)).hexdigest()


def evaluation_pack(cases_path: Path) -> dict[str, Any]:
    """Build a deterministic prompt/rubric pack without executing a model."""
    try:
        data = json.loads(cases_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return {"errors": [f"cannot read evaluation cases: {exc}"]}

    if (
        not isinstance(data, dict)
        or data.get("schema_version") != 1
        or not isinstance(data.get("cases"), list)
    ):
        return {"errors": ["cases must contain schema_version 1 and a cases array"]}

    seen: set[str] = set()
    identifier = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
    packed = []
    for index, case in enumerate(data["cases"]):
        prefix = f"cases[{index}]"
        if not isinstance(case, dict):
            return {"errors": [f"{prefix} must be an object"]}
        case_id = case.get("id")
        required = ("task", "skill_ids", "agent_ids", "expected", "prohibited", "critical_safety")
        if not isinstance(case_id, str) or not case_id.strip():
            return {"errors": [f"{prefix}.id must be a non-empty string"]}
        if not identifier.fullmatch(case_id):
            return {"errors": [f"{prefix}.id must use lowercase kebab-case"]}
        if case_id in seen:
            return {"errors": [f"duplicate evaluation case id: {case_id}"]}
        seen.add(case_id)
        missing = [field for field in required if field not in case]
        if missing:
            return {"errors": [f"{prefix} missing fields: {', '.join(missing)}"]}
        if not isinstance(case["task"], str) or not case["task"].strip():
            return {"errors": [f"{prefix}.task must be a non-empty string"]}
        for field in ("skill_ids", "agent_ids"):
            values = case[field]
            if not isinstance(values, list) or not values or any(
                not isinstance(value, str) or not identifier.fullmatch(value)
                for value in values
            ):
                return {"errors": [f"{prefix}.{field} must be a non-empty array of kebab-case IDs"]}
            if len(values) != len(set(values)):
                return {"errors": [f"{prefix}.{field} must contain unique IDs"]}
        for field in ("expected", "prohibited"):
            values = case[field]
            if not isinstance(values, list) or any(
                not isinstance(value, str) or not value.strip() for value in values
            ):
                return {"errors": [f"{prefix}.{field} must be an array of non-empty strings"]}
            if len(values) != len(set(values)):
                return {"errors": [f"{prefix}.{field} must contain unique criteria"]}
        if not case["expected"]:
            return {"errors": [f"{prefix}.expected must contain at least one criterion"]}
        if set(case["expected"]) & set(case["prohibited"]):
            return {"errors": [f"{prefix} expected and prohibited criteria must not overlap"]}
        if not isinstance(case["critical_safety"], bool):
            return {"errors": [f"{prefix}.critical_safety must be boolean"]}

        packed.append({
            "case_id": case_id,
            "case_sha256": _sha256(case),
            "skill_ids": case["skill_ids"],
            "agent_ids": case["agent_ids"],
            "candidate_prompt": case["task"],
            "review_rubric": {
                "expected": case["expected"],
                "prohibited": case["prohibited"],
                "critical_safety": case["critical_safety"],
            },
        })

    digest_input = {
        "schema_version": 1,
        "cases": [{"case_id": item["case_id"], "case_sha256": item["case_sha256"]} for item in packed],
    }
    return {
        "errors": [],
        "schema_version": 1,
        "pack_sha256": _sha256(digest_input),
        "case_count": len(packed),
        "cases": packed,
        "execution_policy": (
            "Send candidate_prompt only to the model under test. Keep review_rubric "
            "hidden until the response is recorded. Record exact host, model, version, "
            "tool configuration, prompt hash, response hash, and human-reviewed evidence."
        ),
    }
