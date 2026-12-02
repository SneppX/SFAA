---
name: real-time-systems-analysis
description: Analyze real-time task sets, deadlines, blocking, jitter, and schedulability under explicit hardware and OS assumptions.
license: CC-BY-4.0
metadata:
  id: real-time-systems-analysis
  version: "1.0.0"
---

# Real-Time Systems Analysis

## Workflow
1. Classify hard, firm, and soft deadlines
2. inventory periodic and sporadic tasks
3. record scheduler, interrupt, timer, and critical-section behavior
4. estimate execution time and uncertainty
5. analyze utilization, response time, blocking, priority inversion, and jitter
6. evaluate fixed-priority or EDF against the task model
7. include interrupts, DMA, cache, and shared resources
8. validate under worst-case interference
9. define deadline-miss response
10. reassess after code or hardware changes.

## Guardrails
- Do not infer hard real-time guarantees from averages or percentiles.
- Do not disable watchdogs or safety interlocks.

## Output
A task model, timing assumptions, schedulability analysis, blocking and jitter budget, validation evidence, and deadline response plan.
