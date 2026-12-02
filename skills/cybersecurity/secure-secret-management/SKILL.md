---
name: secure-secret-management
description: Design secret storage, access, rotation, auditing, and incident response while minimizing credential exposure.
license: CC-BY-4.0
metadata:
  id: secure-secret-management
  version: "1.0.0"
---

# Secure Secret Management

## Workflow
1. Inventory secrets, owners, consumers, environments, privilege, and expiration requirements.
2. Classify credentials by impact and identify where they are stored, transmitted, cached, and logged.
3. Select managed secret storage or hardware-backed protection appropriate to the threat model.
4. Apply least privilege, workload identity, short-lived credentials, and scoped access.
5. Define rotation, revocation, break-glass, and service recovery procedures.
6. Scan repositories, build artifacts, logs, and configuration for accidental exposure.
7. Audit secret access and alert on unusual retrieval patterns.
8. Test rotation and revocation without exposing secret values.
9. Revoke and replace credentials promptly after suspected compromise.

## Guardrails
- Never commit secrets or paste them into diagnostics.
- Do not rely on obscurity or base64 encoding as protection.
- Avoid shared long-lived credentials where workload identity is available.

## Output
Provide secret inventory, storage model, access matrix, rotation plan, audit controls, and incident procedure.
