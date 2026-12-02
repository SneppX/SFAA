---
name: database-replication-lag-analysis
description: Decompose replication delay and assess consistency, catch-up capacity, stale reads, and promotion safety.
license: CC-BY-4.0
metadata:
  id: database-replication-lag-analysis
  version: "1.0.0"
---

# Database Replication Lag Analysis

## Workflow
1. Define the system boundary, success criteria, workload, and constraints for database replication lag analysis.
2. Inventory relevant components, interfaces, owners, versions, and trust boundaries.
3. Establish a reproducible baseline and collect evidence for Decompose replication delay and assess consistency.
4. Model dependencies, state transitions, and failure modes around  catch-up capacity.
5. Evaluate alternatives against explicit correctness, security, performance, and operability criteria.
6. Specify validation cases for  stale reads, including negative and boundary conditions.
7. Test under representative load and failure conditions in an authorized, bounded environment.
8. Measure outcomes including tail behavior, recovery, and resource cost where applicable.
9. Document assumptions, limitations, residual risk, and rollback or recovery requirements.
10. Define ownership, monitoring, regression tests, and criteria for revisiting the design.

## Domain focus
Decompose replication delay and assess consistency, catch-up capacity, stale reads, and promotion safety.

## Guardrails
- Never promote a lagging replica without data-loss analysis.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Output
A scope and assumptions record, domain-specific analysis, reproducible validation evidence, risk assessment, and actionable implementation or operational plan.
