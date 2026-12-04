---
name: chaos-engineering
description: Validate resilience hypotheses through controlled fault injection, blast-radius limits, steady-state metrics, and reversible experiments.
license: CC-BY-4.0
metadata:
  id: chaos-engineering
  version: "1.0.0"
---

# Chaos Engineering

## Workflow

1. Write a falsifiable resilience hypothesis and define steady-state indicators.
2. Map dependencies, failure domains, recovery paths, and critical user journeys.
3. Choose the smallest fault that can test the hypothesis.
4. Set explicit scope, duration, abort thresholds, and rollback procedure.
5. Run in a representative non-production environment before any production experiment.
6. Inject one fault at a time while observing detection, degradation, and recovery.
7. Record deviations, remediate systemic causes, and repeat the experiment.

## Failure modes and controls

- Never inject faults without an approved scope, abort condition, and recovery owner.
- Do not interpret an uneventful experiment as proof of resilience outside the tested conditions.

## Deliverables

- Experiment hypothesis and scope
- Fault plan, abort thresholds, and recovery procedure
- Observed timeline, gaps, and remediation evidence

## Quality gate

The work is complete only when the deliverables are reproducible, scoped to the stated contract, and independently reviewable. Record assumptions and untested conditions explicitly.
