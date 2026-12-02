---
name: workflow-bottleneck-analysis
description: Find recurring workflow delays using queue, handoff, rework, and cycle-time evidence before proposing automation.
license: CC-BY-4.0
metadata:
  id: workflow-bottleneck-analysis
  version: "1.0.0"
---

# Analyze Workflow Bottlenecks

## Scope
Identify the constraint in an end-to-end process using observable flow metrics and operator evidence.

## Workflow
1. Define workflow boundaries, start/end events, and customer-visible outcomes.
2. Map steps, handoffs, queues, approval gates, rework loops, and exception paths.
3. Collect timestamps and classify waiting time separately from active work.
4. Measure throughput, cycle time, work in progress, rework rate, and queue age.
5. Segment results by task type and complexity to avoid misleading averages.
6. Validate the suspected constraint with affected operators and source evidence.
7. Test a small intervention and compare before/after measures with confounders noted.

## Guardrails
Do not attribute delay to individuals from aggregate process data or automate an unverified bottleneck.

## Deliverables
Provide current-state map, metric definitions, bottleneck evidence, intervention options, and validation plan.
