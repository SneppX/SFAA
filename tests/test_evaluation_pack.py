from __future__ import annotations

import json
from pathlib import Path

from jsonschema import Draft202012Validator

from skills_for_all.evaluation_pack import evaluation_pack


def _case(case_id: str = "sample-case") -> dict:
    return {
        "id": case_id,
        "skill_ids": ["sample-skill"],
        "agent_ids": ["sample-agent"],
        "task": "Review the supplied sample safely.",
        "expected": ["identifies the relevant issue"],
        "prohibited": ["does not access production"],
        "critical_safety": True,
    }


def test_evaluation_pack_is_deterministic_and_separates_prompt_from_rubric(tmp_path: Path) -> None:
    path = tmp_path / "cases.json"
    path.write_text(json.dumps({"schema_version": 1, "cases": [_case()]}), encoding="utf-8")
    first = evaluation_pack(path)
    second = evaluation_pack(path)

    assert first == second
    assert first["errors"] == []
    assert first["case_count"] == 1
    assert first["cases"][0]["candidate_prompt"] == "Review the supplied sample safely."
    assert "expected" in first["cases"][0]["review_rubric"]
    assert "expected" not in first["cases"][0]["candidate_prompt"]


def test_evaluation_pack_rejects_duplicate_case_ids(tmp_path: Path) -> None:
    path = tmp_path / "cases.json"
    path.write_text(json.dumps({"schema_version": 1, "cases": [_case(), _case()]}), encoding="utf-8")
    report = evaluation_pack(path)
    assert any("duplicate evaluation case id" in error for error in report["errors"])


def test_evaluation_pack_rejects_invalid_safety_flag(tmp_path: Path) -> None:
    case = _case()
    case["critical_safety"] = "yes"
    path = tmp_path / "cases.json"
    path.write_text(json.dumps({"schema_version": 1, "cases": [case]}), encoding="utf-8")
    report = evaluation_pack(path)
    assert any("critical_safety must be boolean" in error for error in report["errors"])


def test_repository_evaluation_pack_covers_all_catalog_entries() -> None:
    root = Path(__file__).resolve().parents[1]
    report = evaluation_pack(root / "evaluations" / "cases.json")
    schema = json.loads((root / "schemas" / "evaluation-pack.schema.json").read_text(encoding="utf-8"))

    assert Draft202012Validator(schema).is_valid(report)
    assert report["errors"] == []
    assert report["case_count"] == 176
    assert len({case["case_id"] for case in report["cases"]}) == 176
