"""Catalog coverage reporting against the repository's long-term targets."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def _read(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _coverage_rows(targets: dict[str, int], counts: dict[str, int]) -> list[dict[str, Any]]:
    rows = []
    for category, target in targets.items():
        current = counts.get(category, 0)
        rows.append({
            "category": category,
            "current": current,
            "target": target,
            "coverage_percent": round(current / target * 100, 1) if target else 0.0,
            "remaining": max(target - current, 0),
            "over_target": current > target,
        })
    return sorted(rows, key=lambda row: (row["coverage_percent"], row["category"]))


def coverage_report(root: Path) -> dict[str, Any]:
    root = root.resolve()
    errors: list[str] = []
    try:
        targets = _read(root / "catalog" / "targets.json")
        mapping = _read(root / "catalog" / "agent-directory-map.json")
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return {"errors": [f"cannot read coverage configuration: {exc}"]}

    skill_targets = targets.get("skills", {}).get("by_category", {})
    agent_targets = targets.get("agents", {}).get("by_family", {})
    directories = mapping.get("directories", {})
    if not isinstance(skill_targets, dict) or not isinstance(agent_targets, dict) or not isinstance(directories, dict):
        return {"errors": ["coverage targets and directory mapping must be JSON objects"]}

    skill_counts: dict[str, int] = {}
    skill_root = root / "skills"
    if skill_root.exists():
        for path in skill_root.glob("*/*/SKILL.md"):
            category = path.relative_to(skill_root).parts[0]
            skill_counts[category] = skill_counts.get(category, 0) + 1
    unknown_skill_categories = sorted(set(skill_counts) - set(skill_targets))
    if unknown_skill_categories:
        errors.append("skill categories missing target allocation: " + ", ".join(unknown_skill_categories))

    directory_counts: dict[str, int] = {}
    agent_root = root / "agents"
    if agent_root.exists():
        for path in agent_root.glob("*/*.md"):
            directory = path.relative_to(agent_root).parts[0]
            directory_counts[directory] = directory_counts.get(directory, 0) + 1
    unknown_agent_directories = sorted(set(directory_counts) - set(directories))
    if unknown_agent_directories:
        errors.append("agent directories missing family mapping: " + ", ".join(unknown_agent_directories))

    agent_counts: dict[str, int] = {}
    for directory, count in directory_counts.items():
        family = directories.get(directory)
        if family not in agent_targets:
            errors.append(f"agent directory {directory} maps to unknown target family: {family}")
            continue
        agent_counts[family] = agent_counts.get(family, 0) + count

    skill_rows = _coverage_rows(skill_targets, skill_counts)
    agent_rows = _coverage_rows(agent_targets, agent_counts)
    skill_total = sum(skill_counts.values())
    agent_total = sum(directory_counts.values())
    milestone = targets.get("current_milestone", {})
    if milestone.get("skills") != skill_total:
        errors.append(f"current_milestone.skills is {milestone.get('skills')}, but repository contains {skill_total}")
    if milestone.get("agents") != agent_total:
        errors.append(f"current_milestone.agents is {milestone.get('agents')}, but repository contains {agent_total}")

    return {
        "errors": errors,
        "skills": {"total": skill_total, "target_total": targets.get("skills", {}).get("total"), "by_category": skill_rows},
        "agents": {"total": agent_total, "target_total": targets.get("agents", {}).get("total"), "by_family": agent_rows},
        "priority_gaps": {
            "skills": [row for row in skill_rows if row["remaining"] > 0][:8],
            "agents": [row for row in agent_rows if row["remaining"] > 0][:8],
        },
    }
