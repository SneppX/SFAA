---
name: cloud-disaster-recovery-engineering
description: Design recovery around RTO/RPO, identity, DNS, data dependencies, failback, and tested exercises.
license: CC-BY-4.0
metadata:
  id: cloud-disaster-recovery-engineering
  version: "1.1.0"
---

# Cloud Disaster Recovery Engineering

## Purpose
Design recovery around RTO/RPO, identity, DNS, data dependencies, failback, and tested exercises.

## Workflow
1. Inventory critical services, dependency graph, data stores, identity, DNS, secrets, external providers, and owners.
2. Set service-specific RTO/RPO from business impact; distinguish backup retention, replication lag, and recoverable transaction point.
3. Design recovery ordering, identity paths, routes, DNS/registrar access, and capacity reservation.
4. Define immutable backup/restore controls, encryption/key access, integrity checks, and isolation from compromised credentials.
5. Run tabletop and isolated restore/failover exercises; measure recovery time, data loss, dependency gaps, and operator decisions.
6. Define failback, split-brain prevention, reconciliation, evidence retention, and approval gates.

## Validation checklist
- Verify business RTO/RPO and recovery objectives.
- Verify identity, DNS, key, data, and third-party dependencies.
- Verify immutable backups and isolated restore paths.
- Verify measured recovery exercises.
- Verify split-brain prevention, failback, and approval.

## Guardrails
- No production failover, destructive restore, or regional cutover without explicit authorization and coordination.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
