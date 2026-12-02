---
name: online-database-migration-design
description: Plan expand-contract schema changes, resumable backfills, compatibility, cutover, and rollback limits.
license: CC-BY-4.0
metadata:
  id: online-database-migration-design
  version: "1.1.0"
---

# Online Database Migration Design

## Purpose
Plan expand-contract schema changes, resumable backfills, compatibility, cutover, and rollback limits.

## Workflow
1. Inventory schema, data volume, write rate, indexes, constraints, app versions, and database lock/DDL behavior.
2. Design an expand phase adding backward-compatible structures and readers/writers that tolerate both representations.
3. Implement resumable, throttled backfills with stable key ranges, checkpoints, idempotency, rate limits, and progress metrics.
4. Validate dual-write/CDC correctness, reconciliation counts, null/duplicate constraints, and mixed-version compatibility.
5. Define cutover gates from lag, mismatch rate, error budget, query plans, and rollback feasibility; rehearse on production-like data.
6. Contract old schema only after consumers migrate and retention/restore constraints make reversal unnecessary.

## Validation checklist
- Verify expand-contract schema transitions.
- Verify resumable, throttled backfills and checkpoints.
- Verify dual-write, CDC, and reconciliation risks.
- Verify mixed application-version compatibility.
- Verify cutover gates and irreversible-step controls.

## Guardrails
- No destructive DDL, unbounded backfill, or irreversible cutover without approval and verified recovery.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
