---
name: performance-testing
description: Design statistically defensible load, stress, soak, and capacity tests with explicit service-level objectives and bottleneck evidence.
license: CC-BY-4.0
metadata:
  id: performance-testing
  version: "1.0.0"
---

# Performance Testing

## Workflow

1. Translate user-facing service objectives into latency, throughput, error, and saturation thresholds.
2. Model realistic arrival rates, concurrency, payload distributions, and user journeys.
3. Validate the load generator is not the bottleneck and warm up the system consistently.
4. Run baseline, load, stress, and soak profiles with controlled variables.
5. Capture percentile latency, queue depth, resource saturation, and dependency timings.
6. Repeat runs and report variance, confidence limits, and environmental differences.
7. Tie each bottleneck to a measurable remediation and rerun the same profile.

## Failure modes and controls

- Do not report averages alone when tail latency matters.
- Do not run destructive or high-volume tests against production without explicit approval.

## Deliverables

- Workload model and SLO matrix
- Raw metrics with repeatability notes
- Bottleneck analysis and retest comparison

## Quality gate

The work is complete only when the deliverables are reproducible, scoped to the stated contract, and independently reviewable. Record assumptions and untested conditions explicitly.
