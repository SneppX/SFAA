# SFAA CLI reference

The `sfaa` command is installed with the Python distribution. All catalog commands use the bundled offline catalog and do not require network access.

## Catalog commands

- `sfaa --version` or `sfaa version` — display the installed version.
- `sfaa stats` — display the version and catalog counts.
- `sfaa stats --json` — emit machine-readable catalog statistics.
- `sfaa categories` — list the available catalog categories.
- `sfaa categories --json` — emit the category taxonomy as JSON.
- `sfaa list skills` — list all skills.
- `sfaa list agents` — list all specialist agents.
- `sfaa list skills --category cybersecurity --limit 20` — filter and limit results.
- `sfaa search skills "kernel development"` — search skills.
- `sfaa search agents "reverse engineering"` — search agents.
- `sfaa show skill <skill-id>` — print a complete skill definition.
- `sfaa show agent <agent-id>` — print a complete agent definition.

List and search accept `--limit` (1–200), `--category`, and `--json` where applicable. Show accepts `--json` to include entry metadata and content in a JSON object. JSON output is written to standard output; human-readable result counts are written to standard error.

## Portable exports

- `sfaa export skill <skill-id> --output ./agent-context` — export one skill to `skills/<id>/SKILL.md`.
- `sfaa export agent <agent-id> --output ./agent-context` — export one agent definition.
- `sfaa export agent <agent-id> --include-skills --output ./agent-context` — export the agent and its declared skills.
- `sfaa export context <agent-id> --output ./agent-context` — export composed agent and required skill instructions as one Markdown file.
- `sfaa export copilot-skill <skill-id> --output <repository-root>` — generate a GitHub Copilot project skill at `.github/skills/<id>/SKILL.md`.
- `sfaa export copilot-agent <agent-id> --output <repository-root>` — generate a GitHub Copilot custom-agent profile at `.github/agents/<id>.agent.md`. It disables all tools by default; use `--target vscode` only for VS Code's deprecated Local harness (scheduled for removal in February 2027); use the default `github-copilot` target for Copilot-harness sessions. Review/configure host tools explicitly.
- Add `--force` only when an existing export should be replaced.

Exports are portable Markdown files. They do not modify host configuration, execute agents, or grant tools. Existing files are preserved unless `--force` is supplied; symbolic-link output paths are refused.

## MCP

Install the optional extra with `python -m pip install "sfaa[mcp]"`, then run `sfaa mcp serve`. See [the MCP guide](mcp.md) for transports and host setup. Unauthenticated HTTP mode is restricted to loopback addresses.

## Updates and diagnostics

- `sfaa update` — check the stable channel and automatically update when possible.
- `sfaa update --check` — check without installing.
- `sfaa update --channel beta` — include prereleases.
- `sfaa doctor` — inspect Python, installation path, package manager, and self-update support.
- `sfaa update --check` — check without installing.
- `sfaa update --no-install` — alias for `--check`.
- `sfaa update --channel beta` — check stable and prerelease versions.
- `sfaa update --version 0.3.2` — request a specific published version.

See [the update manager guide](update-manager.md) for installation and security behavior.
