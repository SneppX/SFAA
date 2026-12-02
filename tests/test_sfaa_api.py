from pathlib import Path

import pytest

from sfaa import CatalogError, SFAA

ROOT = Path(__file__).resolve().parents[1]


def test_source_catalog_lists_skills_and_agents():
    catalog = SFAA(ROOT)
    assert len(catalog.list("skills")) == 173
    assert len(catalog.list("agents")) == 170


def test_search_is_case_insensitive_and_deterministic():
    catalog = SFAA(ROOT)
    first = catalog.search("THREAT MODELING", "skills")
    second = catalog.search("threat modeling", "skills")
    assert [entry.id for entry in first] == [entry.id for entry in second]
    assert first and first[0].id == "threat-modeling"


def test_get_returns_full_skill_content():
    entry = SFAA(ROOT).get("defensive-security-review")
    assert "Authorization gate" in entry.content
    assert entry.metadata["license"] == "CC-BY-4.0"


def test_reverse_engineering_category_is_searchable():
    entries = SFAA(ROOT).list("skills", "reverse-engineering")
    assert {entry.id for entry in entries} == {
        "binary-static-analysis", "dynamic-binary-analysis",
        "firmware-reverse-engineering", "protocol-reverse-engineering",
    }


def test_unknown_entry_has_clear_error():
    with pytest.raises(CatalogError, match="not found"):
        SFAA(ROOT).get("not-a-real-skill")


def test_invalid_kind_is_rejected():
    with pytest.raises(ValueError, match="kind"):
        SFAA(ROOT).list("unknown")


def test_category_filter_uses_repository_category():
    entries = SFAA(ROOT).list("skills", "cybersecurity")
    assert entries and all("/cybersecurity/" in entry.path for entry in entries)


def test_namespace_facades_provide_agent_and_skill_access():
    catalog = SFAA(ROOT)
    assert catalog.skills.get("binary-static-analysis").id == "binary-static-analysis"
    assert catalog.agents.get("reverse-engineering-specialist").id == "reverse-engineering-specialist"
    assert catalog.skills.search("binary analysis")
