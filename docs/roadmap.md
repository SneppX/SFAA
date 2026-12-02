# Roadmap

## Stage 1 — Repository foundation
- [x] Define canonical skill and agent formats.
- [x] Add contribution, governance, security, and licensing policies.
- [x] Add schemas, templates, catalog taxonomy, validator, and automated tests.
- [x] Extend validator edge-case coverage and document reproducible local installation.

## Stage 2 — Quality-first catalog
- [x] Establish and expand the specialist catalog across engineering domains.
- [x] Add deterministic semantic-overlap audit tooling and manual review records.
- [x] Add dependency-graph reporting for agent links and behavioral-evaluation coverage.
- [x] Add cybersecurity and reverse-engineering as dedicated catalog categories.
- [ ] Expand representative behavioral evaluations and human review before promoting entries to stable.
- [ ] Expand toward 200 skills and 200 agents only when distinct workflows and evaluation cases justify additions.

## Stage 3 — Python distribution and developer experience
- [x] Introduce the public sfaa Python namespace and CLI entry point.
- [x] Add deterministic local catalog search, retrieval, and typed entry models.
- [x] Preserve the legacy skills-for-all command and validator package.
- [x] Add wheel and source-distribution catalog bundling.
- [x] Add distribution verification for bundled content and licenses.
- [x] Add the initial update-manager command and safety checks.
- [ ] Verify PyPI project-name availability and publish only after explicit release authorization.
- [ ] Complete MCP server implementation and protocol-level tests.

## Stage 4 — Website and integrations
- [x] Add a static, responsive website source with searchable catalog UI.
- [x] Generate website search data from the canonical repository catalog.
- [x] Add website metadata, sitemap, robots policy, and 404 page.
- [ ] Enable GitHub Pages and deploy after repository Pages settings are configured.
- [ ] Add host-specific exporters backed by import and behavior tests.
- [ ] Add MCP configuration examples for supported clients.

## Stage 5 — Release readiness
- [ ] Complete SDK, CLI, packaging, and offline installation tests on supported Python versions.
- [ ] Implement and test MCP tools, resources, prompts, and supported transports.
- [ ] Expand behavioral evaluation coverage for security and reverse-engineering entries.
- [ ] Complete security, dependency, license, and provenance audits.
- [ ] Verify release artifacts, hashes, metadata, and provenance.
- [ ] Publish 0.1.0 only after every release gate passes and publication is explicitly authorized.

## Quality gates
- Keep new entries experimental until representative evaluations and human review support promotion.
- Treat critical safety failures as blockers.
- Preserve provenance, licensing, attribution, and compatibility evidence.
- Prefer useful, independently actionable entries over catalog growth for its own sake.
- Keep coverage reports and generated indexes synchronized with the actual repository inventory.
- Every commit intended for the default branch must have all relevant CI workflows green first.

Milestones are conditional on quality and maintainer capacity, not calendar promises.
