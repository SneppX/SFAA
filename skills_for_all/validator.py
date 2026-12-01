"""Dependency-free structural validation for repository entries."""

from __future__ import annotations

import re
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REQUIRED_SKILL_FIELDS = ("name", "description")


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
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        metadata[key.strip()] = value.strip().strip('"').strip("'")
    return metadata, parts[2]


def _entry(path: Path, kind: str) -> dict[str, str]:
    metadata, body = _frontmatter(path)
    required = REQUIRED_SKILL_FIELDS if kind == "skill" else ("name", "description", "id")
    missing = [key for key in required if not metadata.get(key)]
    if missing:
        raise ValueError("missing required metadata: " + ", ".join(missing))
    if kind == "skill":
        name = metadata["name"]
        if len(name) > 64 or not NAME_RE.fullmatch(name):
            raise ValueError("skill name must be kebab-case and at most 64 characters")
        if len(metadata["description"]) > 1024:
            raise ValueError("skill description exceeds 1024 characters")
    if not body.strip():
        raise ValueError("entry body is empty")
    return metadata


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
                        "id": metadata.get("id", metadata.get("name", "")),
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

    return {
        "skills": len(skill_entries),
        "agents": len(agent_entries),
        "skill_entries": skill_entries,
        "agent_entries": agent_entries,
        "issues": issues,
    }
