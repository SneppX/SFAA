---
name: cloud-landing-zone-governance
description: Design multi-account boundaries, federation, least privilege, network guardrails, audit, and drift controls.
license: CC-BY-4.0
metadata:
  id: cloud-landing-zone-governance
  version: "1.0.0"
---

# Cloud Landing Zone Governance

## Workflow
1. Define the system boundary, success criteria, workload, and constraints for cloud landing zone governance.
2. Inventory relevant components, interfaces, owners, versions, and trust boundaries.
3. Establish a reproducible baseline and collect evidence for Design multi-account boundaries.
4. Model dependencies, state transitions, and failure modes around  federation.
5. Evaluate alternatives against explicit correctness, security, performance, and operability criteria.
6. Specify validation cases for  least privilege, including negative and boundary conditions.
7. Test under representative load and failure conditions in an authorized, bounded environment.
8. Measure outcomes including tail behavior, recovery, and resource cost where applicable.
9. Document assumptions, limitations, residual risk, and rollback or recovery requirements.
10. Define ownership, monitoring, regression tests, and criteria for revisiting the design.

## Domain focus
Design multi-account boundaries, federation, least privilege, network guardrails, audit, and drift controls.

## Guardrails
- No broad shared administrator access or untracked policy exceptions.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Output
A scope and assumptions record, domain-specific analysis, reproducible validation evidence, risk assessment, and actionable implementation or operational plan.
