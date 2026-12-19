from __future__ import annotations

import json

from sfaa.cli import main


def test_version_command(capsys):
    assert main(["version"]) == 0
    assert capsys.readouterr().out.startswith("SFAA ")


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


def test_list_skills_and_agents_are_executable(capsys):
    assert main(["list", "skills", "--limit", "2"]) == 0
    assert "result(s)." in capsys.readouterr().err
    assert main(["list", "agents", "--limit", "2"]) == 0
    assert "result(s)." in capsys.readouterr().err


def test_list_supports_json_and_category_filter(capsys):
    assert main(["list", "skills", "--category", "reverse-engineering", "--limit", "2", "--json"]) == 0
    entries = json.loads(capsys.readouterr().out)
    assert len(entries) == 2
    assert all(item["category"] == "reverse-engineering" for item in entries)


def test_search_supports_both_catalog_kinds_and_json(capsys):
    assert main(["search", "skills", "binary static analysis", "--limit", "1", "--json"]) == 0
    skill_results = json.loads(capsys.readouterr().out)
    assert skill_results[0]["id"] == "binary-static-analysis"

    assert main(["search", "agents", "reverse engineering", "--limit", "1"]) == 0
    captured = capsys.readouterr()
    assert "reverse-engineering-specialist" in captured.out


def test_show_supports_skill_agent_and_json(capsys):
    assert main(["show", "skill", "binary-static-analysis"]) == 0
    assert "Binary Static Analysis" in capsys.readouterr().out

    assert main(["show", "agent", "reverse-engineering-specialist", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["id"] == "reverse-engineering-specialist"
    assert "content" in payload


def test_categories_and_stats_commands(capsys):
    assert main(["categories", "--json"]) == 0
    categories = json.loads(capsys.readouterr().out)
    assert any(item["id"] == "reverse-engineering" for item in categories)

    assert main(["stats", "--json"]) == 0
    stats = json.loads(capsys.readouterr().out)
    assert stats["skills"] == 220
    assert stats["agents"] == 220
    assert stats["offline_catalog"] is True


def test_related_command_supports_text_and_json(capsys):
    assert main([
        "related", "agent", "reverse-engineering-specialist", "--json"
    ]) == 0
    entries = json.loads(capsys.readouterr().out)
    assert entries[0]["id"] == "binary-static-analysis"
    assert entries[0]["kind"] == "skill"

    assert main(["related", "skill", "binary-static-analysis"]) == 0
    output = capsys.readouterr()
    assert "reverse-engineering-specialist" in output.out


def test_related_command_rejects_invalid_limit(capsys):
    assert main(["related", "agent", "reverse-engineering-specialist", "--limit", "0"]) == 2
    assert "limit must be between 1 and 100" in capsys.readouterr().err


def test_dependencies_command_supports_text_and_json(capsys):
    assert main(["dependencies", "reverse-engineering-specialist", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert set(payload) == {"required", "optional"}
    assert payload["required"]
    assert all("id" in entry and "name" in entry for group in payload.values() for entry in group)

    assert main(["dependencies", "reverse-engineering-specialist"]) == 0
    output = capsys.readouterr().out
    assert "Agent: reverse-engineering-specialist" in output
    assert "Required skills:" in output
    assert "binary-static-analysis" in output


def test_export_command_writes_portable_skill_markdown(tmp_path):
    assert main([
        "export", "skill", "binary-static-analysis", "--output", str(tmp_path)
    ]) == 0
    exported = tmp_path / "skills" / "binary-static-analysis" / "SKILL.md"
    assert exported.is_file()
    assert "Binary Static Analysis" in exported.read_text(encoding="utf-8")


def test_export_agent_with_skills_and_context(tmp_path):
    assert main([
        "export", "agent", "reverse-engineering-specialist",
        "--include-skills", "--output", str(tmp_path)
    ]) == 0
    assert (tmp_path / "agents" / "reverse-engineering-specialist.md").is_file()
    assert (tmp_path / "skills" / "binary-static-analysis" / "SKILL.md").is_file()

    context_dir = tmp_path / "context"
    assert main([
        "export", "context", "reverse-engineering-specialist", "--output", str(context_dir)
    ]) == 0
    assert (context_dir / "contexts" / "reverse-engineering-specialist.md").is_file()


def test_export_command_help_does_not_require_an_export_kind(capsys):
    assert main(["export"]) == 0
    assert "skill" in capsys.readouterr().out


def test_export_unknown_entry_returns_clean_error(tmp_path, capsys):
    assert main([
        "export", "skill", "not-a-real-skill", "--output", str(tmp_path)
    ]) == 2
    captured = capsys.readouterr()
    assert "SFAA export error:" in captured.err
    assert "Traceback" not in captured.err


def test_search_invalid_limit_returns_concise_error(capsys):
    assert main(["search", "skills", "memory safety", "--limit", "0"]) == 2
    captured = capsys.readouterr()
    assert "SFAA error: limit must be between 1 and 200." in captured.err
    assert "Traceback" not in captured.err


def test_list_invalid_limit_returns_concise_error(capsys):
    assert main(["list", "skills", "--limit", "0"]) == 2
    captured = capsys.readouterr()
    assert "SFAA error: limit must be between 1 and 200." in captured.err
    assert "Traceback" not in captured.err


def test_show_unknown_entry_returns_concise_error(capsys):
    assert main(["show", "skill", "not-a-real-skill"]) == 2
    captured = capsys.readouterr()
    assert "SFAA error: No skill found" in captured.err
    assert "Traceback" not in captured.err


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


def test_completion_command_emits_native_shell_scripts(capsys):
    expected = {
        "bash": "complete -F _sfaa_complete sfaa",
        "zsh": "#compdef sfaa",
        "powershell": "Register-ArgumentCompleter",
    }
    for shell, marker in expected.items():
        assert main(["completion", shell]) == 0
        output = capsys.readouterr().out
        assert marker in output
        assert "related" in output
        assert "dependencies" in output


def test_doctor_command_runs(monkeypatch, capsys):
    def fake_doctor(*, as_json=False):
        assert as_json is False
        print("SFAA diagnostics")
        print("Self-update: supported")
        return 0

    monkeypatch.setattr("sfaa.cli.doctor", fake_doctor)
    assert main(["doctor"]) == 0
    output = capsys.readouterr().out
    assert "SFAA diagnostics" in output
    assert "Self-update: supported" in output


def test_doctor_command_forwards_json_option(monkeypatch, capsys):
    captured = {}

    def fake_doctor(*, as_json=False):
        captured["as_json"] = as_json
        print('{"self_update":{"supported":true}}')
        return 0

    monkeypatch.setattr("sfaa.cli.doctor", fake_doctor)
    assert main(["doctor", "--json"]) == 0
    assert captured["as_json"] is True
    assert json.loads(capsys.readouterr().out)["self_update"]["supported"] is True
