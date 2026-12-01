---
name: llm-evaluation
description: Design and run systematic evaluations for LLM applications using representative datasets, explicit rubrics, baselines, and regression tracking.
license: CC-BY-4.0
metadata:
  id: llm-evaluation
  version: "1.0.0"
---

# LLM Application Evaluation

## Workflow

1. Translate product requirements into observable quality dimensions.
2. Build a representative, privacy-safe evaluation set covering normal, boundary, and adversarial cases.
3. Define scoring rubrics before reviewing outputs; include correctness, relevance, safety, latency, and cost where applicable.
4. Establish baselines and compare candidate changes against them.
5. Use deterministic checks for objective properties and blinded human review for subjective quality.
6. Track regressions by task category, model/version, prompt, and configuration.
7. Inspect failure clusters and add high-value cases to the regression set.
8. Report confidence limits, evaluator limitations, and known blind spots.

## Quality rules

Avoid leakage between development and held-out evaluation data. Do not rely on a single aggregate score when it hides critical failures. Never claim statistical significance without an appropriate analysis.
