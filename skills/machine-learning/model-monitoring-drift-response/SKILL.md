---
name: model-monitoring-drift-response
description: Separate data drift, concept drift, pipeline faults, delayed labels, and model-quality response.
license: CC-BY-4.0
metadata:
  id: model-monitoring-drift-response
  version: "1.1.0"
---

# Model Monitoring and Drift Response

## Purpose
Separate data drift, concept drift, pipeline faults, delayed labels, and model-quality response.

## Workflow
1. Define model purpose, protected populations, critical failure modes, schema, and production quality baseline.
2. Monitor input distributions, missingness, schema changes, predictions, latency, and pipeline health separately.
3. Track delayed labels, maturity windows, selection bias, and feedback loops; define when quality metrics are meaningful.
4. Segment signals by cohort while controlling sample size/privacy; set thresholds and false-positive budgets.
5. Triage into pipeline fault, covariate shift, concept drift, policy change, or seasonality with evidence and uncertainty.
6. Choose investigate, rollback, recalibrate, retrain, or hold; require offline evaluation, fairness checks, canary, and rollback.

## Validation checklist
- Verify input, prediction, pipeline, and outcome signals.
- Verify delayed labels and selection bias.
- Verify covariate shift versus concept drift.
- Verify cohort-aware thresholds and triage ownership.
- Verify evaluation-gated retraining and rollback.

## Guardrails
- Do not equate input drift with degradation or automatically retrain/deploy without validation.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
