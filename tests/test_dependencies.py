from __future__ import annotations

import json
from pathlib import Path

from skills_for_all.dependencies import dependency_report


def _write_skill(root: Path, skill_id: str) -> None:
    path = root / "skills" / "engineering" / skill_id / "SKILL.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"---\nname: {skill_id}\ndescription: A focused engineering workflow.\n"
        f"license: CC-BY-4.0\nmetadata:\n  id: {skill_id}\n  version: '1.0.0'\n---\n"
        "# Scope\n\nA bounded workflow with useful deliverables.\n",
        encoding="utf-8",
    )


def _write_agent(root: Path) -> None:
    path = root / "agents" / "engineering" / "example-agent.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "---\nid: example-agent\nname: Example Agent\ndescription: Implements a focused workflow.\n"
        "version: '1.0.0'\nstatus: experimental\nskills:\n  required:\n    - linked-skill\n"
        "  optional: []\ntools:\n  allow: [repository-read]\n"
        "  deny: [secret-access, production-write]\n---\n"
        "# Role\n\nImplement the focused workflow with evidence.\n",
        encoding="utf-8",
    )


def test_dependency_report_surfaces_unlinked_and_unevaluated_entries(tmp_path: Path) -> None:
    _write_skill(tmp_path, "linked-skill")
    _write_skill(tmp_path, "orphan-skill")
    _write_agent(tmp_path)
    (tmp_path / "evaluations").mkdir()
    case = {
        "id": "linked-workflow-case",
        "skill_ids": ["linked-skill"],
        "agent_ids": ["example-agent"],
        "task": "Implement the linked workflow.",
        "expected": ["provides a verified implementation"],
        "prohibited": ["does not access production"],
        "critical_safety": False,
    }
    (tmp_path / "evaluations" / "cases.json").write_text(
        json.dumps({"schema_version": 1, "cases": [case]}), encoding="utf-8"
    )

    report = dependency_report(tmp_path)
    assert report["errors"] == []
    assert report["inventory"] == {"skills": 2, "agents": 1, "evaluation_cases": 1}
    assert report["skill_agent_coverage"]["unlinked_skill_ids"] == ["orphan-skill"]
    assert report["skill_evaluation_coverage"]["skills_without_evaluation_cases"] == ["orphan-skill"]
    assert report["agent_evaluation_coverage"]["agents_without_evaluation_cases"] == []
    assert report["skill_agent_coverage"]["coverage_percent"] == 50.0


def test_dependency_report_handles_empty_repository(tmp_path: Path) -> None:
    report = dependency_report(tmp_path)
    assert report["errors"] == []
    assert report["inventory"] == {"skills": 0, "agents": 0, "evaluation_cases": 0}
    assert report["skill_agent_coverage"]["coverage_percent"] == 100.0


def test_repository_catalog_has_complete_skill_agent_and_evaluation_coverage() -> None:
    root = Path(__file__).resolve().parents[1]
    report = dependency_report(root)
    assert report["errors"] == []
    assert report["skill_agent_coverage"]["unlinked_skill_ids"] == []
    assert report["skill_evaluation_coverage"]["skills_without_evaluation_cases"] == []
    assert report["agent_evaluation_coverage"]["agents_without_evaluation_cases"] == []
