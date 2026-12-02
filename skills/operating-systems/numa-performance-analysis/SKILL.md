---
name: numa-performance-analysis
description: Diagnose memory locality, first-touch placement, CPU affinity, remote access, and multi-socket tail latency.
license: CC-BY-4.0
metadata:
  id: numa-performance-analysis
  version: "1.1.0"
---

# NUMA Performance Analysis

## Purpose
Diagnose memory locality, first-touch placement, CPU affinity, remote access, and multi-socket tail latency.

## Workflow
1. Record CPU topology, NUMA nodes, memory capacity, kernel, allocator, workload version, and p99 target.
2. Capture per-node CPU/memory placement, numa_maps, page migration, local/remote access counters, and scheduler activity.
3. Separate first-touch placement, thread migration, interleaving, allocator behavior, and remote-memory traffic as competing hypotheses.
4. Run controlled tests that pin workers and memory independently; compare local, remote, interleaved, and default placement.
5. Measure throughput, p50/p99 latency, remote-access ratio, migrations, bandwidth, and per-node imbalance across repeated runs.
6. Recommend affinity/allocation changes only when gains survive workload variation and capacity/failover analysis.

## Validation checklist
- Verify CPU topology and NUMA-node mapping.
- Verify first-touch and memory-policy analysis.
- Verify thread affinity and scheduler migration.
- Verify remote-memory and bandwidth profiling.
- Verify tail-latency and node-imbalance analysis.

## Guardrails
- Never infer locality from CPU utilization alone or change production affinity without approval.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
