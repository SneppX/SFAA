---
name: machine-learning-data-drift
description: Detect and investigate data and concept drift in deployed machine-learning systems with statistically sound monitoring and response.
license: CC-BY-4.0
metadata:
  id: machine-learning-data-drift
  version: "1.0.0"
---

# Machine Learning Data Drift

## Workflow
1. Define prediction target, feature schema, training population, deployment population, and decision impact.
2. Establish a representative reference window and document seasonality and known population changes.
3. Monitor schema, missingness, ranges, categorical frequencies, and feature distributions.
4. Separate covariate drift, label drift, concept drift, and upstream data quality failures.
5. Select metrics appropriate to feature type and sample size; account for multiple comparisons and delayed labels.
6. Validate alerts against historical incidents and expected seasonal variation.
7. Investigate root causes before retraining; compare model, data, and business-process changes.
8. Evaluate candidate retraining data and models on a time-aware holdout.
9. Monitor post-deployment quality, calibration, fairness where relevant, and rollback signals.

## Guardrails
- A distribution shift does not automatically mean model quality has degraded.
- Do not retrain automatically on unverified or poisoned data.
- Protect personal and sensitive attributes in monitoring pipelines.

## Output
Provide monitoring design, baseline, drift metrics, alert thresholds, investigation playbook, retraining gates, and rollback criteria.
