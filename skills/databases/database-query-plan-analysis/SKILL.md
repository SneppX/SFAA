---
name: database-query-plan-analysis
description: Diagnose database query performance using execution plans, cardinality estimates, indexes, and workload-aware measurements.
license: CC-BY-4.0
metadata:
  id: database-query-plan-analysis
  version: "1.0.0"
---

# Database Query Plan Analysis

## Workflow
1. Capture the exact query, schema, indexes, database version, parameter values, and relevant workload context.
2. Obtain a representative execution plan using safe read-only analysis where possible.
3. Compare estimated and actual row counts at each major plan node.
4. Inspect scans, joins, sorts, spills, filters, partition pruning, and repeated loops.
5. Check index selectivity and write/storage costs before recommending new indexes.
6. Separate cold-cache, warm-cache, and concurrency effects.
7. Benchmark changes with representative data and controlled conditions.
8. Verify result equivalence and monitor regressions after deployment.

## Guardrails
- Do not run expensive or locking analysis against production without approval.
- Never recommend indexes from query text alone; inspect selectivity and workload trade-offs.
- Avoid presenting one execution as a stable latency baseline.

## Output
Provide plan evidence, bottleneck hypothesis, candidate changes, expected trade-offs, benchmark method, and rollback criteria.
