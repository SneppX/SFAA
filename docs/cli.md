# SFAA CLI reference

The `sfaa` command is installed with the Python distribution.

## Catalog

- `sfaa --version` — print the installed package version.
- `sfaa version` — print version information.
- `sfaa list skills` — list skills.
- `sfaa list agents` — list specialist agents.
- `sfaa search skills "kernel development"` — search skills.
- `sfaa search agents "reverse engineering"` — search agents.
- `sfaa show skill <skill-id>` — print a complete skill definition.
- `sfaa show agent <agent-id>` — print a complete agent definition.

Search supports `--limit` and `--category`.

## Portable exports

- `sfaa export skill <skill-id> --output ./agent-context` — export one skill to `skills/<id>/SKILL.md`.
- `sfaa export agent <agent-id> --output ./agent-context` — export one agent definition.
- `sfaa export agent <agent-id> --include-skills --output ./agent-context` — export the agent and its declared skills.
- `sfaa export context <agent-id> --output ./agent-context` — export the composed agent and required skill instructions as one Markdown file.
- `sfaa export copilot-skill <skill-id> --output <repository-root>` — generate a GitHub Copilot project skill at `.github/skills/<id>/SKILL.md`, without pre-approving tools.
- `sfaa export copilot-agent <agent-id> --output <repository-root>` — generate a GitHub Copilot custom-agent profile at `.github/agents/<id>.agent.md`. It disables all tools by default; use `--target vscode` only for VS Code's deprecated Local harness (scheduled for removal in February 2027); use the default `github-copilot` target for Copilot-harness sessions. Review/configure host tools explicitly.
- Add `--force` only when an existing export should be replaced.

Exports are portable Markdown files. They do not modify host configuration, execute agents, or grant tools. Existing files are preserved unless `--force` is supplied; symbolic-link output paths are refused.

## MCP

Install the optional extra with `python -m pip install "sfaa[mcp]"`, then run
`sfaa mcp serve`. See [the MCP guide](mcp.md) for transports and host setup.

## Updates

- `sfaa update` — check the stable channel and automatically update when possible.
- `sfaa update --check` — check without installing.
- `sfaa update --no-install` — alias for `--check`.
- `sfaa update --channel beta` — check stable and prerelease versions.
- `sfaa update --version 0.2.1` — request a specific published version.

See [the update manager guide](update-manager.md) for installation and security behavior.
