---
name: ipv6-transition-planning
description: Plan IPv6 addressing, routing, dual-stack, DNS, firewall parity, MTU, monitoring, and staged rollout.
license: CC-BY-4.0
metadata:
  id: ipv6-transition-planning
  version: "1.0.0"
---

# IPv6 Transition Planning

## Workflow
1. Define the system boundary, success criteria, workload, and constraints for ipv6 transition planning.
2. Inventory relevant components, interfaces, owners, versions, and trust boundaries.
3. Establish a reproducible baseline and collect evidence for Plan IPv6 addressing.
4. Model dependencies, state transitions, and failure modes around  routing.
5. Evaluate alternatives against explicit correctness, security, performance, and operability criteria.
6. Specify validation cases for  dual-stack, including negative and boundary conditions.
7. Test under representative load and failure conditions in an authorized, bounded environment.
8. Measure outcomes including tail behavior, recovery, and resource cost where applicable.
9. Document assumptions, limitations, residual risk, and rollback or recovery requirements.
10. Define ownership, monitoring, regression tests, and criteria for revisiting the design.

## Domain focus
Plan IPv6 addressing, routing, dual-stack, DNS, firewall parity, MTU, monitoring, and staged rollout.

## Guardrails
- Do not assume IPv4 policies cover IPv6 or enable global reachability without firewall review.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Output
A scope and assumptions record, domain-specific analysis, reproducible validation evidence, risk assessment, and actionable implementation or operational plan.
