---
name: distributed-saga-design
description: Coordinate multi-service transactions using explicit steps, durable state, idempotency, compensation, and recovery.
license: CC-BY-4.0
metadata:
  id: distributed-saga-design
  version: "1.0.0"
---

# Distributed Saga Design

## Workflow
1. Define business invariant and participating services
2. model a state machine with timeouts and terminal states
3. choose orchestration or choreography
4. define durable state and transactional outbox
5. make steps idempotent with deduplication
6. design compensations as business operations
7. handle unknown outcomes, duplicates, and out-of-order messages
8. define manual reconciliation
9. test crashes at every transition
10. monitor stuck states and invariant violations.

## Guardrails
- Do not promise global atomicity across independent commits.
- Never retry irreversible actions without idempotency or outcome reconciliation.

## Output
A transaction state machine, step and compensation table, delivery guarantees, idempotency design, failure tests, and runbook.
