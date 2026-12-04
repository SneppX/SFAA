from __future__ import annotations

from pathlib import Path

import pytest

import yaml

import yaml

from sfaa import SFAA, export_agent, export_agent_context, export_copilot_agent, export_copilot_skill, export_skill


def _repository(root: Path) -> Path:
    for skill_id, text in (
        ("memory-safety", "Review bounds and ownership."),
        ("test-design", "Build deterministic regression tests."),
    ):
        folder = root / "skills" / "systems" / skill_id
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "SKILL.md").write_text(
            f"---\nname: {skill_id}\ndescription: A focused workflow.\n"
            f"metadata:\n  id: {skill_id}\n---\n# {skill_id}\n\n{text}\n",
            encoding="utf-8",
        )
    agent_dir = root / "agents" / "systems"
    agent_dir.mkdir(parents=True, exist_ok=True)
    (agent_dir / "systems-engineer.md").write_text(
        "---\nid: systems-engineer\nname: Systems Engineer\n"
        "description: Builds reliable systems.\nversion: '0.1.0'\n"
        "status: experimental\nskills:\n  required:\n    - memory-safety\n"
        "  optional:\n    - test-design\ntools:\n  allow: [repository-read]\n"
        "  deny: [secret-access, production-write]\n---\n"
        "# Role\n\nDesign and verify systems.\n",
        encoding="utf-8",
    )
    return root


def test_export_skill_uses_portable_skill_directory_layout(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path / "repo"))
    output = export_skill(sdk, "memory-safety", tmp_path / "out")
    assert output == tmp_path / "out" / "skills" / "memory-safety" / "SKILL.md"
    assert "Review bounds and ownership." in output.read_text(encoding="utf-8")


def test_export_agent_can_include_declared_skills(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path / "repo"))
    outputs = export_agent(
        sdk, "systems-engineer", tmp_path / "out", include_skills=True
    )
    assert len(outputs) == 3
    assert (tmp_path / "out" / "agents" / "systems-engineer.md").is_file()
    assert (tmp_path / "out" / "skills" / "memory-safety" / "SKILL.md").is_file()
    assert (tmp_path / "out" / "skills" / "test-design" / "SKILL.md").is_file()


def test_export_context_composes_agent_and_required_skills(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path / "repo"))
    output = export_agent_context(sdk, "systems-engineer", tmp_path / "out")
    text = output.read_text(encoding="utf-8")
    assert "Design and verify systems." in text
    assert "Review bounds and ownership." in text
    assert "Build deterministic regression tests." not in text


def test_export_refuses_overwrite_unless_explicitly_enabled(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path / "repo"))
    output = tmp_path / "out"
    export_skill(sdk, "memory-safety", output)
    with pytest.raises(FileExistsError):
        export_skill(sdk, "memory-safety", output)
    export_skill(sdk, "memory-safety", output, overwrite=True)


def test_export_refuses_symlinked_output_subdirectory(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path / "repo"))
    output = tmp_path / "out"
    outside = tmp_path / "outside"
    output.mkdir()
    outside.mkdir()
    try:
        (output / "skills").symlink_to(outside, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("Symlink creation is unavailable in this environment")
    with pytest.raises(ValueError, match="symbolic link"):
        export_skill(sdk, "memory-safety", output)


def test_agent_bundle_preflights_all_outputs_before_writing(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path / "repo"))
    output = tmp_path / "out"
    existing = output / "skills" / "memory-safety" / "SKILL.md"
    existing.parent.mkdir(parents=True)
    existing.write_text("user content", encoding="utf-8")
    with pytest.raises(FileExistsError):
        export_agent(sdk, "systems-engineer", output, include_skills=True)
    assert not (output / "agents" / "systems-engineer.md").exists()
    assert existing.read_text(encoding="utf-8") == "user content"



def test_copilot_agent_export_uses_native_layout_and_disables_tools(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path / "repo"))
    output = export_copilot_agent(sdk, "systems-engineer", tmp_path / "out")
    assert output == tmp_path / "out" / ".github" / "agents" / "systems-engineer.agent.md"
    text = output.read_text(encoding="utf-8")
    _, frontmatter, prompt = text.split("---", 2)
    metadata = yaml.safe_load(frontmatter)
    assert metadata == {
        "name": "Systems Engineer",
        "description": "Builds reliable systems.",
        "target": "github-copilot",
        "tools": [],
    }
    assert "Design and verify systems." in prompt
    assert "Review bounds and ownership." in prompt
    assert "Build deterministic regression tests." not in prompt


def test_copilot_agent_export_can_include_optional_skills(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path / "repo"))
    output = export_copilot_agent(
        sdk, "systems-engineer", tmp_path / "out", include_optional=True
    )
    assert "Build deterministic regression tests." in output.read_text(encoding="utf-8")


def test_copilot_agent_export_rejects_prompt_over_host_limit(tmp_path: Path) -> None:
    root = _repository(tmp_path / "repo")
    agent_path = root / "agents" / "systems" / "systems-engineer.md"
    agent_path.write_text(
        agent_path.read_text(encoding="utf-8") + ("x" * 30_001),
        encoding="utf-8",
    )
    sdk = SFAA(root)
    with pytest.raises(ValueError, match="30,000-character limit"):
        export_copilot_agent(sdk, "systems-engineer", tmp_path / "out")



def test_copilot_agent_export_uses_native_layout_and_disables_tools(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path / "repo"))
    output = export_copilot_agent(sdk, "systems-engineer", tmp_path / "out")
    assert output == tmp_path / "out" / ".github" / "agents" / "systems-engineer.agent.md"
    text = output.read_text(encoding="utf-8")
    _, frontmatter, prompt = text.split("---", 2)
    metadata = yaml.safe_load(frontmatter)
    assert metadata == {
        "name": "Systems Engineer",
        "description": "Builds reliable systems.",
        "target": "github-copilot",
        "tools": [],
    }
    assert "Design and verify systems." in prompt
    assert "Review bounds and ownership." in prompt
    assert "Build deterministic regression tests." not in prompt


def test_copilot_agent_export_can_include_optional_skills(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path / "repo"))
    output = export_copilot_agent(
        sdk, "systems-engineer", tmp_path / "out", include_optional=True
    )
    assert "Build deterministic regression tests." in output.read_text(encoding="utf-8")


def test_copilot_agent_export_rejects_prompt_over_host_limit(tmp_path: Path) -> None:
    root = _repository(tmp_path / "repo")
    agent_path = root / "agents" / "systems" / "systems-engineer.md"
    agent_path.write_text(
        agent_path.read_text(encoding="utf-8") + ("x" * 30_001),
        encoding="utf-8",
    )
    sdk = SFAA(root)
    with pytest.raises(ValueError, match="30,000-character limit"):
        export_copilot_agent(sdk, "systems-engineer", tmp_path / "out")


def test_copilot_skill_export_uses_native_layout_and_minimal_frontmatter(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path / "repo"))
    output = export_copilot_skill(sdk, "memory-safety", tmp_path / "out")
    assert output == tmp_path / "out" / ".github" / "skills" / "memory-safety" / "SKILL.md"
    text = output.read_text(encoding="utf-8")
    _, frontmatter, body = text.split("---", 2)
    metadata = yaml.safe_load(frontmatter)
    assert metadata == {
        "name": "memory-safety",
        "description": "A focused workflow.",
    }
    assert "Review bounds and ownership." in body
    assert "metadata:" not in frontmatter


def test_copilot_skill_export_preserves_license_metadata(tmp_path: Path) -> None:
    root = _repository(tmp_path / "repo")
    skill_path = root / "skills" / "systems" / "memory-safety" / "SKILL.md"
    skill_path.write_text(
        skill_path.read_text(encoding="utf-8").replace(
            "description: A focused workflow.",
            "description: A focused workflow.\nlicense: CC-BY-4.0",
        ),
        encoding="utf-8",
    )
    output = export_copilot_skill(SFAA(root), "memory-safety", tmp_path / "out")
    _, frontmatter, _ = output.read_text(encoding="utf-8").split("---", 2)
    assert yaml.safe_load(frontmatter)["license"] == "CC-BY-4.0"


def test_copilot_skill_export_enforces_host_metadata_limits(tmp_path: Path) -> None:
    root = _repository(tmp_path / "repo")
    skill_path = root / "skills" / "systems" / "memory-safety" / "SKILL.md"
    skill_path.write_text(
        skill_path.read_text(encoding="utf-8").replace(
            "description: A focused workflow.",
            "description: " + ("x" * 1025),
        ),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="1,024 characters"):
        export_copilot_skill(SFAA(root), "memory-safety", tmp_path / "out")


def test_copilot_agent_export_supports_vscode_target(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path / "repo"))
    output = export_copilot_agent(
        sdk, "systems-engineer", tmp_path / "out", target="vscode"
    )
    _, frontmatter, _ = output.read_text(encoding="utf-8").split("---", 2)
    assert yaml.safe_load(frontmatter)["target"] == "vscode"


def test_copilot_agent_export_rejects_unknown_target(tmp_path: Path) -> None:
    sdk = SFAA(_repository(tmp_path / "repo"))
    with pytest.raises(ValueError, match="target must be"):
        export_copilot_agent(
            sdk, "systems-engineer", tmp_path / "out", target="unknown"
        )
