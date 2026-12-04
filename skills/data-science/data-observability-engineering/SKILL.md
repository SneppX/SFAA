---
name: data-observability-engineering
description: Build operational visibility for data pipelines using freshness, volume, schema, distribution, lineage, and ownership signals.
license: CC-BY-4.0
metadata:
  id: data-observability-engineering
  version: "1.0.0"
---

# Data Observability Engineering

## Workflow

1. Map critical datasets, producers, consumers, SLAs, and business owners.
2. Define freshness, volume, schema, distribution, and lineage expectations per dataset.
3. Instrument ingestion and transformation boundaries with run IDs and source watermarks.
4. Detect schema drift, missing partitions, duplicates, null spikes, and distribution shifts.
5. Route alerts by dataset ownership and impact rather than sending generic pipeline failures.
6. Trace downstream blast radius and distinguish source defects from transformation defects.
7. Review alert precision, data quality incidents, and recovery objectives continuously.

## Failure modes and controls

- Do not log raw sensitive rows or identifiers to diagnose data quality.
- Avoid alerts without an owner, severity, and actionable remediation path.

## Deliverables

- Dataset observability contract
- Freshness, volume, schema, and distribution checks
- Ownership-aware alert and incident runbooks

## Quality gate

The work is complete only when evidence, assumptions, evaluation boundaries, and residual risks are explicit and independently reviewable.
