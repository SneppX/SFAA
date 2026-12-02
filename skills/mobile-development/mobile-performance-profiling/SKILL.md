---
name: mobile-performance-profiling
description: Diagnose mobile startup, rendering, memory, network, thermal, and battery regressions with repeatable device-based profiling.
license: CC-BY-4.0
metadata:
  id: mobile-performance-profiling
  version: "1.0.0"
---

# Mobile Performance Profiling

## Workflow
1. Define user journeys and budgets for startup, frame pacing, memory, network, and battery.
2. Record build type, OS, device, refresh rate, thermal state, connectivity, and background conditions.
3. Establish repeatable baselines on representative low-, mid-, and high-tier devices.
4. Profile CPU, GPU, allocations, garbage collection, main-thread work, disk I/O, and network waits.
5. Separate app work from OS scheduling, rendering pipeline, and third-party SDK costs.
6. Reproduce regressions with traces and correlate them with code or configuration changes.
7. Optimize the dominant bottleneck first; avoid speculative micro-optimizations.
8. Re-run identical workloads and compare distributions, not only best-case measurements.
9. Test memory pressure, weak connectivity, thermal throttling, and long sessions.
10. Add stable performance budgets and document exceptions.

## Guardrails
- Do not benchmark only on flagship devices or debug builds.
- Do not collect private user content from device traces.
- Treat thermal and battery results as environment-sensitive.
- Never trade correctness, accessibility, or data integrity for small benchmark gains.

## Output
Reproducible traces, device metadata, bottleneck analysis, before/after distributions, and regression tests or budgets.
