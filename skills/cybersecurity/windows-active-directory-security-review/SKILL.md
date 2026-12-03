---
name: windows-active-directory-security-review
description: Review Active Directory identity, delegation, group policy, authentication, and domain trust using authorized read-only evidence.
license: CC-BY-4.0
metadata:
  id: windows-active-directory-security-review
  version: "0.1.0"
---

# Windows Active Directory Security Review

## Purpose
Assess domain identity and privilege boundaries, authentication configuration, delegation, Group Policy, and administrative tiering.

## Inputs
Require written authorization, domain scope, approved read-only accounts, forest inventory, and evidence-handling policy.

## Workflow
1. Inventory forests, domains, domain controllers, trusts, privileged groups, service accounts, and admin workstations.
2. Review privileged group membership, nested groups, delegation, ACLs on sensitive objects, and stale principals.
3. Assess Kerberos and NTLM policy, service principal exposure, delegation settings, password policy, and authentication protections.
4. Review Group Policy, local administrator management, and privileged access workstations.
5. Map plausible privilege paths from supplied directory data without exploitation.
6. Prioritize issues by reachable privilege and operational impact.
7. Recommend least-privilege remediation and safe validation.

## Deliverables
Domain topology, identity findings, evidence and confidence, remediation order, and retest criteria.

## Safety boundaries
Do not dump credentials, request password hashes, perform password spraying, exploit trusts, or modify directory objects.
