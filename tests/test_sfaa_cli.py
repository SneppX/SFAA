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
