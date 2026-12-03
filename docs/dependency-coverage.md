# Skill-Agent and Evaluation Coverage

The dependency report checks whether each skill is referenced by at least one agent and whether each skill and agent appears in at least one representative evaluation case.

Run:

```sh
python -m skills_for_all dependencies --root .
```

The current catalog snapshot (2026-12-03) contains 194 skills, 183 agents, and 190 evaluation cases. The latest verified CI report shows 194/194 skills linked to agents (100%), 194/194 skills covered by evaluation cases (100%), and 183/183 agents covered by evaluation cases (100%). These are definition/linkage coverage figures, not behavioral pass rates; host/model execution and human-reviewed result manifests are still required before any status promotion. The report includes required and optional agent-to-skill links, skill-to-case links, agent-to-case links, and explicit ID lists for uncovered entries. It is an advisory coverage signal, not a behavioral pass rate or an automatic promotion gate. Every entry now has at least one case definition, but host/model execution and human-reviewed result manifests are still required before any status promotion.

## Interpretation

- **Unlinked skill:** no agent currently declares the skill as required or optional. Decide whether it needs a dedicated agent, should be added as an optional dependency, or is intentionally a standalone resource.
- **Skill without an evaluation case:** no current case references the skill. Add a representative task when it is important enough to justify behavioral evaluation.
- **Agent without an evaluation case:** no current case exercises that agent. Add a case that tests its role boundaries, tool policy, and output contract.

A skill may legitimately have multiple agent consumers, and a single evaluation case may cover multiple related entries. Do not force one-to-one mappings or create shallow cases merely to increase percentages.

CI prints the report on Python 3.10, 3.12, and 3.13. A repository-level regression test now fails if any skill lacks an agent link or evaluation case, or any agent lacks an evaluation case. These gates enforce catalog linkage and case-definition coverage—not behavioral pass rates.
