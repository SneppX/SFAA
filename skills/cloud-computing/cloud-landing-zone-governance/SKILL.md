---
name: cloud-landing-zone-governance
description: Design multi-account boundaries, federation, least privilege, network guardrails, audit, and drift controls.
license: CC-BY-4.0
metadata:
  id: cloud-landing-zone-governance
  version: "1.1.0"
---

# Cloud Landing Zone Governance

## Purpose
Design multi-account boundaries, federation, least privilege, network guardrails, audit, and drift controls.

## Workflow
1. Classify workloads/environments; define account boundaries, ownership, and separation of duties.
2. Design federation and workload identity with short-lived credentials, scoped trust, break-glass controls, and MFA.
3. Define organization policy guardrails, permitted regions/services, network segmentation, egress, and centralized logging.
4. Create least-privilege roles and permission boundaries; test effective permissions and cross-account denials.
5. Provision declaratively with policy-as-code, drift detection, exception expiry, and auditable change ownership.
6. Define onboarding, account vending, incident response, audit retention, and access recertification.

## Validation checklist
- Verify account and environment boundaries.
- Verify federated human/workload identity.
- Verify policy guardrails, network segmentation, and audit.
- Verify least-privilege and negative authorization tests.
- Verify drift, exception expiry, and lifecycle governance.

## Guardrails
- No shared administrator credentials, untracked exceptions, or broad cross-account trust.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
