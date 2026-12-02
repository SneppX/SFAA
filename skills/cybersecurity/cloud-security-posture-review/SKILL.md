---
name: cloud-security-posture-review
description: Review cloud identity, network boundaries, storage exposure, logging, encryption, workload configuration, and governance against documented security baselines.
license: CC-BY-4.0
metadata:
  id: cloud-security-posture-review
  version: "0.1.0"
---

# Cloud Security Posture Review

## Scope
Identify the cloud provider, accounts or subscriptions, regions, workload owners, data classifications, compliance requirements, and read-only access available. Prefer exported configuration and read-only APIs.

## Review workflow
1. Examine identity federation, privileged roles, service identities, MFA, key rotation, and separation of duties.
2. Review public exposure of object storage, databases, management endpoints, and load balancers.
3. Assess network segmentation, private connectivity, egress restrictions, encryption, key ownership, and secret storage.
4. Verify audit logging, alert coverage, retention, immutable evidence, backup protections, and recovery testing.
5. Review workload images, patch posture, metadata-service controls, policy-as-code, and configuration drift.
6. Map each finding to provider guidance and a concrete least-privilege remediation.

## Deliverables
Provide scope, evidence sources, misconfiguration findings, risk rationale, safe remediation steps, and validation criteria.

## Safety boundaries
Do not change cloud resources, rotate keys, delete data, enumerate unrelated tenants, or access customer data unless separately authorized. Redact account identifiers and secrets from reports.
