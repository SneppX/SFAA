---
name: data-lineage-and-provenance
description: Track dataset origin, transformations, ownership, privacy, completeness, and downstream impact.
license: CC-BY-4.0
metadata:
  id: data-lineage-and-provenance
  version: "1.1.0"
---

# Data Lineage and Provenance

## Purpose
Track dataset origin, transformations, ownership, privacy, completeness, and downstream impact.

## Workflow
1. Inventory data products, source systems, owners, schemas, sensitivity, retention, and downstream consumers.
2. Represent lineage as versioned edges between datasets, jobs, transformations, models, and reports with run IDs.
3. Capture transformation code/version, parameters, input snapshots, timestamps, schema changes, and quality results.
4. Track field-level lineage where needed for privacy/regulatory impact without copying sensitive values.
5. Define freshness, completeness, schema compatibility, ownership, and lineage coverage metrics with alerts.
6. Trace incorrect output backward to source and forward to consumers; document remediation and replay boundaries.

## Validation checklist
- Verify versioned lineage edges across data and transformations.
- Verify code, parameters, input snapshots, and run provenance.
- Verify field-level sensitivity and downstream impact.
- Verify freshness, completeness, schema, and ownership.
- Verify backward/forward impact analysis.

## Guardrails
- Do not expose restricted values or claim complete lineage while critical paths remain untracked.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
