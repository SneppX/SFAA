# Changelog

## 0.3.2 — 2026-12-04

This release improves the self-update experience and adds local installation diagnostics.

### Added

- Added `sfaa doctor` to report the installed version, Python interpreter, installation path, package manager, environment type, and self-update support.
- Added explicit installed/latest version reporting to `sfaa update`.
- Added five-minute timeout handling and wheel-only self-updates to reduce install hangs and avoid source-build execution.
- Added support for writable system-wide pip/uv installations while refusing externally managed and read-only environments.
- Expanded updater, diagnostics, and installed-console-script regression coverage.

## 0.3.1 — 2026-12-04

This maintenance release repairs and expands the installed SFAA command-line interface and strengthens cross-platform release verification.

### Fixed

- Standardized command error handling so invalid catalog entries and export failures return concise diagnostics instead of uncaught tracebacks.
- Validate MCP transport, host, and port before initializing the optional server, ensuring unsafe HTTP bind requests are rejected immediately.

### Added

- Added `categories` and `stats` commands for catalog discovery and diagnostics.
- Added JSON output for list, search, show, categories, and stats commands.
- Added bounded `list --limit` support and expanded command-level regression coverage.
- Added offline installed-wheel command smoke tests and Windows/macOS CLI validation.

## 0.3.0 — 2026-12-04

This release packages the validated SFAA repository state as a versioned Python distribution, OCI image, and GitHub Release.

### Included

- Offline-first Python SDK and CLI with bundled catalog data.
- 220 skill definitions and 220 specialist agent definitions across 21 categories.
- Read-only MCP server as an optional extra.
- Portable Markdown and GitHub Copilot skill/agent exporters.
- Conservative package-manager-aware updater with repository identity validation.
- Python 3.10, 3.12, and 3.13 quality matrix, distribution verification, and container build checks.
- Coordinated PyPI, GHCR, and GitHub Releases publishing pipeline.

### Compatibility

- Core SDK and CLI: Python 3.10 or newer.
- Optional MCP integration: Python 3.11 or newer.
- Container: OCI-compatible runtimes.
