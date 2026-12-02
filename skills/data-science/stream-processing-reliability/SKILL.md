---
name: stream-processing-reliability
description: Design event-time, ordering, late data, checkpoints, backpressure, replay, and idempotent sinks.
license: CC-BY-4.0
metadata:
  id: stream-processing-reliability
  version: "1.0.0"
---

# Stream Processing Reliability

## Workflow
1. Define the system boundary, success criteria, workload, and constraints for stream processing reliability.
2. Inventory relevant components, interfaces, owners, versions, and trust boundaries.
3. Establish a reproducible baseline and collect evidence for Design event-time.
4. Model dependencies, state transitions, and failure modes around  ordering.
5. Evaluate alternatives against explicit correctness, security, performance, and operability criteria.
6. Specify validation cases for  late data, including negative and boundary conditions.
7. Test under representative load and failure conditions in an authorized, bounded environment.
8. Measure outcomes including tail behavior, recovery, and resource cost where applicable.
9. Document assumptions, limitations, residual risk, and rollback or recovery requirements.
10. Define ownership, monitoring, regression tests, and criteria for revisiting the design.

## Domain focus
Design event-time, ordering, late data, checkpoints, backpressure, replay, and idempotent sinks.

## Guardrails
- No unsupported exactly-once claims or unbounded buffering.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Output
A scope and assumptions record, domain-specific analysis, reproducible validation evidence, risk assessment, and actionable implementation or operational plan.
