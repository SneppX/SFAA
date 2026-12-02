---
name: api-rate-limiting-design
description: Design fair API quotas, concurrency limits, burst controls, and overload responses without tenant-isolation flaws.
license: CC-BY-4.0
metadata:
  id: api-rate-limiting-design
  version: "1.0.0"
---

# API Rate Limiting Design

## Workflow
1. Define protected resources and objectives
2. identify authenticated quota dimensions
3. select token bucket or sliding window based on fairness and burst needs
4. define distributed counter and storage failure semantics
5. separate rate, concurrency, payload, and cost budgets
6. return safe retry metadata
7. prevent retry amplification
8. test spoofed identity, shared NAT, races, and fail-open behavior
9. load-test only authorized isolated systems
10. define overrides and rollout thresholds.

## Guardrails
- Never trust client-controlled identifiers as the authorization boundary.
- Do not expose another tenant's quota state.

## Output
A quota model, identity dimensions, algorithm rationale, failure policy, response contract, adversarial tests, and rollout plan.
