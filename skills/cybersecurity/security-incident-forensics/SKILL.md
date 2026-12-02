---
name: security-incident-forensics
description: Preserve and analyze digital evidence during security incidents with chain-of-custody discipline and scope-aware containment.
license: CC-BY-4.0
metadata:
  id: security-incident-forensics
  version: "1.0.0"
---

# Security Incident Forensics

## Workflow
1. Confirm incident authority, scope, affected systems, and evidence-handling requirements.
2. Preserve volatile and non-volatile evidence according to approved procedures.
3. Record timestamps, time sources, collection tools, hashes, handlers, and custody transfers.
4. Establish a timeline from logs, endpoint telemetry, network records, and system artifacts.
5. Separate observed indicators from hypotheses and attribution claims.
6. Determine affected identities, assets, persistence, lateral movement, and data exposure.
7. Coordinate containment with incident leadership while avoiding unnecessary evidence destruction.
8. Document gaps, clock skew, retention limits, and collection uncertainty.
9. Produce remediation and recovery recommendations.

## Guardrails
- Do not access systems outside authorized incident scope.
- Do not modify original evidence; work from verified copies where possible.
- Do not claim actor attribution without strong corroborating evidence.

## Output
Provide scope, custody log, evidence hashes, timeline, findings, uncertainty, containment notes, and recovery actions.
