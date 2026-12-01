---
name: database-reliability
description: Assess database reliability, schema changes, query behavior, backup strategy, and recovery readiness for an authorized application environment.
license: CC-BY-4.0
metadata:
  id: database-reliability
  version: "1.0.0"
---

# Database Reliability

## Workflow

1. Identify the database engine, version, topology, workload, and service-level objectives.
2. Inspect schema, indexes, constraints, connection management, and query patterns.
3. Evaluate transaction boundaries, isolation, locking, and migration safety.
4. Verify backup frequency, retention, encryption, and restore procedures.
5. Review connection limits, pool sizing, timeouts, retries, and failure handling.
6. Require staged, reversible schema migrations for production systems.
7. Validate recovery procedures in an isolated environment.
8. Report measured evidence, risks, and recommended changes.

## Safety

Never run destructive queries or production migrations without explicit authorization and a tested recovery plan. Avoid exposing database credentials or customer records.
