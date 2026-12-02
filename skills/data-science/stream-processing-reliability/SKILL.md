---
name: stream-processing-reliability
description: Design event-time, ordering, late data, checkpoints, backpressure, replay, and idempotent sinks.
license: CC-BY-4.0
metadata:
  id: stream-processing-reliability
  version: "1.1.0"
---

# Stream Processing Reliability

## Purpose
Design event-time, ordering, late data, checkpoints, backpressure, replay, and idempotent sinks.

## Workflow
1. Define event identity, event versus processing time, ordering scope, lateness distribution, retention, and delivery guarantees.
2. Choose watermark/window semantics; specify late-event handling, allowed lateness, corrections, and state cleanup.
3. Design checkpoint consistency across source offsets, operator state, timers, and sink transactions/idempotency keys.
4. Set backpressure, queue, state-store, and retry bounds; define overload and dead-letter/replay behavior.
5. Make sinks idempotent/transactional and document duplicate side effects across crash/restart and partial commits.
6. Test out-of-order/late events, checkpoint corruption, worker loss, replay, and sink timeout; measure lag/recovery.

## Validation checklist
- Verify event-time, processing-time, ordering, and watermark semantics.
- Verify checkpoint and state recovery.
- Verify backpressure, queue, state, and retry bounds.
- Verify idempotent/transactional sink behavior.
- Verify late data, replay, and worker failure.

## Guardrails
- Do not claim end-to-end exactly-once unless source, processor, state, and sink guarantees are proven together.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
