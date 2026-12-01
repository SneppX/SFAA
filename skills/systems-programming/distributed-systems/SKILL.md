---
name: distributed-systems
description: Design distributed services around partial failure, consistency, idempotency, observability, and recovery.
license: CC-BY-4.0
metadata:
  id: distributed-systems
  version: "1.0.0"
---

# Distributed Systems Engineering

## Workflow
1. Map nodes, network boundaries, state ownership, and failure domains.
2. State consistency and availability requirements explicitly.
3. Design idempotent operations, bounded retries, deadlines, and deduplication.
4. Define leader, quorum, partition, and recovery behavior where applicable.
5. Use durable state transitions and explicit versioning.
6. Add tracing, metrics, structured logs, and correlation identifiers.
7. Test partitions, duplicate delivery, clock skew, and node restarts.

## Rules
Assume networks fail and messages may be delayed, duplicated, or reordered. Never assume exactly-once delivery without a defined protocol.
