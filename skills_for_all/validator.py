"""Repository validation for portable AI skills and agent definitions."""

from __future__ import annotations

import hashlib
import os
import re
from pathlib import Path
from typing import Any

import yaml

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _read_entry(path: Path) -> tuple[dict[str, Any], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    parts = text.split("---", 2)
    if len(parts) != 3:
        raise ValueError("unterminated YAML frontmatter")
    try:
        metadata = yaml.safe_load(parts[1])
    except yaml.YAMLError as exc:
        raise ValueError(f"invalid YAML frontmatter: {exc}") from exc
    if not isinstance(metadata, dict):
        raise ValueError("frontmatter must be a YAML mapping")
    return metadata, parts[2]


def _validate_entry(path: Path, kind: str) -> dict[str, Any]:
    metadata, body = _read_entry(path)
    required = ("name", "description") if kind == "skill" else ("id", "name", "description")
    missing = [key for key in required if not isinstance(metadata.get(key), str) or not metadata[key].strip()]
    if missing:
        raise ValueError("missing or invalid required metadata: " + ", ".join(missing))

    if kind == "skill":
        name = metadata["name"]
        if len(name) > 64 or not NAME_RE.fullmatch(name):
            raise ValueError("skill name must be lowercase kebab-case and at most 64 characters")
        if len(metadata["description"]) > 1024:
            raise ValueError("skill description exceeds 1024 characters")
        stable_id = metadata.get("metadata", {}).get("id", name)
        if not isinstance(stable_id, str):
            raise ValueError("metadata.id must be a string")
        if path.parent.name != name:
            raise ValueError(f"directory name must match skill name: {name}")
    else:
        stable_id = metadata["id"]
        if not NAME_RE.fullmatch(stable_id):
            raise ValueError("agent id must use lowercase kebab-case")
        skill_config = metadata.get("skills", {})
        if skill_config is not None and not isinstance(skill_config, dict):
            raise ValueError("skills must be a mapping")
        for group in ("required", "optional"):
            values = (skill_config or {}).get(group, [])
            if not isinstance(values, list) or any(not isinstance(value, str) or not NAME_RE.fullmatch(value) for value in values):
                raise ValueError(f"skills.{group} must be a list of kebab-case skill IDs")
        tools = metadata.get("tools", {})
        if tools is not None and not isinstance(tools, dict):
            raise ValueError("tools must be a mapping")
        for group in ("allow", "deny"):
            values = (tools or {}).get(group, [])
            if not isinstance(values, list) or any(not isinstance(value, str) for value in values):
                raise ValueError(f"tools.{group} must be a list of strings")

    if not isinstance(stable_id, str) or not NAME_RE.fullmatch(stable_id):
        raise ValueError("id must use lowercase kebab-case")
    if not body.strip():
        raise ValueError("entry body is empty")
    return {
        "id": stable_id,
        "name": metadata["name"],
        "description": metadata["description"],
        "path": path.as_posix(),
        "metadata": metadata,
        "body": body.strip(),
    }


def _markdown_files(base: Path, pattern: str) -> tuple[list[Path], list[dict[str, str]]]:
    paths: list[Path] = []
    issues: list[dict[str, str]] = []
    if not base.exists():
        return paths, issues
    for current, dirs, files in os.walk(base, followlinks=False):
        current_path = Path(current)
        for directory in list(dirs):
            candidate = current_path / directory
            if candidate.is_symlink():
                dirs.remove(directory)
                issues.append({"severity": "error", "path": candidate.as_posix(), "message": "symlinked directories are not allowed"})
        for filename in files:
            if pattern == filename or (pattern == "*.md" and filename.endswith(".md")):
                candidate = current_path / filename
                if candidate.is_symlink():
                    issues.append({"severity": "error", "path": candidate.as_posix(), "message": "symlinked entry files are not allowed"})
                else:
                    paths.append(candidate)
    return sorted(paths), issues


def validate_repository(root: Path) -> dict[str, Any]:
    root = root.resolve()
    issues: list[dict[str, str]] = []
    entries: dict[str, list[dict[str, Any]]] = {"skills": [], "agents": []}

    for kind, directory, pattern, key in (
        ("skill", "skills", "SKILL.md", "skills"),
        ("agent", "agents", "*.md", "agents"),
    ):
        paths, scan_issues = _markdown_files(root / directory, pattern)
        issues.extend(
            {**issue, "path": str(Path(issue["path"]).relative_to(root))}
            for issue in scan_issues
        )
        for path in paths:
            try:
                entry = _validate_entry(path, kind)
                entry["path"] = path.relative_to(root).as_posix()
                entries[key].append(entry)
            except (OSError, UnicodeError, ValueError, TypeError, AttributeError) as exc:
                issues.append({"severity": "error", "path": path.relative_to(root).as_posix(), "message": str(exc)})

    for key in ("skills", "agents"):
        seen: set[str] = set()
        for entry in entries[key]:
            if entry["id"] in seen:
                issues.append({"severity": "error", "path": entry["path"], "message": f"duplicate {key[:-1]} id: {entry['id']}"})
            seen.add(entry["id"])

    known_skill_ids = {entry["id"] for entry in entries["skills"]}
    for agent in entries["agents"]:
        skill_config = agent["metadata"].get("skills", {}) or {}
        for group in ("required", "optional"):
            for dependency in skill_config.get(group, []):
                if dependency not in known_skill_ids:
                    issues.append({
                        "severity": "error",
                        "path": agent["path"],
                        "message": f"unknown {group} skill id: {dependency}",
                    })

    content_hashes: dict[str, str] = {}
    for kind in ("skills", "agents"):
        for entry in entries[kind]:
            normalized = re.sub(r"\s+", " ", entry["body"]).strip().casefold()
            digest = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
            previous = content_hashes.get(digest)
            if previous:
                issues.append({
                    "severity": "warning",
                    "path": entry["path"],
                    "message": f"body is identical after whitespace/case normalization to {previous}",
                })
            else:
                content_hashes[digest] = entry["path"]

    return {
        "skills": len(entries["skills"]),
        "agents": len(entries["agents"]),
        "skill_entries": [{k: v for k, v in item.items() if k not in ("metadata", "body")} for item in entries["skills"]],
        "agent_entries": [{k: v for k, v in item.items() if k not in ("metadata", "body")} for item in entries["agents"]],
        "issues": issues,
    }
