---
name: firmware-security-review
description: Assess embedded boot, debug, key storage, update authenticity, rollback, interfaces, and recovery.
license: CC-BY-4.0
metadata:
  id: firmware-security-review
  version: "1.0.0"
---

# Firmware Security Review

## Workflow
1. Define the system boundary, success criteria, workload, and constraints for firmware security review.
2. Inventory relevant components, interfaces, owners, versions, and trust boundaries.
3. Establish a reproducible baseline and collect evidence for Assess embedded boot.
4. Model dependencies, state transitions, and failure modes around  debug.
5. Evaluate alternatives against explicit correctness, security, performance, and operability criteria.
6. Specify validation cases for  key storage, including negative and boundary conditions.
7. Test under representative load and failure conditions in an authorized, bounded environment.
8. Measure outcomes including tail behavior, recovery, and resource cost where applicable.
9. Document assumptions, limitations, residual risk, and rollback or recovery requirements.
10. Define ownership, monitoring, regression tests, and criteria for revisiting the design.

## Domain focus
Assess embedded boot, debug, key storage, update authenticity, rollback, interfaces, and recovery.

## Guardrails
- No unauthorized secret extraction or destructive production-device testing.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Output
A scope and assumptions record, domain-specific analysis, reproducible validation evidence, risk assessment, and actionable implementation or operational plan.
