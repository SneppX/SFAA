"""Offline-first public catalog API."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable
import re

import yaml


@dataclass(frozen=True, slots=True)
class CatalogEntry:
    """A parsed skill or specialist-agent definition."""

    id: str
    name: str
    description: str
    kind: str
    category: str
    path: str
    content: str
    metadata: dict[str, Any]

    @property
    def body(self) -> str:
        """Return the Markdown body without YAML frontmatter."""
        parts = self.content.split("---", 2)
        return parts[2].strip() if len(parts) == 3 else self.content.strip()


class CatalogNotFoundError(LookupError):
    """Raised when a requested skill or agent does not exist."""


class CatalogFormatError(ValueError):
    """Raised when a catalog entry is malformed or has a conflicting ID."""


def _frontmatter(path: Path) -> tuple[dict[str, Any], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"Missing YAML frontmatter: {path}")
    parts = text.split("---", 2)
    if len(parts) != 3:
        raise ValueError(f"Unterminated YAML frontmatter: {path}")
    metadata = yaml.safe_load(parts[1])
    if not isinstance(metadata, dict):
        raise ValueError(f"Frontmatter must be a mapping: {path}")
    return metadata, text


def _safe_id(value: str) -> str:
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value):
        raise ValueError("IDs must use lowercase kebab-case.")
    return value

def _agent_skill_references(agent: CatalogEntry) -> dict[str, list[str]]:
    """Validate and normalize skill references from an already-loaded agent."""
    skills = agent.metadata.get("skills")
    if not isinstance(skills, dict):
        raise ValueError(f"Agent {agent.id!r} must declare skills as a mapping.")

    result: dict[str, list[str]] = {}
    for group in ("required", "optional"):
        ids = skills.get(group, [])
        if not isinstance(ids, list):
            raise ValueError(
                f"Agent {agent.id!r} skills.{group} must be a list of skill IDs."
            )
        if any(not isinstance(value, str) for value in ids):
            raise ValueError(
                f"Agent {agent.id!r} skills.{group} contains a non-string skill ID."
            )
        normalized = [_safe_id(value) for value in ids]
        if len(normalized) != len(set(normalized)):
            raise ValueError(f"Agent {agent.id!r} has duplicate skills.{group} entries.")
        result[group] = normalized

    overlap = set(result["required"]) & set(result["optional"])
    if overlap:
        duplicate_ids = ", ".join(sorted(overlap))
        raise ValueError(
            f"Agent {agent.id!r} declares skills as both required and optional: "
            f"{duplicate_ids}."
        )
    return result



class _Collection:
    def __init__(self, sdk: "SFAA", kind: str) -> None:
        self._sdk = sdk
        self._kind = kind

    def _entries(self) -> Iterable[CatalogEntry]:
        base = self._sdk._data_root / ("skills" if self._kind == "skill" else "agents")
        if not base.is_dir():
            return
        pattern = "SKILL.md" if self._kind == "skill" else "*.md"
        seen_ids: set[str] = set()
        for path in sorted(base.rglob(pattern)):
            if path.is_symlink() or not path.is_file():
                continue
            relative = path.relative_to(self._sdk._data_root).as_posix()
            try:
                metadata, content = _frontmatter(path)
                name = metadata.get("name")
                description = metadata.get("description")
                if not isinstance(name, str) or not name.strip():
                    raise ValueError("name must be a non-empty string")
                if not isinstance(description, str) or not description.strip():
                    raise ValueError("description must be a non-empty string")
                if self._kind == "skill":
                    skill_metadata = metadata.get("metadata", {})
                    if not isinstance(skill_metadata, dict):
                        raise ValueError("metadata must be a mapping")
                    stable_id = skill_metadata.get("id", name)
                else:
                    stable_id = metadata.get("id")
                if not isinstance(stable_id, str):
                    raise ValueError("id must be a string")
                _safe_id(stable_id)
                if stable_id in seen_ids:
                    raise ValueError(f"duplicate {self._kind} ID: {stable_id}")
                seen_ids.add(stable_id)
                category = path.parent.parent.name if self._kind == "skill" else path.parent.name
                yield CatalogEntry(
                    id=stable_id,
                    name=name,
                    description=description,
                    kind=self._kind,
                    category=category,
                    path=relative,
                    content=content,
                    metadata=metadata,
                )
            except (OSError, UnicodeError, ValueError, yaml.YAMLError, AttributeError) as exc:
                raise CatalogFormatError(
                    f"Invalid {self._kind} entry at {relative}: {exc}"
                ) from exc

    def list(self, *, category: str | None = None) -> list[CatalogEntry]:
        """List entries, optionally filtered by category."""
        entries = list(self._entries())
        if category:
            entries = [entry for entry in entries if entry.category == category]
        return entries

    def get(self, entry_id: str) -> CatalogEntry:
        """Retrieve one entry by its stable identifier."""
        stable_id = _safe_id(entry_id)
        entries = list(self._entries())
        for entry in entries:
            if entry.id == stable_id:
                return entry
        raise CatalogNotFoundError(f"No {self._kind} found with ID {stable_id!r}.")

    def search(self, query: str, *, limit: int = 20, category: str | None = None) -> list[CatalogEntry]:
        """Search IDs, names, descriptions and Markdown content."""
        if not isinstance(query, str) or not query.strip():
            raise ValueError("Search query must not be empty.")
        if not 1 <= limit <= 200:
            raise ValueError("limit must be between 1 and 200.")
        terms = query.casefold().split()
        normalized_query = "-".join(re.findall(r"[a-z0-9]+", query.casefold()))
        matches: list[tuple[int, CatalogEntry]] = []
        for entry in self._entries():
            if category and entry.category != category:
                continue
            haystack = " ".join((entry.id, entry.name, entry.description, entry.content)).casefold()
            phrase_score = 100 if entry.id == normalized_query else 50 if normalized_query in entry.id else 0
            score = phrase_score + sum(3 if term in entry.name.casefold() else 2 if term in entry.id else 1 for term in terms if term in haystack)
            if score == len(terms):
                matches.append((score, entry))
            elif all(term in haystack for term in terms):
                matches.append((score, entry))
        matches.sort(key=lambda item: (-item[0], item[1].id))
        return [entry for _, entry in matches[:limit]]


class SFAA:
    """Access the bundled SFAA catalog without network access.

    Args:
        root: Optional repository root or catalog data directory. If omitted,
            the SDK uses the catalog bundled in its installed distribution.
    """

    def __init__(self, root: str | Path | None = None) -> None:
        if root is None:
            candidate = Path(__file__).resolve().parent / "data"
            if not (candidate / "skills").is_dir() or not (candidate / "agents").is_dir():
                source_root = Path(__file__).resolve().parent.parent
                if (source_root / "skills").is_dir() and (source_root / "agents").is_dir():
                    candidate = source_root
        else:
            candidate = Path(root).expanduser().resolve()
            if (candidate / "skills").is_dir() and (candidate / "agents").is_dir():
                pass
            elif (candidate / "data" / "skills").is_dir():
                candidate = candidate / "data"
        if not (candidate / "skills").is_dir() or not (candidate / "agents").is_dir():
            raise FileNotFoundError(
                "SFAA catalog data is unavailable. Reinstall the complete sfaa package "
                "or pass a repository root containing skills/ and agents/."
            )
        self._data_root = candidate
        self.skills = _Collection(self, "skill")
        self.agents = _Collection(self, "agent")

    def categories(self) -> list[dict[str, str]]:
        """Return categories declared by the catalog taxonomy."""
        path = self._data_root / "catalog" / "categories.json"
        if not path.is_file():
            return []
        import json

        payload = json.loads(path.read_text(encoding="utf-8"))
        return [item for item in payload.get("categories", []) if isinstance(item, dict)]

    def agent_skills(self, agent_id: str) -> dict[str, list[str]]:
        """Resolve the declared required and optional skill IDs for an agent."""
        return _agent_skill_references(self.agents.get(agent_id))

    def agent_dependencies(self, agent_id: str) -> dict[str, list[CatalogEntry]]:
        """Resolve an agent's declared required and optional skill dependencies.

        The returned groups preserve the order declared in the agent definition.
        This method inspects metadata only; it does not execute any instructions.
        """
        references = self.agent_skills(agent_id)
        return {
            group: [self.skills.get(skill_id) for skill_id in references[group]]
            for group in ("required", "optional")
        }

    def related_entries(
        self, entry_id: str, *, kind: str, limit: int = 10
    ) -> list[CatalogEntry]:
        """Return deterministic, offline recommendations related to one entry.

        Direct agent/skill dependency links rank first. Remaining matches use
        shared catalog terms and, for entries of the same kind, category. This
        is metadata-based discovery, not semantic model inference.
        """
        if kind not in {"skill", "agent"}:
            raise ValueError("kind must be 'skill' or 'agent'.")
        if not 1 <= limit <= 100:
            raise ValueError("limit must be between 1 and 100.")

        collection = self.skills if kind == "skill" else self.agents
        target = collection.get(entry_id)
        target_terms = set(
            re.findall(r"[a-z0-9]+", " ".join(
                (target.id, target.name, target.description)
            ).casefold())
        ) - {"the", "and", "for", "with", "from", "into", "that", "this", "your"}

        target_required: set[str] = set()
        target_optional: set[str] = set()
        if kind == "agent":
            references = _agent_skill_references(target)
            target_required = set(references["required"])
            target_optional = set(references["optional"])
        target_dependencies = target_required | target_optional

        ranked: list[tuple[int, CatalogEntry]] = []
        for candidate in (*self.skills.list(), *self.agents.list()):
            if candidate.kind == target.kind and candidate.id == target.id:
                continue
            candidate_terms = set(
                re.findall(r"[a-z0-9]+", " ".join(
                    (candidate.id, candidate.name, candidate.description)
                ).casefold())
            ) - {"the", "and", "for", "with", "from", "into", "that", "this", "your"}
            score = 2 * len(target_terms & candidate_terms)
            if candidate.kind == target.kind and candidate.category == target.category:
                score += 1

            if kind == "agent":
                if candidate.kind == "skill":
                    if candidate.id in target_required:
                        score += 100
                    elif candidate.id in target_optional:
                        score += 90
                elif candidate.kind == "agent":
                    candidate_refs = _agent_skill_references(candidate)
                    candidate_dependencies = (
                        set(candidate_refs["required"]) | set(candidate_refs["optional"])
                    )
                    score += 10 * len(target_dependencies & candidate_dependencies)
            elif candidate.kind == "agent":
                candidate_refs = _agent_skill_references(candidate)
                if target.id in candidate_refs["required"]:
                    score += 100
                elif target.id in candidate_refs["optional"]:
                    score += 90

            if score:
                ranked.append((score, candidate))

        ranked.sort(key=lambda item: (-item[0], item[1].kind, item[1].id))
        return [entry for _, entry in ranked[:limit]]

    def compose_agent_context(self, agent_id: str, *, include_optional: bool = False) -> str:
        """Compose an agent definition and its referenced skills as plain text.

        This method retrieves instructions only; it never executes an agent,
        invokes tools, or grants permissions.
        """
        agent = self.agents.get(agent_id)
        references = self.agent_skills(agent_id)
        selected = references["required"] + (references["optional"] if include_optional else [])
        sections = [f"# Agent: {agent.name}\n\n{agent.body}"]
        required = set(references["required"])
        for skill_id in selected:
            skill = self.skills.get(skill_id)
            heading = "Required skill" if skill_id in required else "Optional skill"
            sections.append(f"# {heading}: {skill.name}\n\n{skill.body}")
        return "\n\n---\n\n".join(sections)
