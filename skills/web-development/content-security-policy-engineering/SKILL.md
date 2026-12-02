---
name: content-security-policy-engineering
description: Deploy CSP with source inventory, nonces/hashes, report-only analysis, staged enforcement, and exception expiry.
license: CC-BY-4.0
metadata:
  id: content-security-policy-engineering
  version: "1.0.0"
---

# Content Security Policy Engineering

## Workflow
1. Define the system boundary, success criteria, workload, and constraints for content security policy engineering.
2. Inventory relevant components, interfaces, owners, versions, and trust boundaries.
3. Establish a reproducible baseline and collect evidence for Deploy CSP with source inventory.
4. Model dependencies, state transitions, and failure modes around  nonces/hashes.
5. Evaluate alternatives against explicit correctness, security, performance, and operability criteria.
6. Specify validation cases for  report-only analysis, including negative and boundary conditions.
7. Test under representative load and failure conditions in an authorized, bounded environment.
8. Measure outcomes including tail behavior, recovery, and resource cost where applicable.
9. Document assumptions, limitations, residual risk, and rollback or recovery requirements.
10. Define ownership, monitoring, regression tests, and criteria for revisiting the design.

## Domain focus
Deploy CSP with source inventory, nonces/hashes, report-only analysis, staged enforcement, and exception expiry.

## Guardrails
- No permanent wildcard or unsafe-inline shortcuts; CSP does not replace secure coding.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Output
A scope and assumptions record, domain-specific analysis, reproducible validation evidence, risk assessment, and actionable implementation or operational plan.
