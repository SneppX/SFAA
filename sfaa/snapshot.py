"""Portable, integrity-checked snapshots of the offline SFAA catalog."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import tempfile
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .api import SFAA

_MANIFEST = "sfaa-snapshot.json"
_SCHEMA_VERSION = 1
_CATALOG_DIRS = ("skills", "agents", "catalog")


class CatalogSnapshotError(ValueError):
    """Raised when a catalog snapshot is invalid or fails integrity checks."""


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _snapshot_files(root: Path) -> dict[str, str]:
    files: dict[str, str] = {}
    for directory in _CATALOG_DIRS:
        base = root / directory
        if base.is_symlink():
            raise CatalogSnapshotError(f"Catalog snapshots cannot contain symlinks: {base}")
        if not base.is_dir():
            if directory in ("skills", "agents"):
                raise CatalogSnapshotError(f"Catalog snapshot source is missing {directory}/.")
            continue
        for path in sorted(base.rglob("*")):
            if path.is_symlink():
                raise CatalogSnapshotError(f"Catalog snapshots cannot contain symlinks: {path}")
            if path.is_file():
                relative = path.relative_to(root).as_posix()
                files[relative] = _sha256(path)
    return files


def export_snapshot(catalog: "SFAA", destination: str | Path) -> Path:
    """Copy the catalog into a portable, integrity-checked directory snapshot.

    The destination must not already exist. The completed snapshot is installed
    with a same-filesystem rename so readers never observe a partially copied tree.
    """
    target = Path(destination).expanduser().resolve()
    source = catalog._data_root.resolve()
    if target == source or source in target.parents:
        raise ValueError("Snapshot destination must not be inside the source catalog.")
    if target.exists():
        raise FileExistsError(f"Snapshot destination already exists: {target}")

    # Reject symlinks before copytree can follow and silently dereference them.
    _snapshot_files(source)
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".sfaa-snapshot-", dir=target.parent))
    try:
        for directory in _CATALOG_DIRS:
            source_dir = source / directory
            if source_dir.is_dir():
                shutil.copytree(source_dir, staging / directory, symlinks=False)
        files = _snapshot_files(staging)
        from . import __version__

        manifest: dict[str, Any] = {
            "schema_version": _SCHEMA_VERSION,
            "sfaa_version": __version__,
            "counts": {
                "skills": sum(name.startswith("skills/") and name.endswith("/SKILL.md") for name in files),
                "agents": sum(name.startswith("agents/") and name.endswith(".md") for name in files),
            },
            "files": files,
        }
        (staging / _MANIFEST).write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        os.rename(staging, target)
    except Exception:
        shutil.rmtree(staging, ignore_errors=True)
        raise
    return target


def open_snapshot(path: str | Path) -> "SFAA":
    """Verify a snapshot's manifest and file hashes, then open it as an SDK.

    Hash verification detects accidental drift; it does not authenticate an
    untrusted snapshot because the manifest itself is not digitally signed.
    """
    from .api import SFAA

    root = Path(path).expanduser().resolve()
    manifest_path = root / _MANIFEST
    if manifest_path.is_symlink():
        raise CatalogSnapshotError("Snapshot manifest must not be a symlink.")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise CatalogSnapshotError(f"Cannot read snapshot manifest at {manifest_path}: {exc}") from exc

    if not isinstance(manifest, dict) or manifest.get("schema_version") != _SCHEMA_VERSION:
        raise CatalogSnapshotError("Unsupported or invalid SFAA snapshot schema version.")
    version = manifest.get("sfaa_version")
    if not isinstance(version, str) or not version.strip():
        raise CatalogSnapshotError("Snapshot manifest is missing its SFAA version.")
    files = manifest.get("files")
    if not isinstance(files, dict) or not files:
        raise CatalogSnapshotError("Snapshot manifest must contain a non-empty files mapping.")

    expected: dict[str, str] = {}
    for name, checksum in files.items():
        if not isinstance(name, str) or not isinstance(checksum, str):
            raise CatalogSnapshotError("Snapshot file entries must map paths to SHA-256 strings.")
        relative = PurePosixPath(name)
        if (
            not relative.parts
            or relative.is_absolute()
            or relative.as_posix() != name
            or "\\" in name
            or ":" in name
            or any(part in (".", "..") for part in relative.parts)
            or relative.parts[0] not in _CATALOG_DIRS
        ):
            raise CatalogSnapshotError(f"Unsafe path in snapshot manifest: {name!r}")
        if len(checksum) != 64 or any(char not in "0123456789abcdef" for char in checksum):
            raise CatalogSnapshotError(f"Invalid SHA-256 digest for snapshot file: {name}")
        expected[name] = checksum

    actual = _snapshot_files(root)
    if actual.keys() != expected.keys():
        missing = sorted(expected.keys() - actual.keys())
        unexpected = sorted(actual.keys() - expected.keys())
        details = []
        if missing:
            details.append(f"missing files: {', '.join(missing[:5])}")
        if unexpected:
            details.append(f"unexpected files: {', '.join(unexpected[:5])}")
        raise CatalogSnapshotError("Snapshot file set does not match its manifest (" + "; ".join(details) + ").")

    for name, checksum in expected.items():
        if actual[name] != checksum:
            raise CatalogSnapshotError(f"Snapshot integrity check failed for {name}.")

    counts = manifest.get("counts")
    if (
        not isinstance(counts, dict)
        or set(counts) != {"skills", "agents"}
        or any(type(value) is not int or value < 0 for value in counts.values())
    ):
        raise CatalogSnapshotError("Snapshot manifest must contain non-negative integer skill and agent counts.")
    actual_counts = {
        "skills": sum(name.startswith("skills/") and name.endswith("/SKILL.md") for name in actual),
        "agents": sum(name.startswith("agents/") and name.endswith(".md") for name in actual),
    }
    if counts != actual_counts:
        raise CatalogSnapshotError("Snapshot catalog counts do not match its manifest.")

    try:
        return SFAA(root)
    except (OSError, ValueError) as exc:
        raise CatalogSnapshotError(f"Snapshot catalog could not be opened: {exc}") from exc
