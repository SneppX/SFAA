---
name: automation-reliability-engineering
description: Engineer dependable automations through delivery semantics, idempotency, bounded retries, observability, and recovery validation.
license: CC-BY-4.0
metadata:
  id: automation-reliability-engineering
  version: "1.0.0"
---

# Automation Reliability Engineering

## Scope
Design and validate operational reliability for scheduled and event-driven workflows. Focus on delivery guarantees, partial completion, replay, dependency failure, and safe recovery rather than general process mapping or workflow prioritization.

## Workflow
1. Define user-visible success, freshness, completion, and recovery objectives.
2. Inventory triggers, connectors, dependencies, quotas, and external side effects.
3. Specify delivery semantics, idempotency keys, deduplication windows, and ordering assumptions.
4. Set bounded timeouts, retry budgets, circuit breakers, backpressure, and dead-letter behavior.
5. Model partial completion, compensation, cancellation, and safe resume after interruption.
6. Test delayed, duplicated, out-of-order, malformed, and burst events in an isolated environment.
7. Measure missed, duplicated, delayed, and failed actions against explicit objectives.
8. Define replay authorization, operator runbooks, alert thresholds, and recovery evidence.

## Guardrails
- Never retry non-idempotent external actions blindly.
- Do not inject failures into production without explicit authorization and abort conditions.
- Keep secrets and sensitive payloads out of logs and replay queues.

## Deliverables
Provide reliability objectives, delivery model, retry and replay policy, failure matrix, test evidence, alert plan, and recovery runbook.
