from __future__ import annotations

import json
from pathlib import Path

from skills_for_all.cli import main


def _write_skill(root: Path, name: str, body: str) -> None:
    path = root / "skills" / "engineering" / name / "SKILL.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"---\nname: {name}\ndescription: A focused test skill.\n---\n{body}\n",
        encoding="utf-8",
    )


def test_validate_json_output_is_machine_readable(tmp_path: Path, monkeypatch, capsys) -> None:
    _write_skill(tmp_path, "example-skill", "Perform a bounded task.")
    monkeypatch.setattr(
        "sys.argv",
        ["skills-for-all", "validate", "--root", str(tmp_path), "--json"],
    )

    assert main() == 0
    report = json.loads(capsys.readouterr().out)
    assert report["skills"] == 1
    assert report["agents"] == 0
    assert report["issues"] == []


def test_strict_mode_treats_duplicate_content_warning_as_failure(
    tmp_path: Path, monkeypatch, capsys
) -> None:
    _write_skill(tmp_path, "first-skill", "Same reusable workflow.")
    _write_skill(tmp_path, "second-skill", "Same reusable workflow.")
    monkeypatch.setattr(
        "sys.argv",
        ["skills-for-all", "validate", "--root", str(tmp_path), "--strict"],
    )

    assert main() == 1
    output = capsys.readouterr().out
    assert "warning:" in output
    assert "Validated 2 skills" in output


def test_json_output_is_rejected_for_catalog_command(monkeypatch) -> None:
    monkeypatch.setattr("sys.argv", ["skills-for-all", "catalog", "--json"])

    try:
        main()
    except SystemExit as exc:
        assert exc.code == 2
    else:
        raise AssertionError("catalog --json must be rejected")
