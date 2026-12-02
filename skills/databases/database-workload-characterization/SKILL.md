---
name: database-workload-characterization
description: Profile query fingerprints, workload classes, concurrency, skew, resource use, and safe replay.
license: CC-BY-4.0
metadata:
  id: database-workload-characterization
  version: "1.1.0"
---

# Database Workload Characterization

## Purpose
Profile query fingerprints, workload classes, concurrency, skew, resource use, and safe replay.

## Workflow
1. Define the decision and choose an observation window covering normal, peak, and batch periods.
2. Collect normalized query fingerprints, counts, latency histograms, rows examined/returned, lock waits, cache behavior, and resource attribution.
3. Classify reads/writes, scans, joins, transactions, tenant skew, burstiness, and concurrency; redact literal values.
4. Rank workload by total cost and user impact, not only worst single-query latency; identify correlated query families.
5. Build sanitized replay/synthetic workload preserving distributions and concurrency while removing credentials and personal data.
6. Recommend tuning with before/after workload mix, resource cost, and regression guardrails.

## Validation checklist
- Verify privacy-safe query fingerprints.
- Verify frequency, concurrency, skew, and aggregate resource cost.
- Verify dominant query families and contention.
- Verify sanitized replay and representative synthetic workloads.
- Verify impact-based tuning prioritization.

## Guardrails
- Never collect sensitive bind values or replay production writes without explicit authorization and sanitization.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
