from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from scripts.build_remote_catalog import build_catalog_payload


def _repository(root: Path, *, required_skill: str = "memory-safety") -> Path:
    skill = root / "skills" / "systems-programming" / "memory-safety" / "SKILL.md"
    skill.parent.mkdir(parents=True)
    skill.write_text(
        "---\n"
        "name: memory-safety\n"
        "description: Review memory ownership and bounds.\n"
        "license: CC-BY-4.0\n"
        "metadata:\n"
        "  id: memory-safety\n"
        "  version: '1.0.0'\n"
        "---\n"
        "# Memory safety\n\nReview bounds, ownership, and lifetime invariants.\n",
        encoding="utf-8",
    )
    agent = root / "agents" / "systems" / "systems-engineer.md"
    agent.parent.mkdir(parents=True)
    agent.write_text(
        "---\n"
        "id: systems-engineer\n"
        "name: Systems Engineer\n"
        "description: Design reliable low-level systems.\n"
        "status: experimental\n"
        "skills:\n"
        f"  required: [{required_skill}]\n"
        "  optional: []\n"
        "tools:\n"
        "  allow: [repository-read]\n"
        "  deny: [secret-access, production-write]\n"
        "---\n"
        "# Role\n\nDesign, implement, and verify systems software.\n",
        encoding="utf-8",
    )
    taxonomy = root / "catalog" / "categories.json"
    taxonomy.parent.mkdir(parents=True)
    taxonomy.write_text(
        json.dumps(
            {
                "schema_version": 1,
                "categories": [
                    {"id": "systems-programming", "label": "Systems Programming"}
                ],
            }
        ),
        encoding="utf-8",
    )
    return root


def test_remote_catalog_contains_canonical_content_and_dependencies(tmp_path: Path) -> None:
    payload = build_catalog_payload(_repository(tmp_path))
    assert payload["schema_version"] == 1
    assert payload["counts"] == {"skills": 1, "agents": 1, "categories": 1}
    assert payload["skills"][0]["content"].startswith("---\n")
    assert payload["agents"][0]["required_skills"] == ["memory-safety"]
    assert payload["agents"][0]["optional_skills"] == []
    assert payload["sha256"] == hashlib.sha256(
        json.dumps(
            {key: value for key, value in payload.items() if key != "sha256"},
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
    ).hexdigest()


def test_remote_catalog_is_deterministic(tmp_path: Path) -> None:
    root = _repository(tmp_path)
    assert build_catalog_payload(root) == build_catalog_payload(root)


def test_invalid_repository_cannot_be_exported(tmp_path: Path) -> None:
    root = _repository(tmp_path, required_skill="missing-skill")
    with pytest.raises(ValueError, match="Refusing to export an invalid SFAA catalog"):
        build_catalog_payload(root)


def test_remote_catalog_schema_validates_real_repository() -> None:
    root = Path(__file__).resolve().parents[1]
    payload = build_catalog_payload(root)
    schema = json.loads(
        (root / "schemas" / "remote-catalog.schema.json").read_text(encoding="utf-8")
    )
    assert Draft202012Validator(schema).is_valid(payload)
    assert payload["counts"]["skills"] == len(payload["skills"])
    assert payload["counts"]["agents"] == len(payload["agents"])
    assert payload["counts"]["categories"] == len(payload["categories"])
    assert payload["counts"]["skills"] >= 200
    assert payload["counts"]["agents"] >= 200
