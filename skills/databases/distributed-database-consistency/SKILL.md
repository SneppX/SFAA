---
name: distributed-database-consistency
description: Evaluate consistency models, replication, quorum behavior, failover, and application correctness in distributed databases.
license: CC-BY-4.0
metadata:
  id: distributed-database-consistency
  version: "1.0.0"
---

# Distributed Database Consistency

## Workflow
1. Define read/write semantics, durability needs, topology, failure domains, and application invariants.
2. Identify replication mode, leader election, quorum rules, conflict handling, and transaction boundaries.
3. Map consistency guarantees to each operation and user-visible workflow.
4. Analyze partitions, stale reads, duplicate delivery, clock skew, retries, and failover.
5. Verify idempotency and uniqueness under concurrent and retried operations.
6. Design fault-injection tests for node loss, network partition, delayed replication, and recovery.
7. Measure consistency lag, availability, throughput, and tail latency.
8. Document operational recovery and data reconciliation.
9. Align application expectations with actual database guarantees.

## Guardrails
- Do not describe eventual consistency as strong consistency.
- Do not assume quorum reads guarantee application-level invariants.
- Avoid unsafe manual failover or split-brain recovery.

## Output
Provide consistency model, topology, invariants, failure matrix, test evidence, and operational runbook.
