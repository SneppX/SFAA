---
name: gitops-delivery
description: Design Git-based deployment workflows with declarative state, reconciliation, promotion controls, and rollback.
license: CC-BY-4.0
metadata:
  id: gitops-delivery
  version: "1.0.0"
---

# GitOps Delivery

## Workflow
1. Define the source of truth for application and infrastructure configuration.
2. Separate application source, environment overlays, and secret references.
3. Define reconciliation ownership, sync policy, health checks, and drift behavior.
4. Pin deployment artifacts by immutable digest rather than mutable tags.
5. Apply least-privilege controller permissions and namespace boundaries.
6. Gate promotion on tests, policy checks, and environment health.
7. Define progressive delivery, pause conditions, and rollback semantics.
8. Protect repository changes with review, provenance, and branch policy appropriate to the project.
9. Test controller outage, bad configuration, secret rotation, and partial rollout.

## Guardrails
- Do not store plaintext secrets in Git.
- Avoid unrestricted cluster-admin permissions for reconciliation controllers.
- Do not assume reverting Git automatically reverses stateful data migrations.

## Output
Provide repository layout, reconciliation model, permission matrix, promotion gates, rollback plan, and operational tests.
