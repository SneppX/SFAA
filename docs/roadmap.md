# SFAA Roadmap

SFAA develops in quality-gated releases. Catalog counts are descriptive snapshots, not acceptance criteria.

## Foundation already present

- [x] Canonical skill and agent Markdown formats.
- [x] Repository validator, taxonomy, templates, and schemas.
- [x] Dependency and evaluation reporting.
- [x] Deterministic evaluation-pack export with strict identifier, reference, and rubric validation.
- [x] Semantic-overlap audit.
- [x] Security, contribution, governance, and licensing policies.

## 0.1.x platform foundation

- [x] Introduce the public `sfaa` Python package namespace and CLI entry point.
- [x] Add the initial offline-first catalog API and agent-context composition.
- [x] Add a package build hook for bundling canonical catalog data.
- [x] Add the first `sfaa update` implementation for pip-managed installations.
- [x] Add initial static website source and SEO foundations.
- [x] Verify clean wheel and sdist contents, including all catalog resources, on Python 3.10, 3.12, and 3.13.
- [x] Add the read-only MCP server using the official SDK, with tool, resource, prompt, and security-boundary tests.
- [x] Add explicit portable Markdown export for skills, agents, and composed agent context, with overwrite and symlink protections.
- [x] Add GitHub Copilot custom-agent and Agent Skills format exporters with evidence-based compatibility records; real-host import and behavior certification remains open.
- [x] Add an initial focused expansion of cybersecurity and reverse-engineering skills; deeper malware research and digital-forensics coverage remains ongoing.
- [x] Add the initial specialist agents with explicit skill dependencies and safe tool boundaries.
- [x] Add representative behavioral evaluation cases for the initial expansion; executing cases across hosts and models remains outstanding.
- [x] Generate the searchable website catalog index from canonical catalog data.
- [ ] Configure and verify free static website deployment.
- [ ] Add release artifact hashes, provenance, and signed update verification; initial update regression tests are present.
- [ ] Verify PyPI distribution name availability before any publication.

## Current catalog snapshot (2026-12-04)

- 220 skill definitions and 220 specialist-agent definitions.
- 227 behavioral evaluation cases.
- Quality engineering, documentation, cloud infrastructure, business research, web security, AI/ML, compiler, and data observability coverage received a focused expansion; all entries remain experimental.
- Package, MCP, and website source exist; wheel/sdist and offline catalog checks pass in CI.
- The evaluation harness validates human-reviewed result manifests and deterministic prompt packs; no model-host behavioral runs have been recorded as verified evidence yet.
- MCP protocol behavior is tested with the official SDK client. Host configuration examples exist, but native host import and runtime behavior are not certified.
- Public website deployment remains unverified.

## Quality gates

- Keep entries experimental until representative evaluations and human review support promotion.
- Treat critical safety failures as blockers.
- Preserve provenance, licensing, attribution, and compatibility evidence.
- Prefer useful, independently actionable entries over catalog growth for its own sake.
- Run all relevant CI workflows successfully before every commit is promoted to the default branch.

## Later releases

Remote registries, collaboration, semantic search, cloud synchronization, autonomous agent execution, plugin marketplaces, and paid services are outside the initial platform foundation.
