"""Dependency-free structural validation for repository entries."""

from __future__ import annotations

import re
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _frontmatter(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    parts = text.split("---", 2)
    if len(parts) != 3:
        raise ValueError("unterminated YAML frontmatter")

    metadata: dict[str, str] = {}
    for line in parts[1].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        # This lightweight parser intentionally reads scalar top-level fields only.
        # Nested YAML is allowed and ignored; no YAML package is needed at runtime.
        if line[0].isspace():
            continue
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        metadata[key.strip()] = value.strip().strip('"').strip("'")
    return metadata, parts[2]


def _entry(path: Path, kind: str) -> dict[str, str]:
    metadata, body = _frontmatter(path)
    required = ("name", "description") if kind == "skill" else ("name", "description", "id")
    missing = [key for key in required if not metadata.get(key)]
    if missing:
        raise ValueError("missing required metadata: " + ", ".join(missing))

    stable_id = metadata.get("id", metadata["name"])
    if not NAME_RE.fullmatch(stable_id):
        raise ValueError("id must use lowercase kebab-case")
    if kind == "skill":
        if len(metadata["name"]) > 64 or not NAME_RE.fullmatch(metadata["name"]):
            raise ValueError("skill name must be kebab-case and at most 64 characters")
        if len(metadata["description"]) > 1024:
            raise ValueError("skill description exceeds 1024 characters")
    if not body.strip():
        raise ValueError("entry body is empty")
    metadata["id"] = stable_id
    return metadata


def _required_skills(path: Path) -> list[str]:
    """Read required skill IDs from the agent's optional nested YAML list."""
    text = path.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if len(parts) != 3:
        return []
    in_skills = False
    in_required = False
    required: list[str] = []
    for line in parts[1].splitlines():
        if line and not line[0].isspace():
            in_skills = line.strip() == "skills:"
            in_required = False
            continue
        stripped = line.strip()
        if not in_skills:
            continue
        if stripped == "required:":
            in_required = True
        elif stripped == "optional:":
            in_required = False
        elif in_required and stripped.startswith("- "):
            required.append(stripped[2:].strip().strip('"').strip("'"))
    return required


def validate_repository(root: Path) -> dict:
    root = root.resolve()
    issues: list[dict[str, str]] = []
    skill_entries: list[dict[str, str]] = []
    agent_entries: list[dict[str, str]] = []

    for kind, base, pattern, output in (
        ("skill", root / "skills", "SKILL.md", skill_entries),
        ("agent", root / "agents", "*.md", agent_entries),
    ):
        paths = sorted(base.rglob(pattern)) if base.exists() else []
        for path in paths:
            try:
                metadata = _entry(path, kind)
                output.append(
                    {
                        "id": metadata["id"],
                        "name": metadata["name"],
                        "description": metadata["description"],
                        "path": path.relative_to(root).as_posix(),
                    }
                )
            except (OSError, UnicodeError, ValueError) as exc:
                issues.append(
                    {
                        "severity": "error",
                        "path": path.relative_to(root).as_posix(),
                        "message": str(exc),
                    }
                )

    for entries, kind in ((skill_entries, "skill"), (agent_entries, "agent")):
        seen: set[str] = set()
        for entry in entries:
            key = entry["id"]
            if key in seen:
                issues.append(
                    {
                        "severity": "error",
                        "path": entry["path"],
                        "message": f"duplicate {kind} id: {key}",
                    }
                )
            seen.add(key)

    known_skill_ids = {entry["id"] for entry in skill_entries}
    for agent in agent_entries:
        agent_path = root / agent["path"]
        for dependency in _required_skills(agent_path):
            if dependency not in known_skill_ids:
                issues.append(
                    {
                        "severity": "error",
                        "path": agent["path"],
                        "message": f"unknown required skill id: {dependency}",
                    }
                )

    return {
        "skills": len(skill_entries),
        "agents": len(agent_entries),
        "skill_entries": skill_entries,
        "agent_entries": agent_entries,
        "issues": issues,
    }
