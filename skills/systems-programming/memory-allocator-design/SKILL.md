---
name: memory-allocator-design
description: Design and evaluate memory allocators for fragmentation, concurrency, alignment, locality, and predictable failure behavior.
license: CC-BY-4.0
metadata:
  id: memory-allocator-design
  version: "1.0.0"
---

# Memory Allocator Design

## Workflow
1. Define allocation sizes, lifetimes, concurrency, latency goals, memory limits, and target platforms.
2. Select allocation strategies such as arenas, pools, slabs, segregated free lists, or general-purpose heaps.
3. Specify alignment, metadata layout, ownership, and thread-safety invariants.
4. Analyze fragmentation, locality, false sharing, and cache behavior.
5. Define behavior for exhaustion, overflow, invalid frees, and allocator corruption.
6. Build stress tests with realistic allocation distributions and adversarial patterns.
7. Measure throughput, tail latency, peak resident memory, and fragmentation.
8. Use sanitizers, fuzzing, and invariant checks during development.
9. Document trade-offs and integration constraints.

## Guardrails
- Never assume allocator performance from a single microbenchmark.
- Avoid unchecked size arithmetic and unsafe metadata access.
- Do not silently return overlapping or insufficiently aligned regions.

## Output
Provide design, invariants, failure semantics, benchmark methodology, measured trade-offs, and verification evidence.
