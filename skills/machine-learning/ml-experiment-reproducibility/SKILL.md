---
name: ml-experiment-reproducibility
description: Make machine-learning experiments traceable through dataset versions, code, configuration, seeds, environments, and evaluation methodology.
license: CC-BY-4.0
metadata:
  id: ml-experiment-reproducibility
  version: "1.0.0"
---

# ML Experiment Reproducibility

## Workflow
1. Record the hypothesis, task, baseline, metrics, and experiment owner.
2. Version datasets and record filtering, preprocessing, and split logic.
3. Capture code revision, dependency lock, hardware, framework, and runtime configuration.
4. Record random seeds while documenting sources of nondeterminism.
5. Track hyperparameters, checkpoints, evaluation outputs, and artifact digests.
6. Separate tuning data from held-out evaluation data.
7. Repeat runs where variance matters and report distributions rather than a single favorable result.
8. Preserve failed and negative experiments with concise explanations.
9. Verify that another environment can reconstruct the experiment within stated tolerances.

## Guardrails
- Do not claim exact reproducibility when hardware or kernels are nondeterministic.
- Protect private datasets and model artifacts.
- Never cherry-pick runs without documenting selection criteria.

## Output
Provide experiment manifest, dataset lineage, environment, run records, evaluation protocol, variance, and reproducibility limits.
