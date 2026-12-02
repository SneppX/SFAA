---
name: recurring-workflow-design
description: Design recurring operational routines with explicit triggers, ownership, exception handling, and periodic relevance review.
license: CC-BY-4.0
metadata:
  id: recurring-workflow-design
  version: "1.0.0"
---

# Design Recurring Workflows

## Scope
Create routines only when recurrence produces a measurable outcome and an accountable owner exists.

## Workflow
1. Define the outcome and event or schedule that should trigger the routine.
2. Confirm whether recurrence is necessary or an event-driven trigger is more reliable.
3. Specify inputs, preconditions, owners, expected duration, and completion evidence.
4. Define idempotency, missed-run recovery, retries, and duplicate-trigger handling.
5. Add escalation paths for missing inputs, overdue work, and failed steps.
6. Set a review interval to retire obsolete routines and update ownership.
7. Measure completion quality and operational overhead after rollout.

## Guardrails
Do not create recurring work without an accountable owner or measurable purpose.

## Deliverables
Provide trigger specification, runbook, ownership model, exception paths, and review cadence.
