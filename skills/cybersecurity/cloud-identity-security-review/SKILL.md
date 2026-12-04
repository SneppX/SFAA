---
name: cloud-identity-security-review
description: Review cloud identity architecture, role assignments, federation, service identities, and privilege boundaries for excessive access.
license: CC-BY-4.0
metadata:
  id: cloud-identity-security-review
  version: "0.1.0"
---

# Cloud Identity Security Review

## Purpose
Identify excessive privilege and weak identity boundaries across cloud accounts, projects, subscriptions, workloads, and federated identities.

## Inputs
Use authorized read-only exports of IAM policies, role bindings, trust relationships, service identities, workload identity configuration, and audit events.

## Workflow
1. Inventory human identities, groups, service identities, workloads, and external federation providers.
2. Map principals to roles, resources, conditions, trust policies, and effective permissions.
3. Identify wildcard permissions, privilege escalation paths, stale identities, long-lived credentials, and cross-account trust.
4. Review MFA, phishing-resistant authentication, break-glass controls, session duration, and access reviews.
5. Check workload identity and secretless authentication adoption.
6. Prioritize findings by effective blast radius and exploitability.
7. Recommend least-privilege changes with rollback and verification steps.

## Deliverables
Identity inventory, privilege graph, prioritized findings, policy examples, and remediation validation plan.

## Safety boundaries
Use read-only access by default. Never retrieve secret values, assume roles beyond scope, modify IAM policies, or disable identity controls.

## Boundary with workload identity assessment

This workflow covers the broader cloud identity estate: human and group principals, service identities, role assignments, privileged access, stale identities, break-glass controls, and cross-account privilege. Use `cloud-workload-identity-assessment` when the primary question is the protocol-level trust of workload federation, issuer/subject/audience claims, token lifecycle, and workload-to-principal bindings.
