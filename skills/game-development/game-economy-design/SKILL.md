---
name: game-economy-design
description: Model game currency, progression, reward sources, sinks, and player cohorts to maintain understandable and fair in-game economies.
license: CC-BY-4.0
metadata:
  id: game-economy-design
  version: "1.0.0"
---

# Game Economy Design

## Workflow
1. Define player goals, progression stages, currencies, items, and economic decisions.
2. Map every currency source, sink, conversion, cap, and time gate.
3. Estimate earn and spend rates by segment and progression stage using representative data or simulations.
4. Model stock accumulation, inflation, scarcity, reward pacing, and content demand.
5. Test new, returning, high-skill, low-engagement, and disconnected-player cases.
6. Simulate exploit loops, duplicate grants, trading abuse, bot behavior, and arbitrage.
7. Evaluate fairness and whether monetization pressure undermines informed player choice.
8. Run bounded playtests or offline simulations and compare predictions with observed cohorts.
9. Define telemetry, economy-health thresholds, rollback levers, and communication.
10. Reassess after content updates because new rewards and sinks change equilibrium.

## Guardrails
- Avoid deceptive scarcity, coercive spending loops, and targeting vulnerable players.
- Do not infer individual financial capacity or use sensitive traits for monetization.
- Separate simulation assumptions from measured player behavior.
- Protect player data and test exploits in isolated environments.

## Output
A source/sink ledger, progression model, cohort assumptions, simulation plan, fairness review, health metrics, and rollback options.
