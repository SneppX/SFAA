# Compatibility Policy

Canonical source formats aim for portability, not universal runtime support. Compatibility records must identify platform, format or feature, tested version, date, and evidence.

Distinguish format compatibility from successful import and behavioral evaluation. Platform adapters must not broaden permissions or silently remove safety constraints. If a host cannot represent a field, document the loss.

Initial integration targets are ChatGPT, Codex, Claude, GitHub Copilot, OpenCode, Cursor, and generic Markdown workflows. Add adapters only after checking current official documentation.


## SFAA MCP integration status

| Layer | Status |
|---|---|
| MCP protocol implementation | Tested with the official Python SDK in-memory client and a real loopback Streamable HTTP client/server |
| HTTP Host and Origin protections | Real HTTP tests verify invalid Host returns 421 and invalid Origin returns 403 |
| HTTP request size limit | Real HTTP test verifies oversized request body returns 413 at the configured 1 MiB limit |
| Python 3.12 and 3.13 MCP integration | Covered by the Quality workflow |
| Windows MCP integration | Covered by the Windows CLI job in the Quality workflow |
| Python 3.10 core package | Covered by CI without the optional MCP SDK v2 extra, which requires Python 3.11+ |
| GitHub Copilot custom-agent export | Automated format/content tests; imports and runtime behavior not independently verified |
| VS Code `target: vscode` profile | Local-harness format test only; Local is deprecated for removal in February 2027; no live import/runtime verification |
| GitHub Copilot Agent Skills export | Automated format/content tests; imports and runtime behavior not independently verified |
| Claude Desktop and Cursor examples | Configuration templates; runtime not independently verified |
| VS Code/Copilot, Cline, and OpenCode examples | Configuration syntax checked against official host documentation on 2026-12-03; runtime not independently verified |
| Host-specific tools/resources/prompts behavior | Not claimed unless tested on that exact host and version |

The optional `target: vscode` value selects VS Code's Local schema, not its Copilot harness. VS Code documents the Local harness as deprecated for removal in February 2027; prefer the default `target: github-copilot` for Copilot sessions. The SFAA GitHub Copilot exporters target the documented `.github/agents/*.agent.md` custom-agent and `.github/skills/<id>/SKILL.md` project-skill formats. Custom agents disable tools with `tools: []`; skills do not pre-approve `allowed-tools`. Automated tests verify generated artifacts and metadata constraints, not actual import or runtime behavior. The compatibility manifest records this distinction.

A client may support MCP tools without exposing resources or prompts. The SFAA
server's protocol capabilities do not imply that every host supports every
capability. Runtime compatibility records must include the exact host version,
transport, tested feature set, date, and a reproducible low-impact test.
