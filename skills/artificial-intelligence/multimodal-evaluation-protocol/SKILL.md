---
name: multimodal-evaluation-protocol
description: Evaluate multimodal model behavior across text, image, audio, and video inputs with modality-specific ground truth, safety checks, and reproducible fixtures.
license: CC-BY-4.0
metadata:
  id: multimodal-evaluation-protocol
  version: "1.0.0"
---

# Multimodal Evaluation Protocol

## Workflow

1. Define supported modalities, task boundaries, and user-visible success criteria.
2. Build consented, licensed, and privacy-reviewed evaluation sets with provenance metadata.
3. Separate perception, grounding, reasoning, generation, and cross-modal consistency criteria.
4. Control preprocessing, resolution, sampling, transcription, and alignment parameters.
5. Include adversarial, ambiguous, low-quality, and distribution-shift examples.
6. Score factual alignment, localization, temporal consistency, safety, and uncertainty separately.
7. Publish stratified results with failure examples, evaluator agreement, and dataset limitations.

## Failure modes and controls

- Do not use private or non-consensual media as evaluation fixtures.
- Do not collapse modality-specific failures into a single aggregate score.

## Deliverables

- Versioned multimodal test set and preprocessing manifest
- Criterion-level rubric and evaluator guidance
- Stratified report with traceable failure examples

## Quality gate

The work is complete only when evidence, assumptions, evaluation boundaries, and residual risks are explicit and independently reviewable.
