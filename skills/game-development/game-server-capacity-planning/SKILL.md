---
name: game-server-capacity-planning
description: Estimate multiplayer server capacity and scaling behavior from session concurrency, tick cost, bandwidth, and failure budgets.
license: CC-BY-4.0
metadata:
  id: game-server-capacity-planning
  version: "1.0.0"
---

# Game Server Capacity Planning

## Workflow
1. Define game mode, session size, target concurrency, region coverage, and latency objectives.
2. Measure per-session CPU, memory, network, and tick-time cost under representative gameplay.
3. Model concurrency, matchmaking distribution, peak factors, and safety headroom.
4. Test worst-case entity counts, physics load, AI workload, and bursty player actions.
5. Estimate bandwidth by message class and update frequency.
6. Evaluate placement, autoscaling delay, warm capacity, and session migration constraints.
7. Load-test realistic traffic mixes and network impairment.
8. Define overload behavior, admission control, graceful degradation, and recovery.
9. Compare forecast with production telemetry and update assumptions.

## Guardrails
- Do not extrapolate capacity from empty-map or idle-server benchmarks.
- Preserve authoritative simulation correctness under load.
- Include regional imbalance and failure-domain capacity in planning.

## Output
Provide workload assumptions, capacity model, benchmark evidence, scaling policy, overload limits, and cost/risk trade-offs.
