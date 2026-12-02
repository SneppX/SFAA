---
name: secure-memory-reclamation
description: Design concurrent lifetime safety with epochs, hazard pointers, reference counts, RCU, and memory ordering.
license: CC-BY-4.0
metadata:
  id: secure-memory-reclamation
  version: "1.1.0"
---

# Secure Memory Reclamation

## Purpose
Design concurrent lifetime safety with epochs, hazard pointers, reference counts, RCU, and memory ordering.

## Workflow
1. Define object ownership, reader/writer concurrency, reclamation trigger, allocator behavior, and progress guarantees.
2. Choose hazard pointers, epochs, RCU, or reference counting and state lifetime/quiescence invariants.
3. Write publication, acquisition, retirement, and free ordering; justify each atomic operation and memory order.
4. Analyze ABA, stalled readers, thread exit, nested read sections, reclamation backlog, and allocator reuse.
5. Build stress tests with randomized schedules and sanitizers; add deterministic use-after-free interleaving tests.
6. Measure throughput, tail latency, memory retention, and stalled-thread behavior; document progress/shutdown guarantees.

## Validation checklist
- Verify reclamation strategy and lifetime invariants.
- Verify publication/protection/retirement memory ordering.
- Verify ABA, stalled readers, thread exit, and allocator reuse.
- Verify stress tests and sanitizer-assisted validation.
- Verify throughput, retention, and progress guarantees.

## Guardrails
- Do not use sleeps as a safety proof or weaken memory ordering without a happens-before argument.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
