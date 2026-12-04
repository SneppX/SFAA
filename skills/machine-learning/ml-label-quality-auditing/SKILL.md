---
name: ml-label-quality-auditing
description: Detect annotation defects, label leakage, class ambiguity, annotator drift, and adjudication gaps before model training or evaluation.
license: CC-BY-4.0
metadata:
  id: ml-label-quality-auditing
  version: "1.0.0"
---

# ML Label Quality Auditing

## Workflow

1. Define label ontology, edge-case policy, and acceptable ambiguity.
2. Sample records by class, source, time, and annotator rather than uniformly alone.
3. Measure inter-annotator agreement with metrics appropriate to label type and prevalence.
4. Audit disagreement clusters against source evidence and ontology definitions.
5. Detect duplicate leakage, label shortcuts, missing classes, and temporal drift.
6. Adjudicate high-impact disagreements with documented decision rationale.
7. Version corrected labels and rerun downstream dataset and model checks.

## Failure modes and controls

- Do not silently overwrite disputed labels or erase annotator provenance.
- Do not interpret agreement scores without class balance and sampling context.

## Deliverables

- Label audit protocol and sampled evidence
- Disagreement and drift report
- Versioned corrections and adjudication log

## Quality gate

The work is complete only when evidence, assumptions, evaluation boundaries, and residual risks are explicit and independently reviewable.
