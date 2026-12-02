---
name: cryptographic-protocol-review
description: Review authentication, nonce use, transcript binding, replay, downgrade, and protocol state transitions.
license: CC-BY-4.0
metadata:
  id: cryptographic-protocol-review
  version: "1.0.0"
---

# Cryptographic Protocol Review

## Workflow
1. Define the system boundary, success criteria, workload, and constraints for cryptographic protocol review.
2. Inventory relevant components, interfaces, owners, versions, and trust boundaries.
3. Establish a reproducible baseline and collect evidence for Review authentication.
4. Model dependencies, state transitions, and failure modes around  nonce use.
5. Evaluate alternatives against explicit correctness, security, performance, and operability criteria.
6. Specify validation cases for  transcript binding, including negative and boundary conditions.
7. Test under representative load and failure conditions in an authorized, bounded environment.
8. Measure outcomes including tail behavior, recovery, and resource cost where applicable.
9. Document assumptions, limitations, residual risk, and rollback or recovery requirements.
10. Define ownership, monitoring, regression tests, and criteria for revisiting the design.

## Domain focus
Review authentication, nonce use, transcript binding, replay, downgrade, and protocol state transitions.

## Guardrails
- Do not invent primitives or claim formal assurance from informal inspection.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Output
A scope and assumptions record, domain-specific analysis, reproducible validation evidence, risk assessment, and actionable implementation or operational plan.
