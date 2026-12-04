# Platform Integrations

Canonical skill and agent definitions are platform-neutral. This directory is for documented adapters and tested export profiles.

Do not add a compatibility badge based only on a format guess. Record host name, version, tested capabilities, date, and evidence. See [Compatibility Policy](../docs/compatibility.md).


## Portable exports

Use the public `sfaa export` commands to write canonical Markdown into an
explicit output directory. Exporting is a file-generation operation only: it
does not alter an AI host's settings, activate skills, or grant tool
permissions. The custom-agent exporter writes the documented `.agent.md` format for both `github-copilot` and `vscode` targets. The `vscode` target selects the deprecated Local harness (scheduled for removal in February 2027); use the default `github-copilot` target for current Copilot-harness sessions
workspace layout and sets `tools: []` so export cannot grant host capabilities.
SFAA's abstract allow/deny policy is not mapped to host tool aliases. This is a
format-level adapter with automated output tests; runtime behavior is not yet
certified on GitHub.com, Copilot CLI, or VS Code. The compatibility manifest records format compatibility separately from import and behavior testing.


## MCP host configuration templates

The [MCP guide](../docs/mcp.md) includes local STDIO examples for Claude
Desktop-style clients, Cursor-style clients, VS Code/Copilot, Cline, and
OpenCode. Host-native formats differ; do not reuse a JSON block across hosts
without checking the current official configuration reference.

Configuration examples are not runtime certification. SFAA currently tests
the server through the official MCP SDK client, not through every desktop or
editor host.
