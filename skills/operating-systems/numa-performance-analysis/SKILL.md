---
name: numa-performance-analysis
description: Analyze memory locality, first-touch placement, CPU affinity, remote access, and multi-socket tail latency.
license: CC-BY-4.0
metadata:
  id: numa-performance-analysis
  version: "1.0.0"
---

# NUMA Performance Analysis

## Workflow
1. Define the system boundary, success criteria, workload, and constraints for numa performance analysis.
2. Inventory relevant components, interfaces, owners, versions, and trust boundaries.
3. Establish a reproducible baseline and collect evidence for Analyze memory locality.
4. Model dependencies, state transitions, and failure modes around  first-touch placement.
5. Evaluate alternatives against explicit correctness, security, performance, and operability criteria.
6. Specify validation cases for  CPU affinity, including negative and boundary conditions.
7. Test under representative load and failure conditions in an authorized, bounded environment.
8. Measure outcomes including tail behavior, recovery, and resource cost where applicable.
9. Document assumptions, limitations, residual risk, and rollback or recovery requirements.
10. Define ownership, monitoring, regression tests, and criteria for revisiting the design.

## Domain focus
Analyze memory locality, first-touch placement, CPU affinity, remote access, and multi-socket tail latency.

## Guardrails
- Never generalize across hardware or change production placement without approval.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Output
A scope and assumptions record, domain-specific analysis, reproducible validation evidence, risk assessment, and actionable implementation or operational plan.
