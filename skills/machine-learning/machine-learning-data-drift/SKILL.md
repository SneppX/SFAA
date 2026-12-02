---
name: machine-learning-data-drift
description: Statistically detect and characterize feature and input-data distribution shifts independently of downstream model-quality and operational response.
license: CC-BY-4.0
metadata:
  id: machine-learning-data-drift
  version: "1.1.0"
---

# Machine Learning Data Drift

## Scope
Measure changes in the data presented to a machine-learning system. Focus on feature distributions, schema, missingness, population composition, sampling, and statistical interpretation. This workflow does not own end-to-end model observability, delayed-label quality measurement, incident response, retraining approval, or deployment rollback; use model-monitoring and drift-response practices for those operational decisions.

## Workflow
1. Define the feature population, data source, sampling process, reference window, comparison window, and intended inference.
2. Establish baseline distributions with seasonality, cohort definitions, known data contracts, and expected variation documented.
3. Monitor schema changes, missingness, ranges, cardinality, category frequencies, and feature-level distributions.
4. Distinguish covariate shift, population composition change, upstream pipeline defects, and sampling artifacts.
5. Select statistics appropriate to feature type, sample size, dependence, and multiple-comparison burden.
6. Quantify effect size and uncertainty; do not rely on p-values alone for large datasets.
7. Validate alerts against historical periods, known incidents, and seasonality before setting thresholds.
8. Investigate data lineage and source-system changes before attributing a shift to model behavior.
9. Publish a reproducible drift report with affected features, cohorts, windows, metrics, and caveats.

## Guardrails
- A distribution shift does not by itself establish model-quality degradation or concept drift.
- Do not retrain or deploy models automatically based only on a data-drift alert.
- Protect personal and sensitive attributes in monitoring pipelines and cohort reports.

## Output
Provide data-contract scope, reference/comparison windows, feature-level metrics, effect sizes, uncertainty, alert rationale, source investigation, and limitations.
