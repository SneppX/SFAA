---
name: database-replication-lag-analysis
description: Decompose replication delay and assess consistency, catch-up capacity, stale reads, and promotion safety.
license: CC-BY-4.0
metadata:
  id: database-replication-lag-analysis
  version: "1.1.0"
---

# Database Replication Lag Analysis

## Purpose
Decompose replication delay and assess consistency, catch-up capacity, stale reads, and promotion safety.

## Workflow
1. Map topology, sync/async mode, log format, commit path, replica roles, read routing, and consistency promises.
2. Measure lag using native log positions/timestamps and queue depth; distinguish transport, apply, lock, and storage bottlenecks.
3. Correlate lag with write rate, transaction size, long transactions, replica CPU/I/O, network loss, and apply throughput.
4. Estimate catch-up time from backlog and sustainable apply rate, including continuing writes and bursts.
5. Define stale-read bounds and route consistency-sensitive reads to an appropriate source or wait-for-position mechanism.
6. Specify promotion gates using acknowledged-write guarantees, log-position comparison, fencing, routing, and reconciliation.

## Validation checklist
- Verify replication topology and consistency semantics.
- Verify transport, queue, apply, lock, and storage lag.
- Verify catch-up capacity under continuing writes.
- Verify stale-read bounds and routing policy.
- Verify promotion, fencing, and data-loss gates.

## Guardrails
- Never promote a lagging replica without explicit data-loss analysis and authorization.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
