---
name: schema-migrations
description: Plan database schema migrations that preserve data integrity, compatibility, and rollback capability.
license: CC-BY-4.0
metadata:
  id: schema-migrations
  version: "1.0.0"
---

# Database Schema Migrations

1. Inspect current schema, application versions, data volume, and constraints.
2. Classify the change as additive, backfill, cutover, or destructive.
3. Prefer expand-migrate-contract for rolling deployments.
4. Make backfills restartable, bounded, observable, and idempotent.
5. Define lock impact, duration, replication effects, and rollback limits.
6. Test migration and rollback on production-like data.
7. Coordinate application compatibility across deployment stages.
8. Verify row counts, constraints, and application behavior after cutover.

Never run destructive production migrations without explicit approval, tested backups, and a recovery plan.
