---
name: game-anti-cheat-threat-modeling
description: Model tampering and automation; prioritize server authority, privacy, explainability, and fair appeals.
license: CC-BY-4.0
metadata:
  id: game-anti-cheat-threat-modeling
  version: "1.0.0"
---

# Game Anti-Cheat Threat Modeling

## Workflow
1. Define the system boundary, success criteria, workload, and constraints for game anti-cheat threat modeling.
2. Inventory relevant components, interfaces, owners, versions, and trust boundaries.
3. Establish a reproducible baseline and collect evidence for Model tampering and automation; prioritize server authority.
4. Model dependencies, state transitions, and failure modes around  privacy.
5. Evaluate alternatives against explicit correctness, security, performance, and operability criteria.
6. Specify validation cases for  explainability, including negative and boundary conditions.
7. Test under representative load and failure conditions in an authorized, bounded environment.
8. Measure outcomes including tail behavior, recovery, and resource cost where applicable.
9. Document assumptions, limitations, residual risk, and rollback or recovery requirements.
10. Define ownership, monitoring, regression tests, and criteria for revisiting the design.

## Domain focus
Model tampering and automation; prioritize server authority, privacy, explainability, and fair appeals.

## Guardrails
- No cheat tooling or invasive surveillance; no sanctions from unreviewed probabilistic signals.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Output
A scope and assumptions record, domain-specific analysis, reproducible validation evidence, risk assessment, and actionable implementation or operational plan.
