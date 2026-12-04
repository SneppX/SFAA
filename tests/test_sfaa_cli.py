from __future__ import annotations

from sfaa.cli import main


def test_mcp_command_help_does_not_require_optional_sdk(capsys):
    assert main(["mcp"]) == 0
    assert "serve" in capsys.readouterr().out


def test_mcp_cli_passes_transport_arguments_to_server(monkeypatch):
    captured = {}

    def fake_run_server(**kwargs):
        captured.update(kwargs)

    monkeypatch.setattr("sfaa.mcp.server.run_server", fake_run_server)
    assert main(["mcp", "serve", "--transport", "stdio"]) == 0
    assert captured == {"transport": "stdio", "host": "127.0.0.1", "port": 8765}

def test_update_no_install_alias_maps_to_check_only(monkeypatch):
    captured = {}

    def fake_update(**kwargs):
        captured.update(kwargs)
        return 0

    monkeypatch.setattr("sfaa.cli.update", fake_update)
    assert main(["update", "--no-install"]) == 0
    assert captured["check_only"] is True


def test_export_command_writes_portable_skill_markdown(tmp_path):
    assert main([
        "export", "skill", "binary-static-analysis", "--output", str(tmp_path)
    ]) == 0
    exported = tmp_path / "skills" / "binary-static-analysis" / "SKILL.md"
    assert exported.is_file()
    assert "Binary Static Analysis" in exported.read_text(encoding="utf-8")


def test_export_command_help_does_not_require_an_export_kind(capsys):
    assert main(["export"]) == 0
    assert "skill" in capsys.readouterr().out


def test_search_invalid_limit_returns_concise_error(capsys):
    assert main(["search", "skills", "memory safety", "--limit", "0"]) == 2
    captured = capsys.readouterr()
    assert "SFAA error: limit must be between 1 and 200." in captured.err
    assert "Traceback" not in captured.err


def test_show_unknown_entry_returns_concise_error(capsys):
    assert main(["show", "skill", "not-a-real-skill"]) == 2
    captured = capsys.readouterr()
    assert "SFAA error: No skill found" in captured.err
    assert "Traceback" not in captured.err


def test_search_valid_limit_still_returns_results(capsys):
    assert main(["search", "skills", "memory safety", "--limit", "1"]) == 0
    captured = capsys.readouterr()
    assert "1 result(s)." in captured.err


def test_export_copilot_agent_command_disables_host_tools_by_default(tmp_path, capsys):
    assert main([
        "export", "copilot-agent", "ai-agent-safety-engineer", "--output", str(tmp_path)
    ]) == 0
    output = tmp_path / ".github" / "agents" / "ai-agent-safety-engineer.agent.md"
    assert output.is_file()
    assert "tools: []" in output.read_text(encoding="utf-8")
    assert str(output) in capsys.readouterr().out


def test_export_copilot_agent_command_disables_host_tools_by_default(tmp_path, capsys):
    assert main([
        "export", "copilot-agent", "ai-agent-safety-engineer", "--output", str(tmp_path)
    ]) == 0
    output = tmp_path / ".github" / "agents" / "ai-agent-safety-engineer.agent.md"
    assert output.is_file()
    assert "tools: []" in output.read_text(encoding="utf-8")
    assert str(output) in capsys.readouterr().out


def test_export_copilot_skill_command_writes_project_skill(tmp_path, capsys):
    assert main([
        "export", "copilot-skill", "binary-static-analysis", "--output", str(tmp_path)
    ]) == 0
    output = tmp_path / ".github" / "skills" / "binary-static-analysis" / "SKILL.md"
    assert output.is_file()
    assert str(output) in capsys.readouterr().out


def test_export_copilot_agent_cli_accepts_vscode_target(tmp_path, capsys):
    assert main([
        "export", "copilot-agent", "ai-agent-safety-engineer",
        "--target", "vscode", "--output", str(tmp_path)
    ]) == 0
    output = tmp_path / ".github" / "agents" / "ai-agent-safety-engineer.agent.md"
    assert "target: vscode" in output.read_text(encoding="utf-8")
    assert str(output) in capsys.readouterr().out
