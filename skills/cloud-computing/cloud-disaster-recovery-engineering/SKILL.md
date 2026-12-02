---
name: cloud-disaster-recovery-engineering
description: Design recovery around RTO/RPO, identity, DNS, data dependencies, failback, and tested exercises.
license: CC-BY-4.0
metadata:
  id: cloud-disaster-recovery-engineering
  version: "1.0.0"
---

# Cloud Disaster Recovery Engineering

## Workflow
1. Define the system boundary, success criteria, workload, and constraints for cloud disaster recovery engineering.
2. Inventory relevant components, interfaces, owners, versions, and trust boundaries.
3. Establish a reproducible baseline and collect evidence for Design recovery around RTO/RPO.
4. Model dependencies, state transitions, and failure modes around  identity.
5. Evaluate alternatives against explicit correctness, security, performance, and operability criteria.
6. Specify validation cases for  DNS, including negative and boundary conditions.
7. Test under representative load and failure conditions in an authorized, bounded environment.
8. Measure outcomes including tail behavior, recovery, and resource cost where applicable.
9. Document assumptions, limitations, residual risk, and rollback or recovery requirements.
10. Define ownership, monitoring, regression tests, and criteria for revisiting the design.

## Domain focus
Design recovery around RTO/RPO, identity, DNS, data dependencies, failback, and tested exercises.

## Guardrails
- No production failover or destructive recovery test without approval.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Output
A scope and assumptions record, domain-specific analysis, reproducible validation evidence, risk assessment, and actionable implementation or operational plan.
