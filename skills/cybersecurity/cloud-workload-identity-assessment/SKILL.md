---
name: cloud-workload-identity-assessment
description: Reviews workload identity federation, service identities, token trust conditions, and least-privilege boundaries in authorized cloud environments.
license: CC-BY-4.0
metadata:
  id: cloud-workload-identity-assessment
  version: "0.1.0"
---

# Cloud Workload Identity Assessment

## Purpose and scope

Assess how workloads obtain and use cloud identities across service accounts, OIDC federation, managed identities, and short-lived credentials. Use approved read-only configuration and audit evidence; do not retrieve live secret or token values.

## Prerequisites

- Explicit account, project, subscription, and cluster scope.
- Read-only policy and identity exports.
- Workload inventory, deployment context, and trust-provider details.
- Approved synthetic identities for controlled validation, if required.

## Inputs

- Issuer, subject, audience, and trust-policy configuration.
- Service accounts, roles, bindings, and workload annotations.
- Token lifetime, rotation, and revocation settings.
- Audit events and deployment pipeline identity configuration.

## Workflow

1. Map workloads to principals and identity providers.
2. Trace federation trust from workload claims through issuer, subject, audience, and provider conditions.
3. Calculate effective permissions, including inherited roles and cross-account trust.
4. Review token lifetime, refresh, revocation, audience restrictions, and identity reuse.
5. Inspect CI/CD, Kubernetes, and runtime bindings for privilege expansion or confused-deputy paths.
6. Correlate identity use with audit logs and expected workload behavior.
7. Prioritize excessive trust, stale identities, wildcard conditions, and broad service roles.
8. Propose least-privilege policy changes with staged rollout and rollback.

## Safety boundaries

Never collect token contents, private keys, or secret values. Do not assume unapproved roles, impersonate workloads, or modify live IAM. Use synthetic test principals and request approval for any active validation.

## Deliverables

- Workload-to-principal inventory.
- Federation trust map and effective-permission summary.
- Evidence-backed findings with blast radius and confidence.
- Policy-level remediation, rollout checks, and residual risk.

## Quality checks

Recommendations must identify the exact trust condition or permission involved and preserve required workload behavior. Separate confirmed effective access from hypothetical privilege paths.

## Boundary with cloud identity security review

This workflow is specifically about machine/workload identity: federation providers, managed identities, service accounts, token claims and lifetimes, and workload-to-principal bindings. It does not replace an estate-wide review of human identities, privileged role governance, MFA, access reviews, or break-glass controls; use `cloud-identity-security-review` for that broader IAM assessment.
