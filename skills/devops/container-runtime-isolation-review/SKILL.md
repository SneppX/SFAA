---
name: container-runtime-isolation-review
description: Assess namespaces, cgroups, capabilities, seccomp, mounts, rootless operation, and host exposure.
license: CC-BY-4.0
metadata:
  id: container-runtime-isolation-review
  version: "1.0.0"
---

# Container Runtime Isolation Review

## Workflow
1. Define the system boundary, success criteria, workload, and constraints for container runtime isolation review.
2. Inventory relevant components, interfaces, owners, versions, and trust boundaries.
3. Establish a reproducible baseline and collect evidence for Assess namespaces.
4. Model dependencies, state transitions, and failure modes around  cgroups.
5. Evaluate alternatives against explicit correctness, security, performance, and operability criteria.
6. Specify validation cases for  capabilities, including negative and boundary conditions.
7. Test under representative load and failure conditions in an authorized, bounded environment.
8. Measure outcomes including tail behavior, recovery, and resource cost where applicable.
9. Document assumptions, limitations, residual risk, and rollback or recovery requirements.
10. Define ownership, monitoring, regression tests, and criteria for revisiting the design.

## Domain focus
Assess namespaces, cgroups, capabilities, seccomp, mounts, rootless operation, and host exposure.

## Guardrails
- No unauthorized escape testing; containers are not hardware-isolated VMs.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Output
A scope and assumptions record, domain-specific analysis, reproducible validation evidence, risk assessment, and actionable implementation or operational plan.
