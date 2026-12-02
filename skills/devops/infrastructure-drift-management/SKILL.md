---
name: infrastructure-drift-management
description: Detect and remediate differences between declared infrastructure and deployed state with safe plans and auditable change control.
license: CC-BY-4.0
metadata:
  id: infrastructure-drift-management
  version: "1.0.0"
---

# Infrastructure Drift Management

## Workflow
1. Identify authoritative infrastructure definitions, workspaces, environments, and ownership.
2. Establish a trusted state snapshot and detect out-of-band changes.
3. Classify drift as intentional emergency change, manual configuration, provider normalization, or unexpected mutation.
4. Compare planned and actual resources with sensitive values redacted.
5. Assess blast radius, dependencies, and data-loss risk before remediation.
6. Prefer reconciling code to approved reality or restoring declared state through reviewed plans.
7. Require human approval for destructive or replacement operations.
8. Record drift cause, decision, remediation, and follow-up guardrail.
9. Add scheduled drift detection and alert ownership.

## Guardrails
- Never apply a destructive plan automatically to resolve unexplained drift.
- Do not expose state files or secrets in logs.
- Avoid concurrent state mutations and stale plans.

## Output
Provide drift inventory, classification, impact assessment, reviewed remediation plan, approvals, and prevention controls.
