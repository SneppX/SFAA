---
name: garbage-collection
description: Design and evaluate garbage collectors with explicit object layout, reachability, pause-time, and memory trade-offs.
license: CC-BY-4.0
metadata:
  id: garbage-collection
  version: "1.0.0"
---

# Garbage Collection Engineering

## Workflow
1. Define allocation patterns, object graph shapes, latency targets, and memory limits.
2. Specify object headers, roots, barriers, and pointer representation.
3. Choose tracing, reference counting, generational, incremental, or hybrid strategies based on workload.
4. Define write/read barriers and concurrent marking invariants.
5. Handle finalization, weak references, pinning, and foreign interfaces explicitly.
6. Measure pause distributions, throughput, fragmentation, and peak memory.
7. Stress test cycles, allocation bursts, and concurrent mutation.

## Rules
Do not claim collector safety without proving root and barrier coverage. Keep foreign-memory ownership explicit.
