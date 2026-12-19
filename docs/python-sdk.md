# SFAA Python SDK and CLI

## Install

```bash
python -m pip install sfaa
```

The distribution includes the canonical skills, agents, category taxonomy, schemas, and evaluation case files. Catalog reads work offline after installation.

## Python API

```python
from sfaa import SFAA

sfaa = SFAA()
skills = sfaa.skills.search("kernel development", limit=10)
agents = sfaa.agents.search("systems programming")
skill = sfaa.skills.get("c-memory-safety")
agent = sfaa.agents.get("systems-engineer")

required = sfaa.agent_skills(agent.id)
dependencies = sfaa.agent_dependencies(agent.id)
context = sfaa.compose_agent_context(agent.id)
related = sfaa.related_entries(agent.id, kind="agent", limit=5)
```

The API provides `skills` and `agents` collections. Each supports `list(category=...)`, `search(query, limit=..., category=...)`, and `get(stable_id)`. Entries expose their ID, name, description, category, metadata, path, original Markdown content, and body.

Pass a repository root to work against a checked-out catalog: `SFAA(root="./Skills-for-all-AI")`.

`compose_agent_context` only retrieves and combines declared instructions. It does not execute an agent, run code, invoke tools, or grant permissions.
`related_entries(entry_id, kind=..., limit=...)` performs offline catalog discovery. Direct agent/skill dependency links rank first, followed by shared terms and same-kind category matches. Results are deterministic and do not use model inference or network access. The CLI exposes this as `sfaa related skill|agent <id>` with text or JSON output.
`sfaa doctor --json` returns a stable JSON object containing the installed version, Python executable/runtime, installation path and manager (when available), and whether automatic self-update is supported. Diagnostics are local and do not contact PyPI.

## Pinned catalog snapshots

Create a self-contained copy of the catalog and reopen it later without depending on the original checkout:

```python
from sfaa import SFAA, export_snapshot, open_snapshot

catalog = SFAA()
snapshot_path = export_snapshot(catalog, "./vendor/sfaa-catalog")
pinned_catalog = open_snapshot(snapshot_path)

entry = pinned_catalog.skills.get("binary-static-analysis")
```

Snapshots contain the skills, agents, and category taxonomy plus a `sfaa-snapshot.json` manifest. The manifest records the producing SFAA version, schema version, entry counts, and SHA-256 hashes for every included catalog file. `open_snapshot` verifies the complete file set, hashes, and counts before exposing the catalog. Modified, missing, unexpected, malformed, or unsupported snapshot content is rejected with `CatalogSnapshotError`. Snapshot creation rejects symlinks, never overwrites an existing destination, and installs the completed directory using a same-filesystem rename. Snapshots are local directory trees; no network access or additional dependencies are required.

The manifest is not digitally signed. Hash checks detect accidental changes relative to the manifest, but do not prove who created a snapshot or protect against an attacker who can replace both catalog files and manifest. Obtain snapshots from a trusted source when provenance matters.

## Shell completion

Generate a completion script with `sfaa completion bash`, `sfaa completion zsh`, or `sfaa completion powershell`. The command prints shell-native code to standard output and does not modify shell startup files.

For Bash, add `eval "$(sfaa completion bash)"` to `~/.bashrc`. For Zsh, save the output as `_sfaa` in a directory on `$fpath`, then reload completion with `compinit`. For PowerShell, add `sfaa completion powershell | Out-String | Invoke-Expression` to your PowerShell profile.

## CLI

```bash
sfaa --version
sfaa list skills
sfaa list agents --category cybersecurity
sfaa search skills "binary analysis"
sfaa search agents "incident response"
sfaa show skill <skill-id>
sfaa show agent <agent-id>
sfaa related agent <agent-id> --limit 5
sfaa related skill <skill-id> --json
sfaa update
sfaa update --check
sfaa update --no-install
sfaa update --channel beta
sfaa doctor
sfaa doctor --json
sfaa completion bash
sfaa completion zsh
sfaa completion powershell
```

## Portable Markdown exports

The SDK includes explicit export helpers:

```python
from sfaa import SFAA, export_skill, export_agent, export_agent_context

catalog = SFAA()
export_skill(catalog, "binary-static-analysis", "./agent-context")
export_agent(catalog, "reverse-engineering-specialist", "./agent-context", include_skills=True)
export_agent_context(catalog, "reverse-engineering-specialist", "./agent-context")
```

The CLI offers the same operations through `sfaa export skill`, `sfaa export agent`, and `sfaa export context`. Output uses a portable Markdown directory layout; it does not install host-specific configuration or execute agent instructions. Existing files are not overwritten unless explicitly requested.

For GitHub Copilot, `sfaa export copilot-skill <skill-id> --output <repository-root>` writes a native `.github/skills/<id>/SKILL.md` project skill with the required name and description metadata. It omits tool pre-approvals. `sfaa export copilot-agent <agent-id> --output <repository-root>` writes `.github/agents/<id>.agent.md` with the composed required-skill context. The profile defaults to `target: github-copilot`; pass `target="vscode"` in Python or `--target vscode` in the CLI for VS Code's Local harness, which is deprecated and scheduled for removal in February 2027. Use the default `github-copilot` target for the current Copilot harness. Both targets set `tools: []`, disabling host tools by default. SFAA's abstract tool labels are not translated into Copilot aliases because those permission systems are not equivalent. Review the profile and deliberately configure any required host tools before use. The exporter rejects prompts over Copilot's documented 30,000-character limit. This verifies generated format and content, not runtime behavior in a Copilot host.

The legacy `skills-for-all` command remains available for repository validation and reporting: `validate`, `coverage`, `dependencies`, and `evaluation-pack`.

Core package support starts at Python 3.10. Optional integrations may have higher minimum Python versions. Host compatibility is documented separately from the SDK's Python compatibility.

## Optional MCP server

Install the optional MCP SDK and run the read-only server:

~~~bash
python -m pip install "sfaa[mcp]"
sfaa mcp serve
~~~

MCP SDK v2 requires Python 3.11 or newer. See the [MCP server guide](mcp.md) for tools, resources, prompts, host configuration templates, and transport security.
