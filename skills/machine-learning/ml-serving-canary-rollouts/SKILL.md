---
name: ml-serving-canary-rollouts
description: Deploy model-serving changes through traffic-safe canaries with model-specific quality, latency, resource, and rollback gates.
license: CC-BY-4.0
metadata:
  id: ml-serving-canary-rollouts
  version: "1.0.0"
---

# ML Serving Canary Rollouts

## Workflow

1. Define candidate model, serving artifact, runtime, and compatibility contract.
2. Choose a representative shadow or canary cohort with privacy-safe traffic handling.
3. Set quality guardrails for task metrics, calibration, safety, and input distribution.
4. Set operational gates for latency percentiles, errors, saturation, and cost per request.
5. Compare candidate and baseline on equivalent traffic slices and account for delayed labels.
6. Automate rollback on critical quality or reliability regressions.
7. Expand traffic gradually and retain model, data, config, and decision provenance.

## Failure modes and controls

- Do not promote on latency or aggregate accuracy alone when safety or subgroup quality regresses.
- Never replay sensitive production payloads into an unapproved environment.

## Deliverables

- Canary plan and cohort definition
- Quality and reliability gates
- Rollback evidence and rollout decision record

## Quality gate

The work is complete only when evidence, assumptions, evaluation boundaries, and residual risks are explicit and independently reviewable.
