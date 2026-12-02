---
name: reproducible-experiment-engineering
description: Capture hypotheses, environments, data versions, randomness, artifacts, deviations, and clean reruns.
license: CC-BY-4.0
metadata:
  id: reproducible-experiment-engineering
  version: "1.1.0"
---

# Reproducible Experiment Engineering

## Purpose
Capture hypotheses, environments, data versions, randomness, artifacts, deviations, and clean reruns.

## Workflow
1. Write hypothesis, estimand, primary metric, inclusion/exclusion rules, stopping rule, and analysis plan before execution.
2. Pin source revision, dependency lock, environment, hardware, compiler/runtime, configuration, and external service versions.
3. Version datasets/preprocessing; record provenance, access restrictions, splits, and checksums without exposing sensitive data.
4. Seed controlled random generators and record nondeterministic sources, parallelism, and reproducibility limits.
5. Store immutable run metadata, logs, metrics, artifacts, failures, deviations, and environment manifests under unique IDs.
6. Re-run from a clean environment and compare outputs within declared tolerances; publish discrepancies and limitations.

## Validation checklist
- Verify hypotheses, estimands, metrics, and analysis plan.
- Verify pinned code, dependencies, environment, and data.
- Verify random seeds and nondeterministic sources.
- Verify immutable run metadata, artifacts, and deviations.
- Verify clean reruns and tolerance reporting.

## Guardrails
- Do not hide failed runs or publish restricted datasets, credentials, or personal data in artifacts.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
