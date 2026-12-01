---
name: sql-query-optimization
description: Improve SQL query performance using query plans, indexes, statistics, and workload-aware measurement.
license: CC-BY-4.0
metadata:
  id: sql-query-optimization
  version: "1.0.0"
---

# SQL Query Optimization

1. Capture query text, parameters, database version, schema, indexes, and workload.
2. Inspect actual execution plans and row-estimate accuracy.
3. Identify scans, joins, sorts, spills, lock waits, and repeated work.
4. Check statistics freshness and index selectivity before adding indexes.
5. Rewrite queries only when semantics remain identical.
6. Benchmark representative data volumes and concurrency.
7. Evaluate write amplification and storage cost of new indexes.
8. Verify with production-safe read-only plans where possible.

Avoid optimizing against tiny synthetic datasets alone or adding indexes without understanding write costs.
