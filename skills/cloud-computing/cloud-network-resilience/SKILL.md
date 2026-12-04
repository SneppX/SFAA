---
name: cloud-network-resilience
description: Assess cloud network failure domains, routing convergence, DNS dependencies, private connectivity, and recovery behavior under partial outages.
license: CC-BY-4.0
metadata:
  id: cloud-network-resilience
  version: "1.0.0"
---

# Cloud Network Resilience

## Workflow

1. Inventory VPC/VNet topology, routes, gateways, DNS, firewalls, and private links.
2. Map control-plane and data-plane dependencies across zones and regions.
3. Define reachability objectives and failure scenarios for each critical path.
4. Validate route propagation, failover timers, health checks, and asymmetric routing behavior.
5. Test DNS resolver failure, endpoint exhaustion, and private-link degradation in isolation.
6. Measure recovery time and packet loss from representative vantage points.
7. Document rollback, operator actions, and residual single points of failure.

## Failure modes and controls

- Never change shared production routes or firewall rules without an approved change window.
- Do not claim regional resilience when shared identity, DNS, or control planes remain single-region.

## Deliverables

- Topology and failure-domain map
- Reachability and failover test evidence
- Remediation and recovery runbook

## Quality gate

The work is complete only when assumptions, scope, evidence, and limitations are explicit and another reviewer can reproduce the key conclusions.
