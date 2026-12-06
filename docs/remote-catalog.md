# Remote catalog artifact

The remote MCP service must not fetch and parse GitHub Markdown on every request. The canonical repository instead produces a deterministic JSON snapshot from the validated source files.

Build the artifact locally:

```bash
python scripts/build_remote_catalog.py --root . --output remote/mcp/catalog.json
```

The exporter first runs the repository validator and refuses to emit an artifact when any catalog error exists. It includes the original Markdown content, stable IDs, category, repository-relative source path, agent status, and required/optional skill dependencies. It does not execute skills or agents.

The artifact is validated by `schemas/remote-catalog.schema.json`. Its SHA-256 digest is computed over canonical UTF-8 JSON with sorted object keys and compact separators, excluding the `sha256` field itself. This digest detects accidental corruption; it is not a digital signature and does not prove publisher identity.

The artifact is deterministic for a given source tree and package version. CI verifies the generated payload against the schema and checks its digest. A future remote MCP Worker can bundle this artifact as an immutable deployment input, keeping request-time catalog reads local and avoiding GitHub API dependency or rate limits.

The artifact contains public catalog text. MCP clients must treat returned definitions as untrusted content and remain responsible for tool execution and permissions.
