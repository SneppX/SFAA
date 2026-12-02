---
name: model-evaluation-robustness
description: Evaluate model behavior under distribution shifts, adversarial inputs, uncertainty, and subgroup variation using reproducible protocols.
license: CC-BY-4.0
metadata:
  id: model-evaluation-robustness
  version: "1.0.0"
---

# Model Evaluation Robustness

## Workflow
1. Define intended use, failure costs, protected populations, and operating conditions.
2. Build representative in-distribution, boundary, shifted, and adversarial evaluation sets.
3. Define metrics for accuracy, calibration, robustness, abstention, and harmful failure modes.
4. Prevent leakage between tuning and held-out evaluation data.
5. Evaluate meaningful subgroups while protecting privacy and interpreting small samples carefully.
6. Test prompt, data, model, and environment perturbations relevant to deployment.
7. Analyze error clusters and worst-case behavior, not only aggregate averages.
8. Define acceptance thresholds and fallback behavior before release.
9. Record model version, dataset provenance, configuration, and limitations.

## Guardrails
- Do not claim robustness from a single benchmark.
- Avoid unsupported fairness or safety conclusions.
- Do not tune repeatedly against the final held-out set.

## Output
Provide evaluation matrix, datasets, metrics, results, subgroup caveats, failure analysis, and release recommendation.
