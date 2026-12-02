# Roadmap

## Stage 1 — Foundation
- [x] Define canonical skill and agent formats.
- [x] Add contribution, governance, security, and licensing policies.
- [x] Add schemas, templates, catalog taxonomy, validator, and automated tests.
- [x] Extend validator edge-case coverage and document reproducible local installation.

## Stage 2 — Quality-first starter library
- [x] Establish the initial 100-skill and 100-agent baseline across the repository's technical categories.
- [x] Expand to 110 skills and 110 agents with ten additional task-focused pairs and ten new evaluation cases.
- [x] Expand to 120 skills and 120 agents with ten distinct task-focused pairs and ten new evaluation cases.
- [x] Add starter coverage for systems, compiler, AI, cybersecurity, database, infrastructure, web, mobile, and game development.
- [ ] Evaluate representative tasks and promote only reviewed entries to stable.
- [x] Add a structured host/model evaluation result schema and conservative human-review scorer; keep promotion manual.
- [x] Add automated skill-category and agent-family coverage reporting against long-term targets.

## Stage 3 — Scale responsibly
- [x] Complete the 100/100, 110/110, 120/120, and 150/150 catalog milestones.
- [x] Expand the catalog to the current 161 skills and 164 agents.
- [x] Add deterministic semantic-overlap audit tooling; review candidates manually before promotion.
- [x] Review high-scoring skill and agent overlap candidates and document distinct task boundaries.
- [x] Add dependency-graph reporting for agent links and behavioral-evaluation coverage.
- [ ] Expand representative behavioral evaluation coverage beyond the current snapshot: 114/161 skills (70.8%) and 97/164 agents (59.1%) are referenced by task cases.
- [ ] Expand toward 200 skills and 200 agents only when distinct workflows, specialist agents, and useful evaluation cases justify the additions.
- [ ] Expand toward 250, then 500, then 1,000+ skills and 1,000+ agents.

## Stage 4 — Ecosystem
- [ ] Add platform adapters backed by import and behavior tests.
- [ ] Add versioned skill dependency resolution and an installer CLI.
- [ ] Consider a searchable website only after the repository and catalog are established.

## Quality gates
- Keep new entries experimental until representative evaluations and human review support promotion.
- Treat critical safety failures as blockers.
- Preserve provenance, licensing, attribution, and compatibility evidence for every external contribution or platform claim.
- Prefer useful, independently actionable entries over catalog growth for its own sake.
- Keep coverage reports and generated indexes synchronized with the actual repository inventory.

Milestones are conditional on quality and maintainer capacity, not calendar promises.
