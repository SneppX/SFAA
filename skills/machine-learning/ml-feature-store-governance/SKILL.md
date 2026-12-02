---
name: ml-feature-store-governance
description: Govern feature semantics, point-in-time correctness, online/offline parity, freshness, lineage, and deletion.
license: CC-BY-4.0
metadata:
  id: ml-feature-store-governance
  version: "1.1.0"
---

# ML Feature Store Governance

## Purpose
Govern feature semantics, point-in-time correctness, online/offline parity, freshness, lineage, and deletion.

## Workflow
1. Create feature contracts for owner, definition, entity key, event/availability time, freshness SLA, and sensitivity.
2. Define point-in-time joins using event and availability timestamps; prevent future events/labels from entering training rows.
3. Compare offline and online transformations, defaults, null handling, encoding, and aggregation windows.
4. Set freshness, late-arrival, backfill, TTL, deletion, and cache invalidation semantics.
5. Track lineage from source through transformations to model versions; define schema compatibility and deprecation ownership.
6. Run parity, leakage, freshness, access-control, and deletion tests before publishing or changing a feature.

## Validation checklist
- Verify feature contracts and sensitivity classification.
- Verify point-in-time correctness and temporal leakage.
- Verify online/offline transformation parity and freshness.
- Verify lineage, schema evolution, and deletion.
- Verify late-data, null, backfill, and access tests.

## Guardrails
- Never permit future-data leakage, unreviewed sensitive feature exposure, or unverified parity.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
