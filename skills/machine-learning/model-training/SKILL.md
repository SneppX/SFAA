---
name: model-training
description: Plan reproducible machine-learning training runs with sound data splits, baselines, metrics, checkpoints, and resource controls.
license: CC-BY-4.0
metadata:
  id: model-training
  version: "1.0.0"
---

# Model Training Workflow

## Workflow

1. Define the task, target metric, constraints, and baseline.
2. Audit dataset provenance, labels, leakage, licensing, and representativeness.
3. Create reproducible train, validation, and test splits.
4. Establish a simple baseline before increasing model complexity.
5. Record model, data, code, configuration, seed, and environment versions.
6. Monitor training stability, overfitting, resource usage, and failure signals.
7. Evaluate once against held-out data and report uncertainty.
8. Preserve checkpoints and configuration needed for reproducibility.

## Quality rules

Do not tune repeatedly against the test set. Do not report metrics without dataset and evaluation context.
