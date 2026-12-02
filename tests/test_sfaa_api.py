from __future__ import annotations

from pathlib import Path

import pytest

from sfaa.api import CatalogNotFoundError, SFAA


def _repository(tmp_path: Path) -> Path:
    (tmp_path / "skills" / "systems" / "memory-safety").mkdir(parents=True)
    (tmp_path / "agents" / "systems").mkdir(parents=True)
    (tmp_path / "catalog").mkdir()
    (tmp_path / "skills" / "systems" / "memory-safety" / "SKILL.md").write_text(
        "---\nname: memory-safety\ndescription: Review memory safety.\nmetadata:\n  id: memory-safety\n---\nReview bounds and ownership.\n",
        encoding="utf-8",
    )
    (tmp_path / "agents" / "systems" / "systems-engineer.md").write_text(
        "---\nid: systems-engineer\nname: Systems Engineer\ndescription: Build reliable systems.\nskills:\n  required: [memory-safety]\n  optional: []\n---\nDesign and verify systems.\n",
        encoding="utf-8",
    )
    (tmp_path / "catalog" / "categories.json").write_text(
        '{"schema_version":1,"categories":[{"id":"systems","label":"Systems"}]}',
        encoding="utf-8",
    )
    return tmp_path


def test_search_and_retrieve_skill_and_agent(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path))
    assert sdk.skills.search("memory safety")[0].id == "memory-safety"
    assert sdk.agents.get("systems-engineer").name == "Systems Engineer"


def test_agent_skill_resolution_and_context_composition(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path))
    assert sdk.agent_skills("systems-engineer") == {
        "required": ["memory-safety"], "optional": []
    }
    context = sdk.compose_agent_context("systems-engineer")
    assert "Design and verify systems." in context
    assert "Review bounds and ownership." in context


def test_unknown_entry_and_invalid_search_are_rejected(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path))
    with pytest.raises(ValueError):
        sdk.skills.get("../outside")
    with pytest.raises(ValueError):
        sdk.skills.search(" ")


def test_missing_catalog_is_explicit(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        SFAA(tmp_path)


def test_exact_phrase_identifier_ranks_above_longer_containing_identifier(tmp_path: Path) -> None:
    root = _repository(tmp_path)
    for skill_id in ("threat-modeling", "game-anti-cheat-threat-modeling"):
        folder = root / "skills" / "security" / skill_id
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text(
            f"---\\nname: {skill_id}\\ndescription: Review threats.\\nmetadata:\\n  id: {skill_id}\\n---\\nAnalyze the threat model.\\n",
            encoding="utf-8",
        )
    sdk = SFAA(root)
    assert sdk.skills.search("threat modeling")[0].id == "threat-modeling"
