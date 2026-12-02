---
name: ipv6-transition-planning
description: Plan IPv6 addressing, routing, dual-stack, DNS, firewall parity, MTU, monitoring, and staged rollout.
license: CC-BY-4.0
metadata:
  id: ipv6-transition-planning
  version: "1.1.0"
---

# IPv6 Transition Planning

## Purpose
Plan IPv6 addressing, routing, dual-stack, DNS, firewall parity, MTU, monitoring, and staged rollout.

## Workflow
1. Inventory hosts, applications, devices, cloud services, DNS, address management, and external IPv6 dependencies.
2. Design prefix allocation, subnet hierarchy, route advertisement, neighbor discovery, DHCPv6/SLAAC, and lifecycle.
3. Review dual-stack DNS AAAA, Happy Eyeballs, source selection, NAT assumptions, and literal-address handling.
4. Create IPv6-equivalent firewall, egress, identity, segmentation, DDoS, and logging policies; test default deny.
5. Validate MTU/PMTUD, ICMPv6, routing convergence, DNS, monitoring, and security tooling end to end.
6. Roll out by isolated segment with success gates, rollback, address inventory, and policy parity checks.

## Validation checklist
- Verify prefix allocation, routing, and address lifecycle.
- Verify dual-stack application and DNS behavior.
- Verify IPv6 firewall, egress, and segmentation parity.
- Verify ICMPv6, MTU/PMTUD, and convergence.
- Verify staged rollout, monitoring, and rollback.

## Guardrails
- Never assume IPv4 firewall, routing, or monitoring policies protect IPv6 paths.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
