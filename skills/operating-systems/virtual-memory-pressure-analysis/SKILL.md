---
name: virtual-memory-pressure-analysis
description: Diagnose page faults, reclaim, refaults, swap, PSI, working sets, and OOM behavior.
license: CC-BY-4.0
metadata:
  id: virtual-memory-pressure-analysis
  version: "1.1.0"
---

# Virtual Memory Pressure Analysis

## Purpose
Diagnose page faults, reclaim, refaults, swap, PSI, working sets, and OOM behavior.

## Workflow
1. Establish workload phases, cgroup limits, host memory, kernel, swap policy, and user-visible symptoms.
2. Collect memory.current/stat/events, PSI, vmstat, major/minor faults, refaults, reclaim, compaction, swap, and OOM counters.
3. Separate allocation growth, cache churn, reclaim stalls, fragmentation, swap thrashing, and cgroup pressure with correlated evidence.
4. Estimate working-set size and reclaim efficiency; correlate refaults and PSI with latency rather than RSS snapshots.
5. Reproduce pressure in a bounded cgroup/test host and vary one factor at a time: limit, concurrency, cache, and swap.
6. Recommend limits/workload changes with measured headroom, alert thresholds, and safe recovery.

## Validation checklist
- Verify PSI and cgroup event correlation.
- Verify page-fault, reclaim, refault, and swap diagnosis.
- Verify working-set and cache-thrashing analysis.
- Verify bounded memory-pressure reproduction.
- Verify headroom, alerting, and recovery criteria.

## Guardrails
- Do not induce uncontrolled OOM or treat RSS as complete memory accounting.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
