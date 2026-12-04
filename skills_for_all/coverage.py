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

    if not isinstance(targets, dict) or not isinstance(mapping, dict):
        return {"errors": ["coverage targets and directory mapping must be JSON objects"]}
    skills_config = targets.get("skills")
    agents_config = targets.get("agents")
    milestone = targets.get("current_milestone")
    directories = mapping.get("directories")
    if not all(isinstance(value, dict) for value in (skills_config, agents_config, milestone, directories)):
        return {"errors": ["skills, agents, current_milestone, and directories must be JSON objects"]}

    skill_targets = skills_config.get("by_category")
    agent_targets = agents_config.get("by_family")
    if not isinstance(skill_targets, dict) or not isinstance(agent_targets, dict):
        return {"errors": ["skill by_category and agent by_family targets must be JSON objects"]}

    def validate_target_map(label: str, values: dict[str, Any]) -> bool:
        valid = True
        for key, value in values.items():
            if not isinstance(key, str) or not key.strip():
                errors.append(f"{label} contains an empty or non-string category")
                valid = False
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                errors.append(f"{label}.{key} must be a non-negative integer")
                valid = False
        return valid

    skill_targets_valid = validate_target_map("skills.by_category", skill_targets)
    agent_targets_valid = validate_target_map("agents.by_family", agent_targets)
    totals_valid = True
    for label, config in (("skills.total", skills_config), ("agents.total", agents_config)):
        value = config.get("total")
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            errors.append(f"{label} must be a non-negative integer")
            totals_valid = False
    for key, value in milestone.items():
        if key in {"skills", "agents"} and (
            not isinstance(value, int) or isinstance(value, bool) or value < 0
        ):
            errors.append(f"current_milestone.{key} must be a non-negative integer")

    directories_valid = True
    for directory, family in directories.items():
        if not isinstance(directory, str) or not directory.strip():
            errors.append("directories contains an empty or non-string directory")
            directories_valid = False
        if not isinstance(family, str) or not family.strip():
            errors.append(f"directory mapping for {directory!r} must name a non-empty family")
            directories_valid = False

    if not skill_targets_valid or not agent_targets_valid or not totals_valid or not directories_valid:
        return {"errors": errors}
    if sum(skill_targets.values()) != skills_config["total"]:
        errors.append("skills.by_category allocations must sum to skills.total")
    if sum(agent_targets.values()) != agents_config["total"]:
        errors.append("agents.by_family allocations must sum to agents.total")

    skill_counts: dict[str, int] = {}
    skill_root = root / "skills"
    if skill_root.exists():
        for path in skill_root.rglob("SKILL.md"):
            if path.is_symlink():
                errors.append(f"symlinked skill definition is not counted: {path.relative_to(root).as_posix()}")
                continue
            if not path.is_file():
                continue
            relative_parts = path.relative_to(skill_root).parts
            if len(relative_parts) < 3:
                errors.append(f"skill path must be <category>/<skill>/SKILL.md: {path.relative_to(root).as_posix()}")
                continue
            category = relative_parts[0]
            skill_counts[category] = skill_counts.get(category, 0) + 1
    unknown_skill_categories = sorted(set(skill_counts) - set(skill_targets))
    if unknown_skill_categories:
        errors.append("skill categories missing target allocation: " + ", ".join(unknown_skill_categories))

    directory_counts: dict[str, int] = {}
    agent_root = root / "agents"
    if agent_root.exists():
        for path in agent_root.rglob("*.md"):
            if path.is_symlink():
                errors.append(f"symlinked agent definition is not counted: {path.relative_to(root).as_posix()}")
                continue
            if not path.is_file():
                continue
            relative_parts = path.relative_to(agent_root).parts
            if len(relative_parts) < 2:
                errors.append(f"agent path must be under a mapped directory: {path.relative_to(root).as_posix()}")
                continue
            directory = relative_parts[0]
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
    if milestone.get("skills") != skill_total:
        errors.append(f"current_milestone.skills is {milestone.get('skills')}, but repository contains {skill_total}")
    if milestone.get("agents") != agent_total:
        errors.append(f"current_milestone.agents is {milestone.get('agents')}, but repository contains {agent_total}")

    return {
        "errors": errors,
        "skills": {"total": skill_total, "target_total": skills_config.get("total"), "by_category": skill_rows},
        "agents": {"total": agent_total, "target_total": agents_config.get("total"), "by_family": agent_rows},
        "priority_gaps": {
            "skills": [row for row in skill_rows if row["remaining"] > 0][:8],
            "agents": [row for row in agent_rows if row["remaining"] > 0][:8],
        },
    }
