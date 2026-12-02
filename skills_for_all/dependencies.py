"""Report skill-agent dependency and behavioral-evaluation coverage."""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from typing import Any

from skills_for_all.validator import _read_entry, validate_repository


def _coverage(total: int, covered: int) -> dict[str, Any]:
    return {
        "covered": covered,
        "uncovered": total - covered,
        "coverage_percent": round(covered / total * 100, 1) if total else 100.0,
    }


def dependency_report(root: Path) -> dict[str, Any]:
    """Summarize skill-agent links and evaluation-case coverage.

    Uncovered entries are reported as quality gaps, not validation errors:
    an entry can be useful before a matching behavioral case is authored.
    """
    root = root.resolve()
    validation = validate_repository(root)
    errors = [
        f"{issue['path']}: {issue['message']}"
        for issue in validation["issues"]
        if issue["severity"] == "error"
    ]
    if errors:
        return {"errors": errors}

    skill_ids = {entry["id"] for entry in validation["skill_entries"]}
    agent_ids = {entry["id"] for entry in validation["agent_entries"]}
    agent_links: dict[str, set[str]] = defaultdict(set)
    required_links = 0
    optional_links = 0
    for agent in validation["agent_entries"]:
        metadata, _ = _read_entry(root / agent["path"])
        skill_config = metadata.get("skills", {}) or {}
        for skill_id in skill_config.get("required", []):
            agent_links[skill_id].add(agent["id"])
            required_links += 1
        for skill_id in skill_config.get("optional", []):
            agent_links[skill_id].add(agent["id"])
            optional_links += 1

    import json

    cases_path = root / "evaluations" / "cases.json"
    case_skill_links: dict[str, set[str]] = defaultdict(set)
    case_agent_links: dict[str, set[str]] = defaultdict(set)
    case_count = 0
    if cases_path.exists():
        data = json.loads(cases_path.read_text(encoding="utf-8"))
        for case in data["cases"]:
            case_count += 1
            for skill_id in case["skill_ids"]:
                case_skill_links[skill_id].add(case["id"])
            for agent_id in case["agent_ids"]:
                case_agent_links[agent_id].add(case["id"])

    linked_skills = skill_ids & set(agent_links)
    evaluated_skills = skill_ids & set(case_skill_links)
    evaluated_agents = agent_ids & set(case_agent_links)
    return {
        "errors": [],
        "inventory": {
            "skills": len(skill_ids),
            "agents": len(agent_ids),
            "evaluation_cases": case_count,
        },
        "relationships": {
            "required_agent_skill_links": required_links,
            "optional_agent_skill_links": optional_links,
            "evaluation_skill_links": sum(len(value) for value in case_skill_links.values()),
            "evaluation_agent_links": sum(len(value) for value in case_agent_links.values()),
        },
        "skill_agent_coverage": {
            **_coverage(len(skill_ids), len(linked_skills)),
            "unlinked_skill_ids": sorted(skill_ids - linked_skills),
        },
        "skill_evaluation_coverage": {
            **_coverage(len(skill_ids), len(evaluated_skills)),
            "skills_without_evaluation_cases": sorted(skill_ids - evaluated_skills),
        },
        "agent_evaluation_coverage": {
            **_coverage(len(agent_ids), len(evaluated_agents)),
            "agents_without_evaluation_cases": sorted(agent_ids - evaluated_agents),
        },
        "policy": (
            "Coverage gaps are advisory, not proof of poor quality. Prioritize "
            "representative task cases for high-impact entries; do not promote "
            "entries based on coverage percentages alone."
        ),
    }
