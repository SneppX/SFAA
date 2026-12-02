---
name: benchmark-methodology
description: Design fair and reproducible performance benchmarks with representative workloads, statistical discipline, and transparent limitations.
license: CC-BY-4.0
metadata:
  id: benchmark-methodology
  version: "1.0.0"
---

# Benchmark Methodology

## Workflow
1. Define the question, systems under comparison, workload, and decision the benchmark should inform.
2. Select representative datasets and workload mixes; document exclusions.
3. Pin software versions, hardware, configuration, compiler flags, and environmental conditions.
4. Separate warmup, measurement, and cleanup phases.
5. Repeat trials and report distributions, variance, and outliers with transparent handling.
6. Control confounders such as cache state, background load, thermal throttling, and network conditions.
7. Verify correctness and equivalent work before comparing speed.
8. Publish raw measurements, scripts, environment manifests, and analysis.
9. State limits and avoid generalizing beyond tested conditions.

## Guardrails
- Do not select only favorable runs or hide regressions.
- Avoid comparing systems with different work or correctness guarantees.
- Do not claim statistical significance without suitable analysis.

## Output
Provide protocol, environment, workload, raw results, statistical summary, reproducibility artifacts, and limitations.
