---
name: kubernetes-scheduling-analysis
description: Analyze pod placement, requests, affinity, topology spread, autoscaling, fragmentation, and node-loss capacity.
license: CC-BY-4.0
metadata:
  id: kubernetes-scheduling-analysis
  version: "1.1.0"
---

# Kubernetes Scheduling Analysis

## Purpose
Analyze pod placement, requests, affinity, topology spread, autoscaling, fragmentation, and node-loss capacity.

## Workflow
1. Capture pod events, scheduler decisions, requests/limits, node allocatable resources, taints, tolerations, and autoscaler state.
2. Classify pending reasons: CPU/memory, affinity, topology spread, taints, PVC, quota, or admission failure.
3. Compare requested resources with observed usage; account for daemonsets, reservations, fragmentation, and bin-packing.
4. Inspect affinity, anti-affinity, topology spread, priority/preemption, and zone constraints for contradictions.
5. Model node/zone loss plus autoscaler delay; verify disruption budgets and capacity during drain/rebalance.
6. Recommend scoped changes and validate placement under burst and failure scenarios.

## Validation checklist
- Verify scheduler events and unschedulable reasons.
- Verify requests, allocatable capacity, and fragmentation.
- Verify affinity, topology spread, taints, and PVC constraints.
- Verify autoscaler delay and node/zone loss.
- Verify availability-preserving placement changes.

## Guardrails
- Do not disable disruption budgets, resource requests, or placement safeguards as a blanket fix.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
