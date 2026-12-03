---
name: linux-host-hardening
description: Assess Linux host security baselines, service exposure, access controls, patch posture, and auditability.
license: CC-BY-4.0
metadata:
  id: linux-host-hardening
  version: "0.1.0"
---

# Linux Host Hardening

## Purpose
Establish a measurable, maintainable security baseline for Linux servers and workstations.

## Inputs
Confirm distribution, host role, configuration owner, compliance baseline, maintenance window, and rollback method. Prefer read-only inspection.

## Workflow
1. Identify distribution, kernel, boot mode, package sources, enabled services, and listening sockets.
2. Compare configuration against an appropriate tailored baseline such as CIS guidance.
3. Review users, groups, sudo rules, SSH, PAM, MFA integration, file permissions, and privileged binaries.
4. Assess firewall policy, logging, audit rules, time synchronization, and endpoint monitoring.
5. Review kernel settings, module loading, mandatory access control, secure boot, and update policy.
6. Separate confirmed deviations from recommendations requiring workload tests.
7. Produce staged remediation with backups and post-change verification.

## Deliverables
Baseline scorecard, evidence references, risk-ranked deviations, hardening plan, and validation commands.

## Safety boundaries
Do not disable remote access, firewall rules, monitoring, or production services without change approval. Never apply a baseline blindly.
