---
name: sql-query-optimization
description: Improve SQL query shape, access paths, indexing, and workload behavior while preserving query semantics.
license: CC-BY-4.0
metadata:
  id: sql-query-optimization
  version: "1.1.0"
---

# SQL Query Optimization

## Scope
This skill focuses on changing SQL and data-access design to improve workload performance. Use database query-plan analysis when the primary task is to interpret an existing execution plan and isolate its bottleneck.

## Workflow
1. Capture query semantics, schema constraints, data distribution, parameters, ordering, NULL behavior, transaction boundaries, and consumer expectations.
2. Identify expensive query patterns: non-sargable predicates, unnecessary projections, repeated round trips, N+1 access, unbounded pagination, and avoidable materialization.
3. Review statistics and existing indexes; design candidate indexes from predicate, join, ordering, and selectivity patterns while accounting for write amplification and storage.
4. Rewrite query structure or access patterns only when semantics remain equivalent; consider batching, keyset pagination, pre-aggregation, and prepared statements where appropriate.
5. Use execution plans to verify the effect of each change, but keep diagnosis separate from the optimization decision and record why the chosen rewrite fits the workload.
6. Benchmark representative data volumes, parameter distributions, concurrency, cache states, and transaction contention.
7. Run differential/result-equivalence tests, boundary cases, and workload regressions before recommending rollout.
8. Define staged deployment, monitoring, rollback, and index removal criteria for changes that increase write or storage cost.

## Validation checklist
- Verify result equivalence for NULLs, duplicates, ordering, pagination, and transaction semantics.
- Verify index selectivity, write amplification, storage, and maintenance cost.
- Verify performance across representative data distributions and concurrency.
- Verify no regression in lock duration, replication lag, or tail latency.

## Guardrails
- Do not optimize against tiny synthetic datasets alone.
- Do not add indexes without understanding write costs and existing access paths.
- Do not change query semantics silently to improve benchmark numbers.

## Output
Provide the query/access-pattern change, semantic equivalence evidence, before/after workload measurements, index trade-offs, and rollout/rollback plan.
