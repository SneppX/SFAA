---
name: embedded-power-management
description: Optimize embedded energy use across sleep states, peripherals, wake sources, duty cycles, and real-time constraints.
license: CC-BY-4.0
metadata:
  id: embedded-power-management
  version: "1.0.0"
---

# Embedded Power Management

## Workflow
1. Define power budget and latency constraints
2. measure calibrated current in idle, active, transition, and radio states
3. map clocks, regulators, sleep states, and wake sources
4. identify polling and unnecessary peripheral activity
5. design explicit safe transitions
6. account for interrupts, DMA, and radio duty cycles
7. measure energy per operation
8. test brownout, wake storms, and low battery
9. verify timing and data integrity
10. document hardware revisions and uncertainty.

## Guardrails
- Do not disable watchdogs or brownout protection.
- CPU utilization alone is not an energy measurement.

## Output
A power-state model, measured baseline, wake-source analysis, transition design, test matrix, and energy regression thresholds.
