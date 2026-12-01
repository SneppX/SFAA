from pathlib import Path

from skills_for_all.validator import validate_repository


def test_empty_repository_is_valid(tmp_path: Path) -> None:
    result = validate_repository(tmp_path)
    assert result["skills"] == 0
    assert result["agents"] == 0
    assert result["issues"] == []


def test_valid_skill_is_discovered(tmp_path: Path) -> None:
    skill = tmp_path / "skills" / "engineering" / "example"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text(
        "---\nname: example-skill\ndescription: A focused example.\n---\n"
        "# Example\n\nDo the task carefully.\n",
        encoding="utf-8",
    )
    result = validate_repository(tmp_path)
    assert result["skills"] == 1
    assert result["issues"] == []


def test_missing_frontmatter_is_reported(tmp_path: Path) -> None:
    skill = tmp_path / "skills" / "engineering" / "broken"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("# No metadata\n", encoding="utf-8")
    result = validate_repository(tmp_path)
    assert result["skills"] == 0
    assert result["issues"][0]["severity"] == "error"
