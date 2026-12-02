---
name: database-workload-characterization
description: Profile query fingerprints, workload classes, concurrency, skew, resource use, and safe replay.
license: CC-BY-4.0
metadata:
  id: database-workload-characterization
  version: "1.0.0"
---

# Database Workload Characterization

## Workflow
1. Define the system boundary, success criteria, workload, and constraints for database workload characterization.
2. Inventory relevant components, interfaces, owners, versions, and trust boundaries.
3. Establish a reproducible baseline and collect evidence for Profile query fingerprints.
4. Model dependencies, state transitions, and failure modes around  workload classes.
5. Evaluate alternatives against explicit correctness, security, performance, and operability criteria.
6. Specify validation cases for  concurrency, including negative and boundary conditions.
7. Test under representative load and failure conditions in an authorized, bounded environment.
8. Measure outcomes including tail behavior, recovery, and resource cost where applicable.
9. Document assumptions, limitations, residual risk, and rollback or recovery requirements.
10. Define ownership, monitoring, regression tests, and criteria for revisiting the design.

## Domain focus
Profile query fingerprints, workload classes, concurrency, skew, resource use, and safe replay.

## Guardrails
- Never capture sensitive bind values or replay production writes without authorization.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Output
A scope and assumptions record, domain-specific analysis, reproducible validation evidence, risk assessment, and actionable implementation or operational plan.
