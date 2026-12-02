---
name: kernel-scheduler-analysis
description: Analyze kernel scheduling latency, fairness, throughput, preemption, and contention using workload-aware measurements.
license: CC-BY-4.0
metadata:
  id: kernel-scheduler-analysis
  version: "1.0.0"
---

# Kernel Scheduler Analysis

## Workflow
1. Define goals: throughput, tail latency, fairness, responsiveness, or deadline behavior.
2. Record kernel version, configuration, CPU topology, NUMA layout, affinity, power policy, and workload mix.
3. Measure runnable queue depth, context switches, migrations, utilization, wakeup latency, and scheduling delay.
4. Separate scheduler overhead from lock contention, interrupts, memory pressure, I/O waits, and application blocking.
5. Compare per-CPU and per-task behavior to detect imbalance, starvation, and migration costs.
6. Use tracing and profiling with bounded overhead; document instrumentation effects.
7. Reproduce under controlled contention, oversubscription, and mixed-priority workloads.
8. Evaluate affinity, priority, preemption, and configuration changes one at a time.
9. Verify fairness and tail latency as well as aggregate throughput.
10. Preserve reproducible workloads and regression thresholds.

## Guardrails
- Do not change scheduler policy on production systems without authorization.
- Do not infer real-time guarantees from low average latency.
- Account for measurement overhead and hardware-specific behavior.
- Keep tests bounded and avoid starving unrelated services.

## Output
Environment details, trace evidence, latency distributions, fairness analysis, bottleneck hypotheses, and regression tests.
