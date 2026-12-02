"""Offline-first catalog access for SFAA skills and specialist agents."""

from __future__ import annotations

from dataclasses import dataclass, replace
from pathlib import Path
import os
import re

import yaml


class CatalogError(LookupError):
    """Raised when a requested catalog entry does not exist or is ambiguous."""


@dataclass(frozen=True, slots=True)
class CatalogEntry:
    id: str
    name: str
    description: str
    content: str
    path: str
    metadata: dict

    @property
    def body(self) -> str:
        return self.content


@dataclass(frozen=True, slots=True)
class Skill(CatalogEntry):
    """A reusable skill definition."""


@dataclass(frozen=True, slots=True)
class Agent(CatalogEntry):
    """A specialist agent definition."""


def _parse_markdown(path: Path, kind: str) -> CatalogEntry:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing YAML frontmatter")
    parts = text.split("---", 2)
    if len(parts) != 3:
        raise ValueError(f"{path}: unterminated YAML frontmatter")
    metadata = yaml.safe_load(parts[1])
    if not isinstance(metadata, dict):
        raise ValueError(f"{path}: frontmatter must be a mapping")
    entry_id = metadata.get("id")
    if kind == "skill":
        entry_id = (metadata.get("metadata") or {}).get("id", metadata.get("name"))
    if not isinstance(entry_id, str) or not entry_id.strip():
        raise ValueError(f"{path}: missing stable identifier")
    cls = Skill if kind == "skill" else Agent
    return cls(id=entry_id, name=metadata.get("name", entry_id),
               description=metadata.get("description", ""), content=text,
               path=path.as_posix(), metadata=metadata)


class CatalogCollection:
    """Convenience namespace for one catalog entry type."""

    def __init__(self, catalog: "SFAA", kind: str):
        self._catalog = catalog
        self._kind = kind

    def list(self, category: str | None = None) -> list[CatalogEntry]:
        return self._catalog.list(self._kind, category)

    def search(self, query: str, limit: int = 20) -> list[CatalogEntry]:
        return self._catalog.search(query, self._kind, limit)

    def get(self, entry_id: str) -> CatalogEntry:
        return self._catalog.get(entry_id, self._kind)


class SFAA:
    """Read-only access to the bundled or source-tree SFAA catalog."""

    def __init__(self, root: str | os.PathLike[str] | None = None):
        if root is not None:
            base = Path(root).expanduser().resolve()
            self.data_root = base / "sfaa" / "data" if (base / "sfaa" / "data").is_dir() else base
        else:
            bundled = Path(__file__).resolve().parent / "data"
            source_root = Path(__file__).resolve().parent.parent
            if (bundled / "skills").is_dir() and (bundled / "agents").is_dir():
                self.data_root = bundled
            elif (source_root / "skills").is_dir() and (source_root / "agents").is_dir():
                self.data_root = source_root
            else:
                raise FileNotFoundError("SFAA catalog data is missing from this installation")
        if not (self.data_root / "skills").is_dir() or not (self.data_root / "agents").is_dir():
            raise FileNotFoundError(f"Invalid SFAA catalog root: {self.data_root}")
        self.skills = CatalogCollection(self, "skills")
        self.agents = CatalogCollection(self, "agents")

    def _entries(self, kind: str) -> list[CatalogEntry]:
        if kind not in {"skills", "agents"}:
            raise ValueError("kind must be 'skills' or 'agents'")
        directory = self.data_root / kind
        pattern = "SKILL.md" if kind == "skills" else "*.md"
        cls_kind = "skill" if kind == "skills" else "agent"
        entries = []
        for path in sorted(directory.rglob(pattern)):
            if path.is_symlink() or not path.is_file():
                continue
            entry = _parse_markdown(path, cls_kind)
            entries.append(replace(entry, path=path.relative_to(self.data_root).as_posix()))
        return entries

    def list(self, kind: str = "skills", category: str | None = None) -> list[CatalogEntry]:
        entries = self._entries(kind)
        if category:
            category_path = category.strip("/").replace("\\", "/")
            entries = [entry for entry in entries if f"/{category_path}/" in f"/{entry.path}"]
        return entries

    def get(self, entry_id: str, kind: str = "skills") -> CatalogEntry:
        matches = [entry for entry in self._entries(kind) if entry.id == entry_id]
        if not matches:
            raise CatalogError(f"{kind[:-1].capitalize()} not found with id '{entry_id}'")
        if len(matches) > 1:
            raise CatalogError(f"Ambiguous {kind[:-1]} id '{entry_id}'")
        return matches[0]

    def search(self, query: str, kind: str = "skills", limit: int = 20) -> list[CatalogEntry]:
        if not isinstance(query, str) or not query.strip():
            raise ValueError("query must be a non-empty string")
        if limit < 1:
            raise ValueError("limit must be at least 1")
        terms = re.findall(r"[a-z0-9]+", query.casefold())
        normalized_query = "-".join(terms)
        ranked = []
        for entry in self._entries(kind):
            haystack = " ".join((entry.id, entry.name, entry.description, entry.path)).casefold()
            score = sum(2 if term in entry.id else 1 for term in terms if term in haystack)
            if normalized_query and normalized_query in entry.id:
                score += 100
            ranked.append((score, entry.id, entry))
        ranked = [item for item in ranked if item[0] > 0]
        ranked.sort(key=lambda item: (-item[0], item[1]))
        return [item[2] for item in ranked[:limit]]

    def categories(self) -> list[dict[str, str]]:
        path = self.data_root / "catalog" / "categories.json"
        if not path.is_file():
            return []
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        categories = data.get("categories", []) if isinstance(data, dict) else []
        return [item for item in categories if isinstance(item, dict) and "id" in item and "label" in item]
