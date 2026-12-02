---
name: analytical-data-visualization
description: Turn analytical questions into accurate, accessible visual explanations with explicit metric definitions and uncertainty.
license: CC-BY-4.0
metadata:
  id: analytical-data-visualization
  version: "1.0.0"
---

# Analytical Data Visualization

## Workflow
1. Write the audience, decision, analytical question, and required precision.
2. Inspect source provenance, grain, missingness, time coverage, and collection bias.
3. Define each metric's unit, numerator, denominator, aggregation, and baseline.
4. Choose visual encodings that match data type and comparison task.
5. Preserve meaningful zero points, scales, ordering, and intervals; disclose transformations.
6. Represent uncertainty, sample size, missing data, and outliers where they affect interpretation.
7. Check contrast, non-color cues, labels, keyboard access, and text alternatives.
8. Validate calculations against independent totals and test filters for subgroup effects.
9. Separate observed correlation from causal explanation.
10. Publish with source, refresh cadence, ownership, and limitations.

## Guardrails
- Never truncate axes or omit cohorts to manufacture a preferred narrative.
- Do not imply causal effects from descriptive charts.
- Avoid exposing small-cell or identifiable personal data.
- Avoid 3D or dual axes when they obscure quantitative comparisons.

## Output
A question-led chart specification, metric definitions, accessible labels, validation notes, and interpretation with limitations.
