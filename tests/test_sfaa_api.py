from __future__ import annotations

from pathlib import Path

import pytest

from sfaa.api import CatalogFormatError, CatalogNotFoundError, SFAA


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


def test_agent_dependencies_resolve_required_and_optional_entries(tmp_path: Path) -> None:
    root = _repository(tmp_path)
    optional = root / "skills" / "systems" / "diagnostics"
    optional.mkdir()
    (optional / "SKILL.md").write_text(
        "---\nname: diagnostics\ndescription: Diagnose failures.\n"
        "metadata:\n  id: diagnostics\n---\nCollect evidence first.\n",
        encoding="utf-8",
    )
    agent_path = root / "agents" / "systems" / "systems-engineer.md"
    agent_path.write_text(
        agent_path.read_text(encoding="utf-8").replace(
            "optional: []", "optional: [diagnostics]"
        ),
        encoding="utf-8",
    )

    dependencies = SFAA(root).agent_dependencies("systems-engineer")

    assert [entry.id for entry in dependencies["required"]] == ["memory-safety"]
    assert [entry.id for entry in dependencies["optional"]] == ["diagnostics"]
    assert all(entry.kind == "skill" for group in dependencies.values() for entry in group)


def test_related_entries_prioritize_direct_agent_skill_dependencies(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path))

    related_to_agent = sdk.related_entries("systems-engineer", kind="agent")
    related_to_skill = sdk.related_entries("memory-safety", kind="skill")

    assert related_to_agent[0].id == "memory-safety"
    assert related_to_agent[0].kind == "skill"
    assert related_to_skill[0].id == "systems-engineer"
    assert related_to_skill[0].kind == "agent"
    assert all(entry.id != "systems-engineer" for entry in related_to_agent)


def test_related_entries_validate_kind_limit_and_identifier(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path))

    with pytest.raises(ValueError, match="kind must be"):
        sdk.related_entries("systems-engineer", kind="unknown")
    with pytest.raises(ValueError, match="limit must be between 1 and 100"):
        sdk.related_entries("systems-engineer", kind="agent", limit=0)
    with pytest.raises(CatalogNotFoundError):
        sdk.related_entries("missing-agent", kind="agent")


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
            f"---\nname: {skill_id}\ndescription: Review threats.\nmetadata:\n  id: {skill_id}\n---\nAnalyze the threat model.\n",
            encoding="utf-8",
        )
    sdk = SFAA(root)
    assert sdk.skills.search("threat modeling")[0].id == "threat-modeling"


def test_optional_skill_is_labeled_correctly_in_composed_context(tmp_path: Path) -> None:
    root = _repository(tmp_path)
    optional = root / "skills" / "systems" / "diagnostics"
    optional.mkdir()
    (optional / "SKILL.md").write_text(
        "---\nname: diagnostics\ndescription: Diagnose failures.\n"
        "metadata:\n  id: diagnostics\n---\nCollect evidence first.\n",
        encoding="utf-8",
    )
    agent_path = root / "agents" / "systems" / "systems-engineer.md"
    content = agent_path.read_text(encoding="utf-8").replace(
        "optional: []", "optional: [diagnostics]"
    )
    agent_path.write_text(content, encoding="utf-8")

    sdk = SFAA(root)
    required_only = sdk.compose_agent_context("systems-engineer")
    full = sdk.compose_agent_context("systems-engineer", include_optional=True)

    assert "# Required skill: memory-safety" in required_only
    assert "diagnostics" not in required_only
    assert "# Optional skill: diagnostics" in full


@pytest.mark.parametrize(
    ("skills_block", "message"),
    [
        ("skills: []", "must declare skills as a mapping"),
        ("skills:\n  required: memory-safety", "skills.required must be a list"),
        ("skills:\n  required: [memory-safety, 7]", "non-string skill ID"),
        (
            "skills:\n  required: [memory-safety, memory-safety]",
            "duplicate skills.required",
        ),
        (
            "skills:\n  required: [memory-safety]\n  optional: [memory-safety]",
            "both required and optional",
        ),
    ],
)
def test_agent_skill_metadata_is_rejected_when_malformed(
    tmp_path: Path, skills_block: str, message: str
) -> None:
    root = _repository(tmp_path)
    agent_path = root / "agents" / "systems" / "systems-engineer.md"
    content = agent_path.read_text(encoding="utf-8")
    start = content.index("skills:")
    end = content.index("---", start)
    content = content[:start] + skills_block + "\n" + content[end:]
    agent_path.write_text(content, encoding="utf-8")

    sdk = SFAA(root)
    with pytest.raises(ValueError, match=message):
        sdk.agent_skills("systems-engineer")


def test_agent_skill_reference_to_missing_skill_fails_explicitly(tmp_path: Path) -> None:
    root = _repository(tmp_path)
    agent_path = root / "agents" / "systems" / "systems-engineer.md"
    content = agent_path.read_text(encoding="utf-8").replace(
        "required: [memory-safety]", "required: [missing-skill]"
    )
    agent_path.write_text(content, encoding="utf-8")

    sdk = SFAA(root)
    with pytest.raises(CatalogNotFoundError, match="missing-skill"):
        sdk.compose_agent_context("systems-engineer")



def test_catalog_list_reports_malformed_entries_instead_of_silently_skipping(tmp_path: Path) -> None:
    root = _repository(tmp_path)
    broken = root / "skills" / "systems" / "broken" / "SKILL.md"
    broken.parent.mkdir()
    broken.write_text("---\nname: [broken\ndescription: invalid\n---\nbody\n", encoding="utf-8")
    with pytest.raises(CatalogFormatError, match="Invalid skill entry"):
        SFAA(root).skills.list()


def test_catalog_rejects_non_mapping_skill_metadata(tmp_path: Path) -> None:
    root = _repository(tmp_path)
    skill = root / "skills" / "systems" / "memory-safety" / "SKILL.md"
    skill.write_text(
        "---\nname: memory-safety\ndescription: Review memory safety.\n"
        "metadata: invalid\n---\nBody.\n",
        encoding="utf-8",
    )
    with pytest.raises(CatalogFormatError, match="metadata must be a mapping"):
        SFAA(root).skills.list()


def test_catalog_rejects_duplicate_skill_ids(tmp_path: Path) -> None:
    root = _repository(tmp_path)
    duplicate = root / "skills" / "systems" / "duplicate" / "SKILL.md"
    duplicate.parent.mkdir()
    duplicate.write_text(
        "---\nname: duplicate\ndescription: Duplicate ID.\n"
        "metadata:\n  id: memory-safety\n---\nBody.\n",
        encoding="utf-8",
    )
    with pytest.raises(CatalogFormatError, match="duplicate skill ID"):
        SFAA(root).skills.list()


def test_catalog_rejects_invalid_agent_ids(tmp_path: Path) -> None:
    root = _repository(tmp_path)
    agent = root / "agents" / "systems" / "systems-engineer.md"
    agent.write_text(
        agent.read_text(encoding="utf-8").replace("id: systems-engineer", "id: Invalid ID"),
        encoding="utf-8",
    )
    with pytest.raises(CatalogFormatError, match="lowercase kebab-case"):
        SFAA(root).agents.list()
