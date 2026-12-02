---
name: probabilistic-model-validation
description: Validate probabilistic forecasts through calibration, proper scoring rules, uncertainty analysis, and leakage-resistant backtesting.
license: CC-BY-4.0
metadata:
  id: probabilistic-model-validation
  version: "1.0.0"
---

# Probabilistic Model Validation

## Workflow
1. State the prediction target, horizon, decision context, and population.
2. Verify label definitions, timestamps, sampling, censoring, and leakage boundaries.
3. Separate training, calibration, model-selection, and final evaluation data.
4. Select proper scoring rules such as log loss or Brier score and justify the choice.
5. Measure calibration globally and across relevant subgroups with sample counts.
6. Compare discrimination, calibration, sharpness, and decision utility separately.
7. Use justified uncertainty estimates and disclose dependence assumptions.
8. Backtest against simple baselines and test distribution shift, rare events, and missing inputs.
9. Define abstention, human review, and recalibration thresholds before deployment.
10. Record data versions, code, seeds, model versions, and limitations.

## Guardrails
- Do not repeatedly tune against the final held-out set.
- Do not claim calibrated probabilities from ranking metrics alone.
- Avoid unsupported subgroup conclusions with inadequate sample sizes.
- Do not present forecasts as certainties or causal explanations.

## Output
A validation protocol, leakage audit, scoring rationale, calibration report, uncertainty analysis, subgroup limitations, and deployment guardrails.
