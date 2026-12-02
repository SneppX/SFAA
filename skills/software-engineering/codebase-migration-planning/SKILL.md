---
name: codebase-migration-planning
description: Plan large codebase migrations with dependency mapping, compatibility stages, reversible rollout, and measurable exit criteria.
license: CC-BY-4.0
metadata:
  id: codebase-migration-planning
  version: "1.0.0"
---

# Codebase Migration Planning

## Workflow
1. Define the migration objective, scope, consumers, constraints, and success criteria.
2. Inventory modules, APIs, data formats, dependencies, ownership, and runtime versions.
3. Build a dependency graph and identify high-coupling boundaries and critical paths.
4. Choose a migration strategy: big-bang, strangler, parallel-run, adapter, or staged replacement.
5. Define compatibility windows, data conversion rules, and rollback boundaries.
6. Migrate one bounded slice at a time with automated parity and regression checks.
7. Instrument old and new paths to compare correctness, latency, and failure rates.
8. Remove legacy paths only after consumers and recovery procedures are verified.
9. Record decisions, known incompatibilities, and residual migration debt.

## Guardrails
- Do not combine unrelated refactors with a high-risk migration.
- Never destroy source data before verified backups and reconciliation.
- Do not declare completion while unknown consumers remain.

## Output
Provide inventory, dependency map, phased plan, compatibility matrix, validation gates, rollback, and retirement criteria.
