---
name: data-lineage-and-provenance
description: Track dataset origin, transformations, ownership, privacy, completeness, and downstream impact.
license: CC-BY-4.0
metadata:
  id: data-lineage-and-provenance
  version: "1.0.0"
---

# Data Lineage and Provenance

## Workflow
1. Define the system boundary, success criteria, workload, and constraints for data lineage and provenance.
2. Inventory relevant components, interfaces, owners, versions, and trust boundaries.
3. Establish a reproducible baseline and collect evidence for Track dataset origin.
4. Model dependencies, state transitions, and failure modes around  transformations.
5. Evaluate alternatives against explicit correctness, security, performance, and operability criteria.
6. Specify validation cases for  ownership, including negative and boundary conditions.
7. Test under representative load and failure conditions in an authorized, bounded environment.
8. Measure outcomes including tail behavior, recovery, and resource cost where applicable.
9. Document assumptions, limitations, residual risk, and rollback or recovery requirements.
10. Define ownership, monitoring, regression tests, and criteria for revisiting the design.

## Domain focus
Track dataset origin, transformations, ownership, privacy, completeness, and downstream impact.

## Guardrails
- Do not expose restricted values or claim complete lineage while paths remain untracked.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Output
A scope and assumptions record, domain-specific analysis, reproducible validation evidence, risk assessment, and actionable implementation or operational plan.
