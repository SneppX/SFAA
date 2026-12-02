---
name: data-quality-engineering
description: Design measurable data quality controls for pipelines and analytics products, including freshness, validity, completeness, and lineage.
license: CC-BY-4.0
metadata:
  id: data-quality-engineering
  version: "1.0.0"
---

# Data Quality Engineering

## Workflow
1. Identify data products, consumers, business-critical fields, owners, and downstream decisions.
2. Define quality dimensions: completeness, validity, uniqueness, consistency, timeliness, accuracy proxies, and referential integrity.
3. Convert requirements into executable checks with thresholds justified by impact and observed baselines.
4. Validate schemas and contracts at ingestion boundaries; distinguish hard failures from quarantinable records.
5. Track freshness, volume, distribution, null rates, duplicates, and key relationships.
6. Preserve lineage from source through transformations to published tables or features.
7. Route failures to accountable owners with affected partitions and reproducible diagnostics.
8. Add regression fixtures for incidents and verify recovery behavior.

## Engineering rules
- Do not silently drop or coerce invalid records.
- A passing schema check does not prove semantic accuracy.
- Protect sensitive fields in logs and diagnostic samples.
- Document seasonality and expected drift when setting thresholds.
- Separate source defects, transformation defects, and consumer expectation mismatches.

## Output
Document contracts, checks, thresholds, owners, lineage, alert routing, known limitations, and recovery procedures.
