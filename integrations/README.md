# Platform Integrations

Canonical skill and agent definitions are platform-neutral. This directory is for documented adapters and tested export profiles.

Do not add a compatibility badge based only on a format guess. Record host name, version, tested capabilities, date, and evidence. See [Compatibility Policy](../docs/compatibility.md).


## Portable exports

Use the public `sfaa export` commands to write canonical Markdown into an
explicit output directory. Exporting is a file-generation operation only: it
does not alter an AI host's settings, activate skills, or grant tool
permissions. Host-native adapters will be added only after their formats and
supported capabilities have been checked against current official host
documentation and tested.


## MCP host configuration templates

The [MCP guide](../docs/mcp.md) includes local STDIO examples for Claude
Desktop-style clients, Cursor-style clients, VS Code/Copilot, Cline, and
OpenCode. Host-native formats differ; do not reuse a JSON block across hosts
without checking the current official configuration reference.

Configuration examples are not runtime certification. SFAA currently tests
the server through the official MCP SDK client, not through every desktop or
editor host.
