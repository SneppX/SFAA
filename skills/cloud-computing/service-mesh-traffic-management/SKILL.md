---
name: service-mesh-traffic-management
description: Design service-to-service routing, resilience, identity, and observability with explicit failure domains and rollout controls.
license: CC-BY-4.0
metadata:
  id: service-mesh-traffic-management
  version: "1.0.0"
---

# Service Mesh Traffic Management

## Workflow
1. Map workload identities and trust boundaries
2. define routing, retries, timeouts, circuit breakers, and traffic shifting
3. set retry budgets to prevent storms
4. scope authorization to authenticated workload identity
5. design mTLS issuance and rotation
6. validate locality and failover capacity
7. bound telemetry cardinality
8. test control-plane outage, certificate expiry, and sidecar overhead
9. roll out incrementally with health gates
10. document ownership between app and platform teams.

## Guardrails
- mTLS is not application authorization.
- Avoid unbounded retries and global fail-open policies.

## Output
A service graph, identity matrix, traffic policy, resilience budget, failure test plan, and staged rollout procedure.
