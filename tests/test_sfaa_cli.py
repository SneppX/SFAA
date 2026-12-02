from pathlib import Path

from sfaa.cli import main

ROOT = Path(__file__).resolve().parents[1]


def test_cli_lists_catalog(monkeypatch, capsys):
    monkeypatch.chdir(ROOT)
    assert main(["catalog"]) == 0
    output = capsys.readouterr().out
    assert '"skills": 173' in output
    assert '"agents": 170' in output


def test_cli_searches_reverse_engineering_skills(monkeypatch, capsys):
    monkeypatch.chdir(ROOT)
    assert main(["search", "skills", "reverse engineering"]) == 0
    assert "binary-static-analysis" in capsys.readouterr().out


def test_cli_prints_full_agent(monkeypatch, capsys):
    monkeypatch.chdir(ROOT)
    assert main(["show", "agent", "defensive-security-reviewer"]) == 0
    assert "Defensive Security Reviewer" in capsys.readouterr().out


def test_cli_reports_unknown_id(monkeypatch, capsys):
    monkeypatch.chdir(ROOT)
    assert main(["show", "skill", "missing"]) == 2
    assert "not found" in capsys.readouterr().err
