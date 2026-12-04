---
name: cloud-identity-federation
description: Design workload and human identity federation across cloud providers and external identity authorities with bounded trust and auditable claims.
license: CC-BY-4.0
metadata:
  id: cloud-identity-federation
  version: "1.0.0"
---

# Cloud Identity Federation

## Workflow

1. Inventory principals, issuers, audiences, trust relationships, and token lifetimes.
2. Define issuer and subject constraints using immutable workload or tenant identifiers.
3. Restrict audiences and claims to the smallest resource and action scope.
4. Set short-lived credentials and remove long-lived shared secrets where federation is supported.
5. Validate signature algorithms, key rotation, clock skew, and issuer metadata failure behavior.
6. Test confused-deputy, audience substitution, subject spoofing, and cross-tenant trust cases.
7. Monitor issuance, exchange, denial, and revocation events with owner attribution.

## Failure modes and controls

- Never trust wildcard subjects or audiences for privileged workloads.
- Do not assume identity federation alone provides authorization; enforce resource-side policy.

## Deliverables

- Trust policy and claim mapping
- Negative security test matrix
- Rotation, revocation, and audit plan

## Quality gate

The work is complete only when assumptions, scope, evidence, and limitations are explicit and another reviewer can reproduce the key conclusions.
