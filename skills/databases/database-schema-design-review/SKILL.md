---
name: database-schema-design-review
description: Review relational and document data models for integrity, query patterns, migration safety, and long-term maintainability.
license: CC-BY-4.0
metadata:
  id: database-schema-design-review
  version: "1.0.0"
---

# Database Schema Design Review

## Workflow
1. Identify entities, ownership, lifecycle, access patterns, consistency needs, and data retention.
2. Define keys, uniqueness, nullability, constraints, and relationship cardinality.
3. Evaluate normalization or denormalization against concrete read/write patterns.
4. Review indexes for selectivity, write amplification, storage, and query plans.
5. Check tenant isolation, authorization boundaries, and sensitive-data classification.
6. Design forward and backward-compatible migrations with backfill and rollback strategy.
7. Consider growth, partitioning, archival, and hot-key behavior.
8. Add constraints and tests that preserve invariants under concurrency.
9. Document decisions and known trade-offs.

## Guardrails
- Do not rely solely on application validation for critical integrity rules.
- Avoid premature denormalization without workload evidence.
- Do not perform destructive migrations without verified backups and recovery procedures.

## Output
Provide entity model, constraints, index rationale, access-pattern analysis, migration plan, and residual risks.
