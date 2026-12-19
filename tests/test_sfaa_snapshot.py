from __future__ import annotations

import json
from pathlib import Path

import pytest

from sfaa import SFAA
from sfaa.snapshot import CatalogSnapshotError, export_snapshot, open_snapshot


def _catalog(tmp_path: Path) -> Path:
    (tmp_path / "skills" / "systems" / "memory-safety").mkdir(parents=True)
    (tmp_path / "agents" / "systems").mkdir(parents=True)
    (tmp_path / "catalog").mkdir()
    (tmp_path / "skills" / "systems" / "memory-safety" / "SKILL.md").write_text(
        "---\nname: memory-safety\ndescription: Review memory safety.\n"
        "metadata:\n  id: memory-safety\n---\nReview bounds and ownership.\n",
        encoding="utf-8",
    )
    (tmp_path / "agents" / "systems" / "systems-engineer.md").write_text(
        "---\nid: systems-engineer\nname: Systems Engineer\n"
        "description: Build reliable systems.\nskills:\n"
        "  required: [memory-safety]\n  optional: []\n---\nDesign systems.\n",
        encoding="utf-8",
    )
    (tmp_path / "catalog" / "categories.json").write_text(
        '{"schema_version":1,"categories":[{"id":"systems","label":"Systems"}]}',
        encoding="utf-8",
    )
    return tmp_path


def test_export_and_open_snapshot_preserves_offline_catalog(tmp_path: Path) -> None:
    source = _catalog(tmp_path / "source")
    destination = export_snapshot(SFAA(source), tmp_path / "pinned")

    # The snapshot remains usable after the original catalog changes.
    (source / "skills" / "systems" / "memory-safety" / "SKILL.md").unlink()
    pinned = open_snapshot(destination)

    assert pinned.skills.get("memory-safety").name == "memory-safety"
    assert pinned.agent_skills("systems-engineer") == {
        "required": ["memory-safety"], "optional": []
    }


def test_snapshot_manifest_records_version_counts_and_hashes(tmp_path: Path) -> None:
    destination = export_snapshot(SFAA(_catalog(tmp_path / "source")), tmp_path / "pinned")
    manifest = json.loads((destination / "sfaa-snapshot.json").read_text(encoding="utf-8"))

    assert manifest["schema_version"] == 1
    assert manifest["sfaa_version"]
    assert manifest["counts"] == {"skills": 1, "agents": 1}
    assert "skills/systems/memory-safety/SKILL.md" in manifest["files"]
    assert len(manifest["files"]["skills/systems/memory-safety/SKILL.md"]) == 64


def test_snapshot_rejects_modified_catalog_file(tmp_path: Path) -> None:
    destination = export_snapshot(SFAA(_catalog(tmp_path / "source")), tmp_path / "pinned")
    skill = destination / "skills" / "systems" / "memory-safety" / "SKILL.md"
    skill.write_text(skill.read_text(encoding="utf-8") + "Changed.\n", encoding="utf-8")

    with pytest.raises(CatalogSnapshotError, match="integrity check failed"):
        open_snapshot(destination)


def test_snapshot_rejects_missing_or_unexpected_files(tmp_path: Path) -> None:
    destination = export_snapshot(SFAA(_catalog(tmp_path / "source")), tmp_path / "pinned")
    (destination / "agents" / "systems" / "extra.md").write_text("extra", encoding="utf-8")

    with pytest.raises(CatalogSnapshotError, match="file set does not match"):
        open_snapshot(destination)


def test_snapshot_rejects_unsupported_manifest_schema(tmp_path: Path) -> None:
    destination = export_snapshot(SFAA(_catalog(tmp_path / "source")), tmp_path / "pinned")
    manifest_path = destination / "sfaa-snapshot.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["schema_version"] = 99
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    with pytest.raises(CatalogSnapshotError, match="Unsupported"):
        open_snapshot(destination)


def test_snapshot_refuses_existing_destination_and_nested_source(tmp_path: Path) -> None:
    source = _catalog(tmp_path / "source")
    sdk = SFAA(source)
    destination = tmp_path / "pinned"
    destination.mkdir()

    with pytest.raises(FileExistsError):
        export_snapshot(sdk, destination)
    with pytest.raises(ValueError, match="inside the source"):
        export_snapshot(sdk, source / "nested")



def test_snapshot_rejects_windows_path_separators_in_manifest(tmp_path: Path) -> None:
    destination = export_snapshot(SFAA(_catalog(tmp_path / "source")), tmp_path / "pinned")
    manifest_path = destination / "sfaa-snapshot.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    checksum = next(iter(manifest["files"].values()))
    manifest["files"]["skills\\..\\outside.txt"] = checksum
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    with pytest.raises(CatalogSnapshotError, match="Unsafe path"):
        open_snapshot(destination)


def test_snapshot_rejects_non_integer_manifest_counts(tmp_path: Path) -> None:
    destination = export_snapshot(SFAA(_catalog(tmp_path / "source")), tmp_path / "pinned")
    manifest_path = destination / "sfaa-snapshot.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["counts"]["skills"] = True
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    with pytest.raises(CatalogSnapshotError, match="non-negative integer"):
        open_snapshot(destination)
