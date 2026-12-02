# SFAA Roadmap

SFAA develops in quality-gated releases. Catalog counts are descriptive snapshots, not acceptance criteria.

## Foundation already present

- [x] Canonical skill and agent Markdown formats.
- [x] Repository validator, taxonomy, templates, and schemas.
- [x] Dependency and evaluation reporting.
- [x] Semantic-overlap audit.
- [x] Security, contribution, governance, and licensing policies.

## 0.1.x platform foundation

- [x] Introduce the public `sfaa` Python package namespace and CLI entry point.
- [x] Add the initial offline-first catalog API and agent-context composition.
- [x] Add a package build hook for bundling canonical catalog data.
- [x] Add the first `sfaa update` implementation for pip-managed installations.
- [x] Add initial static website source and SEO foundations.
- [ ] Verify clean wheel and sdist contents, including all catalog resources.
- [ ] Add MCP server using the official SDK and protocol-level tests.
- [ ] Add native host exporters and evidence-based compatibility records.
- [ ] Expand cybersecurity, malware research, digital forensics, and reverse-engineering coverage.
- [ ] Add specialist agents with explicit skill dependencies and safe tool boundaries.
- [ ] Expand behavioral evaluations for every new skill and agent.
- [ ] Generate website catalog pages from canonical catalog data.
- [ ] Configure and verify free static website deployment.
- [ ] Add release metadata, artifact hashes, provenance, and update regression tests.
- [ ] Verify PyPI distribution name availability before any publication.

## Quality gates

- Keep entries experimental until representative evaluations and human review support promotion.
- Treat critical safety failures as blockers.
- Preserve provenance, licensing, attribution, and compatibility evidence.
- Prefer useful, independently actionable entries over catalog growth for its own sake.
- Run all relevant CI workflows successfully before every commit is promoted to the default branch.

## Later releases

Remote registries, collaboration, semantic search, cloud synchronization, autonomous agent execution, plugin marketplaces, and paid services are outside the initial platform foundation.
