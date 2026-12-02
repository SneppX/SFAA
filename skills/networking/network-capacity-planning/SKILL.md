---
name: network-capacity-planning
description: Estimate network capacity and resilience from traffic distributions, concurrency, service objectives, queueing, and failure scenarios.
license: CC-BY-4.0
metadata:
  id: network-capacity-planning
  version: "1.0.0"
---

# Network Capacity Planning

## Workflow
1. Define service boundaries, traffic sources, critical paths, availability objectives, and growth assumptions.
2. Measure request and byte rates by window, direction, protocol, region, and workload class.
3. Distinguish averages from peaks, bursts, concurrency, retries, and correlated fan-out.
4. Map link speeds, oversubscription, routing paths, load balancers, queues, and dependency limits.
5. Estimate throughput and latency under normal, peak, and degraded conditions.
6. Model failure domains, failover capacity, maintenance headroom, and traffic concentration.
7. Include protocol overhead, encryption, retransmissions, connection churn, and safety margins.
8. Validate assumptions with controlled load tests in authorized isolated environments.
9. Define saturation signals, admission controls, backpressure, and alert thresholds.
10. Revisit the model after topology, traffic mix, or service objectives change.

## Guardrails
- Do not load-test third-party or production systems without explicit authorization.
- Do not size systems from average throughput alone.
- State uncertainty in growth forecasts and workload representativeness.
- Do not assume failover works without validating remaining capacity.

## Output
A traffic model, capacity estimates, bottleneck map, failure scenarios, headroom rationale, and monitoring plan.
