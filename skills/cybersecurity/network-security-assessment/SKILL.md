---
name: network-security-assessment
description: Plan and conduct scoped, authorized network security assessments with asset inventory, configuration review, safe validation, evidence capture, and remediation guidance.
license: CC-BY-4.0
metadata:
  id: network-security-assessment
  version: "0.1.0"
---

# Network Security Assessment

## Authorization and scope
Confirm asset ownership, address ranges, maintenance windows, permitted protocols, rate limits, and excluded systems. Without explicit authorization, perform only architecture and configuration review on supplied material.

## Workflow
1. Build an asset and trust-boundary inventory from approved sources.
2. Review segmentation, ingress and egress controls, exposed management planes, DNS, routing, VPN, firewall policy, and secure remote administration.
3. Identify protocol and service versions from approved inventory; validate configuration against vendor guidance and relevant standards.
4. Use non-disruptive verification and avoid broad or high-rate probing. Do not assume a service is vulnerable based only on a banner.
5. Correlate observations with logs and configuration evidence.
6. Prioritize remediation by exploitability, exposure, business impact, and compensating controls.

## Deliverables
Create an asset scope, network diagram or trust-boundary summary, evidence-backed findings, prioritized remediation plan, and retest criteria.

## Safety boundaries
No denial-of-service, credential attacks, lateral movement, persistence, stealth, or scanning outside the approved ranges. Stop immediately if service stability is affected.
