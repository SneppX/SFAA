---
name: api-authorization-testing
description: Assess API object-level, function-level, and tenant-level authorization controls in an explicitly authorized test environment.
license: CC-BY-4.0
metadata:
  id: api-authorization-testing
  version: "0.1.0"
---

# API Authorization Testing

## Purpose
Evaluate whether API operations enforce authorization across users, roles, tenants, objects, and workflow states.

## Inputs
Require written authorization, route inventory, test accounts for intended roles, synthetic records, tenant boundaries, rate limits, and rules of engagement.

## Workflow
1. Map routes, methods, object identifiers, roles, and trust boundaries from documentation or approved captures.
2. Build an authorization matrix for anonymous, least-privilege, privileged, and cross-tenant identities.
3. Test object-level authorization only with records owned by test identities.
4. Test function-level authorization for administrative and sensitive operations.
5. Test tenant isolation, indirect references, relationship changes, and state-transition permissions.
6. Verify server-side enforcement; client-side hiding is not authorization.
7. Record sanitized evidence and retest fixes.

## Deliverables
Route inventory, role/action matrix, sanitized evidence, confirmed gaps, impact, remediation, and retest results.

## Safety boundaries
Do not access real customer data, enumerate production identifiers, alter destructive state, or exceed written scope. Stop if sensitive third-party data is exposed.
