---
name: game-performance
description: Profile and optimize game performance across frame time, memory, rendering, and simulation workloads.
license: CC-BY-4.0
metadata:
  id: game-performance
  version: "1.0.0"
---

# Game Performance Engineering

1. Define target hardware, frame budget, resolution, and gameplay workload.
2. Measure frame-time distributions, CPU/GPU utilization, memory, and loading.
3. Capture representative scenes and repeatable gameplay traces.
4. Profile rendering, draw calls, shaders, physics, animation, and allocations.
5. Optimize the dominant bottleneck and compare visual correctness.
6. Test worst-case scenes and long sessions for leaks or degradation.
7. Track performance budgets per platform and build configuration.

Do not infer performance from editor-only runs. Preserve gameplay behavior while optimizing.
