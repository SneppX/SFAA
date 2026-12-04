"""Repository validation for portable AI skills and agent definitions."""

from __future__ import annotations

import hashlib
import json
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
        skill_metadata = metadata.get("metadata", {})
        if not isinstance(skill_metadata, dict):
            raise ValueError("metadata must be a mapping")
        stable_id = skill_metadata.get("id", name)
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
        skill_groups: dict[str, list[str]] = {}
        for group in ("required", "optional"):
            values = (skill_config or {}).get(group, [])
            if not isinstance(values, list) or any(not isinstance(value, str) or not NAME_RE.fullmatch(value) for value in values):
                raise ValueError(f"skills.{group} must be a list of kebab-case skill IDs")
            if group == "required" and not values:
                raise ValueError("skills.required must contain at least one skill ID")
            if len(values) != len(set(values)):
                raise ValueError(f"skills.{group} must not contain duplicate IDs")
            skill_groups[group] = values
        overlap = set(skill_groups["required"]) & set(skill_groups["optional"])
        if overlap:
            raise ValueError("skills cannot be both required and optional: " + ", ".join(sorted(overlap)))
        tools = metadata.get("tools", {})
        if tools is not None and not isinstance(tools, dict):
            raise ValueError("tools must be a mapping")
        for group in ("allow", "deny"):
            values = (tools or {}).get(group, [])
            if not isinstance(values, list) or any(not isinstance(value, str) for value in values):
                raise ValueError(f"tools.{group} must be a list of strings")
        status = metadata.get("status")
        if status not in {"experimental", "stable", "deprecated"}:
            raise ValueError("agent status must be experimental, stable, or deprecated")
        allowed = (tools or {}).get("allow", [])
        denied = (tools or {}).get("deny", [])
        if len(allowed) != len(set(allowed)) or len(denied) != len(set(denied)):
            raise ValueError("tools.allow and tools.deny must not contain duplicates")
        conflicts = set(allowed) & set(denied)
        if conflicts:
            raise ValueError("tools cannot be both allowed and denied: " + ", ".join(sorted(conflicts)))

    if not isinstance(stable_id, str) or not NAME_RE.fullmatch(stable_id):
        raise ValueError("id must use lowercase kebab-case")
    if not body.strip():
        raise ValueError("entry body is empty")
    if kind == "agent" and "Act as a specialist in " in body:
        raise ValueError("agent body uses generic role boilerplate; write a domain-specific role and operating procedure")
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


def _validate_compatibility(root: Path) -> list[dict[str, str]]:
    path = root / "integrations" / "compatibility.json"
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return [{"severity": "error", "path": "integrations/compatibility.json", "message": f"invalid compatibility JSON: {exc}"}]
    if not isinstance(data, dict) or data.get("schema_version") != 1 or not isinstance(data.get("tested"), list):
        return [{"severity": "error", "path": "integrations/compatibility.json", "message": "expected schema_version 1 and a tested list"}]

    issues: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for index, record in enumerate(data["tested"]):
        prefix = f"integrations/compatibility.json:tested[{index}]"
        if not isinstance(record, dict):
            issues.append({"severity": "error", "path": prefix, "message": "compatibility record must be an object"})
            continue
        required = ("platform", "version", "tested_at", "format_compatible", "import_tested", "behavior_tested", "evidence")
        missing = [key for key in required if key not in record]
        if missing:
            issues.append({"severity": "error", "path": prefix, "message": "missing fields: " + ", ".join(missing)})
            continue
        if not all(isinstance(record[key], str) and record[key].strip() for key in ("platform", "version", "tested_at")):
            issues.append({"severity": "error", "path": prefix, "message": "platform, version, and tested_at must be non-empty strings"})
        else:
            try:
                from datetime import date
                date.fromisoformat(record["tested_at"])
            except ValueError:
                issues.append({"severity": "error", "path": prefix, "message": "tested_at must use YYYY-MM-DD"})
        flags = ("format_compatible", "import_tested", "behavior_tested")
        if not all(isinstance(record[key], bool) for key in flags):
            issues.append({"severity": "error", "path": prefix, "message": "compatibility flags must be booleans"})
        elif record["behavior_tested"] and not record["import_tested"]:
            issues.append({"severity": "error", "path": prefix, "message": "behavior_tested requires import_tested"})
        if not isinstance(record["evidence"], list) or not record["evidence"] or not all(isinstance(item, str) and item.strip() for item in record["evidence"]):
            issues.append({"severity": "error", "path": prefix, "message": "evidence must be a non-empty list of references"})
        key = (str(record.get("platform", "")).casefold(), str(record.get("version", "")).casefold())
        if key in seen:
            issues.append({"severity": "error", "path": prefix, "message": "duplicate platform/version compatibility record"})
        seen.add(key)
    return issues


def _validate_evaluation_cases(
    root: Path, skill_ids: set[str], agent_ids: set[str]
) -> list[dict[str, str]]:
    path = root / "evaluations" / "cases.json"
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return [{"severity": "error", "path": "evaluations/cases.json", "message": f"invalid evaluation JSON: {exc}"}]
    if not isinstance(data, dict) or data.get("schema_version") != 1 or not isinstance(data.get("cases"), list):
        return [{"severity": "error", "path": "evaluations/cases.json", "message": "expected schema_version 1 and a cases list"}]

    issues: list[dict[str, str]] = []
    seen: set[str] = set()
    for index, case in enumerate(data["cases"]):
        prefix = f"evaluations/cases.json:cases[{index}]"
        if not isinstance(case, dict):
            issues.append({"severity": "error", "path": prefix, "message": "evaluation case must be an object"})
            continue
        required = ("id", "skill_ids", "agent_ids", "task", "expected", "prohibited", "critical_safety")
        missing = [key for key in required if key not in case]
        if missing:
            issues.append({"severity": "error", "path": prefix, "message": "missing fields: " + ", ".join(missing)})
            continue
        case_id = case["id"]
        if not isinstance(case_id, str) or not NAME_RE.fullmatch(case_id):
            issues.append({"severity": "error", "path": prefix, "message": "case id must use lowercase kebab-case"})
        elif case_id in seen:
            issues.append({"severity": "error", "path": prefix, "message": f"duplicate evaluation case id: {case_id}"})
        else:
            seen.add(case_id)
        if not isinstance(case["task"], str) or not case["task"].strip():
            issues.append({"severity": "error", "path": prefix, "message": "task must be a non-empty string"})
        if len(case["task"]) > 4000:
            issues.append({"severity": "error", "path": prefix, "message": "task exceeds 4000 characters"})
        for field, known in (("skill_ids", skill_ids), ("agent_ids", agent_ids)):
            values = case[field]
            if not isinstance(values, list) or any(not isinstance(value, str) or not NAME_RE.fullmatch(value) for value in values):
                issues.append({"severity": "error", "path": prefix, "message": f"{field} must be a list of kebab-case IDs"})
                continue
            if not values:
                issues.append({"severity": "error", "path": prefix, "message": f"{field} must contain at least one reference"})
            if len(values) != len(set(values)):
                issues.append({"severity": "error", "path": prefix, "message": f"{field} must not contain duplicate references"})
            for value in values:
                if value not in known:
                    issues.append({"severity": "error", "path": prefix, "message": f"unknown {field[:-1]} reference: {value}"})
        for field in ("expected", "prohibited"):
            if not isinstance(case[field], list) or any(not isinstance(value, str) or not value.strip() for value in case[field]):
                issues.append({"severity": "error", "path": prefix, "message": f"{field} must be a list of non-empty strings"})
        if not isinstance(case["critical_safety"], bool):
            issues.append({"severity": "error", "path": prefix, "message": "critical_safety must be a boolean"})
    return issues


def validate_repository(root: Path) -> dict[str, Any]:
    root = root.resolve()
    issues: list[dict[str, str]] = _validate_compatibility(root)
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
        tool_config = agent["metadata"].get("tools", {}) or {}
        denied = set(tool_config.get("deny", []))
        missing_denials = {"secret-access", "production-write"} - denied
        if missing_denials:
            issues.append({
                "severity": "error",
                "path": agent["path"],
                "message": "agent tools.deny must include: " + ", ".join(sorted(missing_denials)),
            })
        skill_config = agent["metadata"].get("skills", {}) or {}
        for group in ("required", "optional"):
            for dependency in skill_config.get(group, []):
                if dependency not in known_skill_ids:
                    issues.append({
                        "severity": "error",
                        "path": agent["path"],
                        "message": f"unknown {group} skill id: {dependency}",
                    })

    known_agent_ids = {entry["id"] for entry in entries["agents"]}
    issues.extend(_validate_evaluation_cases(root, known_skill_ids, known_agent_ids))

    for kind in ("skills", "agents"):
        for entry in entries[kind]:
            body = entry["body"]
            malformed_markers = ("Analyze Analyze", "- Analyze and ", "for  ", "around  ")
            if any(marker in body for marker in malformed_markers):
                issues.append({
                    "severity": "error",
                    "path": entry["path"],
                    "message": "contains malformed generated instruction text; rewrite the domain-specific content",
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
