---
name: cloud-iam-architecture
description: Design least-privilege cloud identity and access management for human users, workloads, federation, and emergency operations.
license: CC-BY-4.0
metadata:
  id: cloud-iam-architecture
  version: "1.0.0"
---

# Cloud IAM Architecture

## Workflow
1. Inventory principals, workloads, trust boundaries, resources, data classes, and administrative paths.
2. Prefer federated human identity and short-lived workload identity over static credentials.
3. Separate authentication, authorization, role assumption, and resource-level policy decisions.
4. Define roles around bounded responsibilities with explicit ownership and lifecycle.
5. Apply least privilege using resource scope, conditions, session limits, and deny boundaries.
6. Model cross-account trust in both directions and verify who can assume each role.
7. Design break-glass access with strong authentication, time limits, alerting, and independent review.
8. Enable audit trails for policy changes, privilege escalation, and sensitive access.
9. Test allowed and denied actions, including confused-deputy and privilege-escalation paths.
10. Review access periodically and remove expired identities and responsibilities.

## Guardrails
- Never publish credentials or broaden permissions just to make a deployment pass.
- Treat wildcard principals, actions, and unrestricted role assumption as high-risk exceptions.
- Do not claim least privilege from policy syntax alone; verify effective permissions.
- Keep emergency access separate from routine operator roles.

## Output
A principal inventory, trust diagram, role matrix, policy rationale, negative-test plan, audit requirements, and access-review schedule.
