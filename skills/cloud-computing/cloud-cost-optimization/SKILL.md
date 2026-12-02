---
name: cloud-cost-optimization
description: Analyze cloud spending and reduce waste while preserving reliability, security, and service-level objectives.
license: CC-BY-4.0
metadata:
  id: cloud-cost-optimization
  version: "1.0.0"
---

# Cloud Cost Optimization

## Workflow
1. Establish account scope, billing period, currency, workload ownership, and environment boundaries.
2. Normalize spend by service, region, team, workload, and business unit; separate recurring baseline from one-off charges.
3. Correlate cost changes with traffic, deployments, capacity, retention, and pricing changes.
4. Identify candidates such as idle compute, unattached storage, stale snapshots, oversized databases, unnecessary data transfer, and unused commitments.
5. Quantify each recommendation using measured utilization and current pricing. State assumptions and confidence.
6. Rank opportunities by net savings, effort, risk, reversibility, and operational impact.
7. Recommend budgets, anomaly alerts, ownership tags, lifecycle policies, and recurring reviews.
8. Validate changes against latency, availability, durability, security, and recovery objectives.

## Decision rules
- Never delete resources based only on low utilization; verify ownership, dependencies, retention, and recovery requirements.
- Model commitment discounts against realistic sustained demand and exit constraints.
- Include egress, support, licensing, and operational labor where material.
- Prefer reversible experiments over broad production changes.

## Output
Provide a ranked opportunity register with evidence, savings range, assumptions, effort, risks, owner, and verification metric. Never claim realized savings until billing data confirms them.
