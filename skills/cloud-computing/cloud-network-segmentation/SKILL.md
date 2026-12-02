---
name: cloud-network-segmentation
description: Design cloud network boundaries and traffic policies using least privilege, explicit trust zones, and observable connectivity.
license: CC-BY-4.0
metadata:
  id: cloud-network-segmentation
  version: "1.0.0"
---

# Cloud Network Segmentation

## Workflow
1. Inventory workloads, identities, data sensitivity, ingress, egress, and trust relationships.
2. Define zones for public edge, application, data, management, and shared services.
3. Specify allowed flows by source, destination, protocol, port, identity, and purpose.
4. Prefer identity-aware controls and private service connectivity where supported.
5. Restrict egress and administrative access; avoid broad wildcard rules.
6. Model DNS, routing, NAT, load balancers, and cross-account connectivity.
7. Test allowed and denied flows, failover, and policy drift.
8. Log policy decisions with privacy and retention controls.
9. Review exceptions and remove temporary access after expiry.

## Guardrails
- Do not expose management interfaces directly to the public internet.
- Avoid treating network location as the sole identity control.
- Never apply broad deny or allow rules without impact analysis.

## Output
Provide trust-zone diagram, flow matrix, policy rules, exception register, tests, and monitoring plan.
