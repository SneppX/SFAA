# SFAA Roadmap

SFAA develops through quality-gated increments. Catalog counts are descriptive snapshots, not acceptance criteria. Changes reach `main` through pull requests that pass CI (see `WORKFLOW.md`), and publication requires explicit maintainer authorization.

## Foundation already present

- [x] Canonical skill and agent Markdown formats.
- [x] Repository validator, taxonomy, templates, and schemas.
- [x] Dependency and evaluation reporting.
- [x] Deterministic evaluation-pack export with strict identifier, reference, and rubric validation.
- [x] Semantic-overlap audit.
- [x] Security, contribution, governance, and licensing policies.
- [x] Public Python SDK, offline catalog API, CLI, updater, exporters, and bundled catalog.
- [x] Read-only MCP server with tools, resources, and prompts.
- [x] MCP in-memory tests and real loopback Streamable HTTP integration tests.
- [x] HTTP Host/Origin rejection and request-body size-limit tests.
- [x] Static searchable website and verified GitHub Pages deployment.
- [x] Explicit manual-only publishing gate; pushes and tags do not publish automatically.
- [x] Remote MCP foundation: OAuth 2.1 authorization Worker and read-only MCP Worker (see `remote/README.md`).

## Current catalog snapshot (2026-12-06)

- 220 skill definitions across 21 skill categories.
- 220 specialist-agent definitions across 18 mapped agent families.
- 227 behavioral evaluation cases.
- All entries remain experimental. Evaluation links and case coverage are not equivalent to verified behavioral success.
- MCP protocol and local HTTP transport are tested; native AI-host import and model behavior remain uncertified.
- Current published package version remains 0.3.2. No new release version is selected by this roadmap.

## Workstream 1 — Core correctness and supply-chain security

- [ ] Add signed release metadata, artifact checksums, and provenance attestations.
- [ ] Verify updater artifact hashes and publisher identity before installation.
- [ ] Add dependency inventory, vulnerability checks, and license-policy automation.
- [ ] Add macOS coverage where practical and expand Windows/Linux integration tests.
- [ ] Add workflow syntax/security validation and least-privilege permission checks.
- [ ] Verify all exported paths, symlink behavior, and archive extraction boundaries.
- [ ] Keep catalog reports generated from canonical files rather than hand-maintained totals.

## Workstream 2 — Remote MCP service

- [x] Build a separate, stateless remote MCP edge service; keep the Python SDK and local CLI as the canonical local implementation.
- [x] Serve versioned catalog artifacts instead of reading GitHub files on every request.
- [x] Implement OAuth 2.1 authorization code flow with PKCE, per-client consent, and exact audience and `mcp:read` scope enforcement.
- [ ] Verify and document token expiration, revocation, and tenant isolation.
- [ ] Give each user a personal connection identity and endpoint configuration without sharing bearer credentials.
- [ ] Add rate limits, request budgets, abuse controls, audit events, and safe failure behavior.
- [x] Keep the first remote tool set read-only. Agent execution, writes, and external actions require separate explicit scopes and approval.
- [ ] Target free-tier hosting first, with quotas and spending protections documented; never promise unlimited free capacity.

## Workstream 3 — Accounts and web dashboard

- [ ] Add user signup/sign-in and secure account recovery.
- [ ] Add a dashboard for personal MCP connections, active clients, token revocation, and security events.
- [ ] Add private bookmarks, collections, and saved agent configurations.
- [ ] Keep personal data and private collections isolated from the public canonical catalog.
- [ ] Add account deletion and data export controls before storing durable personal data.

## Workstream 4 — AI-client compatibility

- [ ] Verify remote MCP connections with ChatGPT, Claude, OpenCode, and other clients that expose compatible MCP support.
- [ ] Investigate DeepSeek client support separately; do not claim consumer-chat support without direct evidence.
- [ ] Record host name, client version, date, auth method, supported capabilities, test results, and limitations.
- [ ] Maintain local STDIO integrations independently from remote Streamable HTTP support.

## Workstream 5 — CLI and SDK

- [ ] Add structured JSON output and stable exit-code contracts to every command.
- [x] Add deterministic, offline related-entry lookup to the SDK and CLI.
- [ ] Add catalog recommendations, collections, favorites, and offline cache management.
- [ ] Add shell completions for PowerShell, Bash, and Zsh.
- [ ] Add integration diagnostics for supported AI hosts and MCP transports.
- [ ] Version the catalog schema and support pinned catalog snapshots for reproducible workflows.

## Workstream 6 — Catalog expansion and quality engine

- [ ] Grow toward at least 1,000 useful skills and 1,000 specialist agents.
- [ ] Require unique task boundaries, explicit inputs/outputs, dependencies, safety boundaries, provenance, and evaluation cases.
- [ ] Detect exact duplicates, semantic overlap, circular dependencies, broken references, and unsupported compatibility claims.
- [ ] Track Draft, Structurally Validated, Human Reviewed, and Behaviorally Verified states separately.
- [ ] Run representative evaluations with pinned model/host/tool context; support bring-your-own-key evaluation without charging SFAA for inference.
- [ ] Publish only entries that meet the relevant quality gate; quantity targets never justify low-quality additions.

## Workstream 7 — Desktop application

- [ ] Build a lightweight cross-platform desktop dashboard for Windows, Linux, and macOS.
- [ ] Provide skill/agent search, details, dependency graphs, collections, exports, updates, and MCP connection setup.
- [ ] Reuse the canonical SDK and catalog formats rather than implementing a second catalog engine.
- [ ] Support offline catalog browsing and safe, verified updates.
- [ ] Keep local preferences and private collections separate from public catalog content.

## Workstream 8 — Release readiness

- [ ] Require no unresolved critical or high-severity security blockers.
- [ ] Verify clean installs, upgrades, rollback guidance, and offline operation.
- [ ] Verify all applicable CI workflows for the exact release commit.
- [ ] Verify website, documentation, account security, remote MCP authorization, and supported client compatibility.
- [ ] Publish only after the maintainer explicitly approves the exact version and destinations.

## Quality gates

- Keep entries experimental until representative evaluations and human review support promotion.
- Treat critical safety failures as blockers.
- Preserve provenance, licensing, attribution, and compatibility evidence.
- Prefer useful, independently actionable entries over catalog growth for its own sake.
- Run all relevant CI workflows successfully before every commit is promoted to `main`.
- Do not publish a package, image, tag, or GitHub Release without explicit maintainer approval.
- Do not add paid dependencies or infrastructure without explicit approval.

## Scope boundaries

SFAA is a catalog, context-composition SDK, and MCP distribution platform. It does not silently execute agent definitions, bypass host permissions, or provide model inference. The connected AI host remains responsible for reasoning, tool availability, and execution authorization.
