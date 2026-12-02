---
name: secure-boot-chain-review
description: Assess hardware roots, boot stages, key lifecycle, debug paths, recovery, attestation, and rollback.
license: CC-BY-4.0
metadata:
  id: secure-boot-chain-review
  version: "1.0.0"
---

# Secure Boot Chain Review

## Workflow
1. Define the system boundary, success criteria, workload, and constraints for secure boot chain review.
2. Inventory relevant components, interfaces, owners, versions, and trust boundaries.
3. Establish a reproducible baseline and collect evidence for Assess hardware roots.
4. Model dependencies, state transitions, and failure modes around  boot stages.
5. Evaluate alternatives against explicit correctness, security, performance, and operability criteria.
6. Specify validation cases for  key lifecycle, including negative and boundary conditions.
7. Test under representative load and failure conditions in an authorized, bounded environment.
8. Measure outcomes including tail behavior, recovery, and resource cost where applicable.
9. Document assumptions, limitations, residual risk, and rollback or recovery requirements.
10. Define ownership, monitoring, regression tests, and criteria for revisiting the design.

## Domain focus
Assess hardware roots, boot stages, key lifecycle, debug paths, recovery, attestation, and rollback.

## Guardrails
- Do not claim secure boot from a setting alone or weaken production controls.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Output
A scope and assumptions record, domain-specific analysis, reproducible validation evidence, risk assessment, and actionable implementation or operational plan.
