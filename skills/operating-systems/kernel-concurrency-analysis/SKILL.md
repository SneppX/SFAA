---
name: kernel-concurrency-analysis
description: Analyze concurrent kernel and low-level systems code for races, lock ordering, memory ordering, lifetime hazards, and progress failures.
license: CC-BY-4.0
metadata:
  id: kernel-concurrency-analysis
  version: "1.0.0"
---

# Kernel Concurrency Analysis

## Workflow
1. Identify execution contexts: process, interrupt, softirq, workqueue, timer, bottom half, and teardown paths.
2. Enumerate shared state, ownership, lifetime, and every reader/writer.
3. Map synchronization primitives and context restrictions; verify whether sleeping is permitted.
4. Build lock-order graphs and inspect nested acquisition, callbacks, and error unwinding for cycles.
5. Analyze publication and observation using the platform memory model; do not infer ordering from source appearance.
6. Check object lifetime across asynchronous callbacks, cancellation, hot-unplug, and teardown.
7. Inspect starvation, priority inversion, deadlock, livelock, and unbounded retry.
8. Propose the smallest synchronization change and tests for relevant interleavings.

## Verification
Use available static analysis, lockdep, race detectors, sanitizers, stress tests, and fault injection. Explain coverage gaps. Test on disposable systems or dedicated hardware.

## Safety
Do not load experimental kernel code on critical production systems without explicit authorization, recovery access, and rollback planning.

## Output
Provide shared-state map, lock-order findings, lifetime analysis, suspected interleavings, evidence, proposed fix, and verification matrix.
