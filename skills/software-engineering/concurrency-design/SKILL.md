---
name: concurrency-design
description: Design concurrent software with explicit ownership, synchronization, cancellation, and failure semantics.
license: CC-BY-4.0
metadata:
  id: concurrency-design
  version: "1.0.0"
---

# Concurrency Design

## Workflow
1. Identify shared state, task lifetimes, ordering requirements, and cancellation behavior.
2. Prefer message passing or immutable data where practical.
3. Define synchronization invariants and lock ownership before implementation.
4. Avoid holding locks across blocking I/O or unknown callbacks.
5. Define bounded queues, backpressure, timeouts, and shutdown behavior.
6. Analyze deadlock, starvation, races, and partial completion.
7. Test adversarial scheduling and use race detectors where available.

## Quality bar
Every shared mutable state has a clear synchronization strategy. Concurrency must not be used to hide slow sequential work.
