---
name: performance-profiling
description: Profile software performance with representative workloads, repeatable measurements, and evidence-driven optimization.
license: CC-BY-4.0
metadata:
  id: performance-profiling
  version: "1.0.0"
---

# Performance Profiling

## Workflow
1. Define the user-visible latency, throughput, memory, or resource objective.
2. Select representative workloads and record hardware, software, and environment.
3. Establish a baseline with repeated measurements and variance.
4. Use profilers to identify hot paths, allocation pressure, contention, and I/O waits.
5. Form a measurable hypothesis before changing code.
6. Optimize the highest-impact bottleneck with the smallest change.
7. Re-run the same workload and compare distributions, not isolated best runs.
8. Check correctness, tail latency, memory, and regressions.

## Rules
Do not optimize based on intuition alone. Avoid microbenchmarks that do not represent production behavior. Report methodology and uncertainty.
