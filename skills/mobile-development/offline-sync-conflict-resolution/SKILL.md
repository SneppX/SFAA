---
name: offline-sync-conflict-resolution
description: Design durable sync queues, idempotency, versioning, entity-specific conflicts, and recovery.
license: CC-BY-4.0
metadata:
  id: offline-sync-conflict-resolution
  version: "1.1.0"
---

# Offline Sync Conflict Resolution

## Purpose
Design durable sync queues, idempotency, versioning, entity-specific conflicts, and recovery.

## Workflow
1. Define entities, ownership, offline duration, concurrent editors, deletion semantics, and user-visible conflict expectations.
2. Create durable operation log with stable IDs, idempotency keys, dependency ordering, retry state, and schema version.
3. Use server-issued versions/ETags or causal metadata; do not treat device wall-clock timestamps as authoritative.
4. Define conflict policy per entity/field: server/client wins, merge, CRDT, or user resolution with explicit loss semantics.
5. Handle duplicate delivery, partial batches, auth expiry, schema migration, tombstones, and reconnect storms.
6. Test multi-device partitions, concurrent edits/deletes, retries, and recovery; expose unresolved conflicts.

## Validation checklist
- Verify durable outbox/inbox and idempotent operations.
- Verify server versioning and causal conflict detection.
- Verify entity-specific merge and tombstone semantics.
- Verify retry, partial sync, auth expiry, and migration.
- Verify multi-device conflict tests and user recovery.

## Guardrails
- Never silently overwrite meaningful edits or persist sensitive offline data without protection.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
