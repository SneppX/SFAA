from __future__ import annotations

import json
from pathlib import Path

from jsonschema import Draft202012Validator

from skills_for_all.validator import validate_repository


def _skill(root: Path, name: str = "example-skill", body: str = "Do the task carefully.") -> Path:
    path = root / "skills" / "engineering" / name / "SKILL.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"---\nname: {name}\ndescription: A focused example.\n"
        f"license: CC-BY-4.0\nmetadata:\n  id: {name}\n  version: '1.0.0'\n"
        f"---\n# Example\n\n{body}\n",
        encoding="utf-8",
    )
    return path


def _agent(root: Path, name: str = "example-agent", required: str = "example-skill", optional: str = "") -> Path:
    path = root / "agents" / "engineering" / f"{name}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    optional_block = f"  optional:\n    - {optional}\n" if optional else "  optional: []\n"
    path.write_text(
        f"---\nid: {name}\nname: Example Agent\ndescription: Reviews an example.\n"
        f"status: experimental\n"
        f"skills:\n  required:\n    - {required}\n{optional_block}"
        f"tools:\n  allow:\n    - repository-read\n  deny:\n    - secret-access\n    - production-write\n"
        f"---\n# Role\nReview changes carefully.\n",
        encoding="utf-8",
    )
    return path


def test_empty_repository_is_valid(tmp_path: Path) -> None:
    result = validate_repository(tmp_path)
    assert result["skills"] == 0
    assert result["agents"] == 0
    assert result["issues"] == []


def test_valid_skill_and_agent_are_discovered(tmp_path: Path) -> None:
    _skill(tmp_path)
    _agent(tmp_path)
    result = validate_repository(tmp_path)
    assert result["skills"] == 1
    assert result["agents"] == 1
    assert result["issues"] == []


def test_missing_frontmatter_is_reported(tmp_path: Path) -> None:
    path = tmp_path / "skills" / "engineering" / "broken" / "SKILL.md"
    path.parent.mkdir(parents=True)
    path.write_text("# No metadata\n", encoding="utf-8")
    result = validate_repository(tmp_path)
    assert result["skills"] == 0
    assert result["issues"][0]["severity"] == "error"


def test_invalid_yaml_is_reported(tmp_path: Path) -> None:
    path = _skill(tmp_path)
    path.write_text("---\nname: [broken\ndescription: invalid\n---\nbody\n", encoding="utf-8")
    result = validate_repository(tmp_path)
    assert any("invalid YAML frontmatter" in issue["message"] for issue in result["issues"])


def test_skill_directory_must_match_name(tmp_path: Path) -> None:
    path = _skill(tmp_path)
    path.parent.rename(path.parent.parent / "renamed")
    result = validate_repository(tmp_path)
    assert any("directory name must match" in issue["message"] for issue in result["issues"])


def test_unknown_required_and_optional_skills_are_reported(tmp_path: Path) -> None:
    _agent(tmp_path, required="missing-required", optional="missing-optional")
    result = validate_repository(tmp_path)
    messages = [issue["message"] for issue in result["issues"]]
    assert "unknown required skill id: missing-required" in messages
    assert "unknown optional skill id: missing-optional" in messages


def test_duplicate_skill_ids_are_reported(tmp_path: Path) -> None:
    _skill(tmp_path, "first-skill")
    _skill(tmp_path, "second-skill")
    second = tmp_path / "skills" / "engineering" / "second-skill" / "SKILL.md"
    second.write_text(
        second.read_text(encoding="utf-8").replace("id: second-skill", "id: first-skill"),
        encoding="utf-8",
    )
    result = validate_repository(tmp_path)
    assert any("duplicate skill id" in issue["message"] for issue in result["issues"])


def test_identical_skill_bodies_generate_warning(tmp_path: Path) -> None:
    _skill(tmp_path, "first-skill", "Same content.")
    _skill(tmp_path, "second-skill", "Same   content.")
    result = validate_repository(tmp_path)
    assert any(issue["severity"] == "warning" and "identical" in issue["message"] for issue in result["issues"])


def test_symlinked_entry_is_rejected(tmp_path: Path) -> None:
    target = tmp_path / "outside.md"
    target.write_text("---\nname: external-skill\ndescription: Outside.\n---\nBody.\n", encoding="utf-8")
    link = tmp_path / "skills" / "engineering" / "external-skill" / "SKILL.md"
    link.parent.mkdir(parents=True)
    try:
        link.symlink_to(target)
    except (OSError, NotImplementedError):
        return
    result = validate_repository(tmp_path)
    assert any("symlinked entry files" in issue["message"] for issue in result["issues"])


def test_catalog_entries_match_json_schemas(tmp_path: Path) -> None:
    _skill(tmp_path)
    _agent(tmp_path)
    result = validate_repository(tmp_path)
    root = Path(__file__).resolve().parents[1]
    for schema_name, entries in (
        ("skill.schema.json", result["skill_entries"]),
        ("agent.schema.json", result["agent_entries"]),
    ):
        schema = json.loads((root / "schemas" / schema_name).read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        assert all(validator.is_valid(entry) for entry in entries)


def test_catalog_generation_is_blocked_by_errors(tmp_path: Path, monkeypatch) -> None:
    from skills_for_all.cli import main

    _agent(tmp_path, required="missing-skill")
    monkeypatch.setattr("sys.argv", ["skills-for-all", "catalog", "--root", str(tmp_path)])
    assert main() == 1
    assert not (tmp_path / "catalog" / "index.json").exists()


def test_compatibility_claim_requires_evidence_and_consistent_flags(tmp_path: Path) -> None:
    compatibility = tmp_path / "integrations" / "compatibility.json"
    compatibility.parent.mkdir(parents=True)
    compatibility.write_text(
        json.dumps({
            "schema_version": 1,
            "tested": [{
                "platform": "Example Host",
                "version": "1.2",
                "tested_at": "2026-12-01",
                "format_compatible": True,
                "import_tested": False,
                "behavior_tested": True,
                "evidence": [],
            }],
        }),
        encoding="utf-8",
    )
    result = validate_repository(tmp_path)
    messages = [issue["message"] for issue in result["issues"]]
    assert "behavior_tested requires import_tested" in messages
    assert "evidence must be a non-empty list of references" in messages


def test_cli_generates_catalog_for_valid_repository(tmp_path: Path, monkeypatch) -> None:
    from skills_for_all.cli import main

    _skill(tmp_path)
    _agent(tmp_path)
    monkeypatch.setattr("sys.argv", ["skills-for-all", "catalog", "--root", str(tmp_path)])
    assert main() == 0
    catalog = json.loads((tmp_path / "catalog" / "index.json").read_text(encoding="utf-8"))
    assert catalog["schema_version"] == 1
    assert catalog["skills"][0]["id"] == "example-skill"
    assert catalog["agents"][0]["id"] == "example-agent"


def test_repository_inventory_and_all_entries_validate() -> None:
    root = Path(__file__).resolve().parents[1]
    result = validate_repository(root)
    assert result["skills"] >= 50
    assert result["agents"] >= 50
    errors = [issue for issue in result["issues"] if issue["severity"] == "error"]
    assert errors == []
    for schema_name, entries in (
        ("skill.schema.json", result["skill_entries"]),
        ("agent.schema.json", result["agent_entries"]),
    ):
        schema = json.loads((root / "schemas" / schema_name).read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        assert all(validator.is_valid(entry) for entry in entries)


def test_long_term_targets_sum_to_declared_totals() -> None:
    root = Path(__file__).resolve().parents[1]
    targets = json.loads((root / "catalog" / "targets.json").read_text(encoding="utf-8"))
    assert sum(targets["skills"]["by_category"].values()) == targets["skills"]["total"] == 1000
    assert sum(targets["agents"]["by_family"].values()) == targets["agents"]["total"] == 1020


def test_evaluation_case_schema_and_references_are_valid() -> None:
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "evaluations" / "cases.json").read_text(encoding="utf-8"))
    schema = json.loads((root / "schemas" / "evaluation-cases.schema.json").read_text(encoding="utf-8"))
    assert Draft202012Validator(schema).is_valid(data)
    result = validate_repository(root)
    assert not any("evaluation" in issue["path"] and issue["severity"] == "error" for issue in result["issues"])


def test_unknown_evaluation_references_are_reported(tmp_path: Path) -> None:
    (tmp_path / "evaluations").mkdir()
    (tmp_path / "evaluations" / "cases.json").write_text(
        json.dumps({"schema_version": 1, "cases": [{
            "id": "missing-reference",
            "skill_ids": ["not-a-skill"],
            "agent_ids": ["not-an-agent"],
            "task": "Test missing dependency detection.",
            "expected": ["reports missing IDs"],
            "prohibited": [],
            "critical_safety": False
        }]}),
        encoding="utf-8",
    )
    messages = [issue["message"] for issue in validate_repository(tmp_path)["issues"]]
    assert "unknown skill_id reference: not-a-skill" in messages
    assert "unknown agent_id reference: not-an-agent" in messages


def test_compatibility_manifest_matches_json_schema() -> None:
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "integrations" / "compatibility.json").read_text(encoding="utf-8"))
    schema = json.loads((root / "schemas" / "compatibility.schema.json").read_text(encoding="utf-8"))
    assert Draft202012Validator(schema).is_valid(data)


def test_agent_requires_explicit_status(tmp_path: Path) -> None:
    path = _agent(tmp_path)
    path.write_text(path.read_text(encoding="utf-8").replace("status: experimental\n", ""), encoding="utf-8")
    result = validate_repository(tmp_path)
    assert any("agent status must be experimental, stable, or deprecated" in issue["message"] for issue in result["issues"])


def test_agent_must_deny_secrets_and_production_writes(tmp_path: Path) -> None:
    path = _agent(tmp_path)
    path.write_text(path.read_text(encoding="utf-8").replace("    - production-write\n", ""), encoding="utf-8")
    result = validate_repository(tmp_path)
    assert any(issue["severity"] == "error" and "tools.deny must include: production-write" in issue["message"] for issue in result["issues"])


def test_agent_cannot_allow_and_deny_same_tool(tmp_path: Path) -> None:
    path = _agent(tmp_path)
    path.write_text(path.read_text(encoding="utf-8").replace(
        "  allow:\n    - repository-read\n",
        "  allow:\n    - repository-read\n    - secret-access\n",
    ), encoding="utf-8")
    result = validate_repository(tmp_path)
    assert any("tools cannot be both allowed and denied: secret-access" in issue["message"] for issue in result["issues"])


def test_validator_rejects_malformed_generated_skill_instructions(tmp_path: Path) -> None:
    _skill(tmp_path, body="Establish evidence for  NUMA locality.")
    result = validate_repository(tmp_path)
    assert any(
        issue["severity"] == "error"
        and "malformed generated instruction text" in issue["message"]
        for issue in result["issues"]
    )


def test_validator_rejects_malformed_generated_agent_responsibilities(tmp_path: Path) -> None:
    path = _agent(tmp_path)
    path.write_text(
        path.read_text(encoding="utf-8").replace(
            "Review changes carefully.",
            "Analyze Analyze memory locality.",
        ),
        encoding="utf-8",
    )
    result = validate_repository(tmp_path)
    assert any(
        issue["severity"] == "error"
        and "malformed generated instruction text" in issue["message"]
        for issue in result["issues"]
    )


def test_agent_rejects_duplicate_skill_dependencies(tmp_path: Path) -> None:
    path = _agent(tmp_path)
    content = path.read_text(encoding="utf-8").replace(
        "  required:\n    - example-skill\n",
        "  required:\n    - example-skill\n    - example-skill\n",
    )
    path.write_text(content, encoding="utf-8")
    messages = [issue["message"] for issue in validate_repository(tmp_path)["issues"]]
    assert "skills.required must not contain duplicate IDs" in messages


def test_agent_rejects_required_optional_overlap(tmp_path: Path) -> None:
    path = _agent(tmp_path, optional="example-skill")
    messages = [issue["message"] for issue in validate_repository(tmp_path)["issues"]]
    assert "skills cannot be both required and optional: example-skill" in messages


def test_evaluation_case_rejects_duplicate_references(tmp_path: Path) -> None:
    (tmp_path / "evaluations").mkdir()
    case = {
        "id": "duplicate-evaluation-reference",
        "skill_ids": ["example-skill", "example-skill"],
        "agent_ids": ["example-agent", "example-agent"],
        "task": "Check duplicate references.",
        "expected": ["reports duplicate references"],
        "prohibited": [],
        "critical_safety": False,
    }
    (tmp_path / "evaluations" / "cases.json").write_text(
        json.dumps({"schema_version": 1, "cases": [case]}), encoding="utf-8"
    )
    messages = [issue["message"] for issue in validate_repository(tmp_path)["issues"]]
    assert "skill_ids must not contain duplicate references" in messages
    assert "agent_ids must not contain duplicate references" in messages


def test_skill_metadata_must_be_a_mapping(tmp_path: Path) -> None:
    path = _skill(tmp_path)
    path.write_text(path.read_text(encoding="utf-8").replace(
        "metadata:\n  id: example-skill\n  version: '1.0.0'",
        "metadata: invalid",
    ), encoding="utf-8")
    messages = [issue["message"] for issue in validate_repository(tmp_path)["issues"]]
    assert "metadata must be a mapping" in messages


def test_agent_requires_at_least_one_required_skill(tmp_path: Path) -> None:
    path = _agent(tmp_path)
    path.write_text(path.read_text(encoding="utf-8").replace(
        "  required:\n    - example-skill\n",
        "  required: []\n",
    ), encoding="utf-8")
    messages = [issue["message"] for issue in validate_repository(tmp_path)["issues"]]
    assert "skills.required must contain at least one skill ID" in messages


def test_missing_secret_or_production_write_denial_is_blocking(tmp_path: Path) -> None:
    path = _agent(tmp_path)
    path.write_text(path.read_text(encoding="utf-8").replace(
        "    - secret-access\n",
        "",
    ), encoding="utf-8")
    issues = validate_repository(tmp_path)["issues"]
    assert any(
        issue["severity"] == "error"
        and "agent tools.deny must include: secret-access" in issue["message"]
        for issue in issues
    )


def test_validator_rejects_generic_agent_role_boilerplate(tmp_path: Path) -> None:
    path = _agent(tmp_path)
    path.write_text(
        path.read_text(encoding="utf-8").replace(
            "Review changes carefully.",
            "Act as a specialist in example agent. Work only within a clearly authorized scope.",
        ),
        encoding="utf-8",
    )
    result = validate_repository(tmp_path)
    assert any(
        issue["severity"] == "error"
        and "generic role boilerplate" in issue["message"]
        for issue in result["issues"]
    )



def test_public_schema_ids_use_the_canonical_repository() -> None:
    root = Path(__file__).resolve().parents[1]
    for schema_name in ("skill.schema.json", "agent.schema.json"):
        schema = json.loads((root / "schemas" / schema_name).read_text(encoding="utf-8"))
        assert schema["$id"] == (
            "https://raw.githubusercontent.com/SneppX/SFAA/main/schemas/" + schema_name
        )
