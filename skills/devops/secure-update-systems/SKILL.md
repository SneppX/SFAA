---
name: secure-update-systems
description: Design verifiable update pipelines resistant to tampering, rollback, freeze, replay, and compromised signing infrastructure.
license: CC-BY-4.0
metadata:
  id: secure-update-systems
  version: "1.0.0"
---

# Secure Update Systems

## Workflow
1. Define assets, trust boundaries, channels, and recovery objectives
2. separate build provenance, release authorization, metadata signing, and client verification
3. define metadata roles, thresholds, expiry, and key rotation
4. bind artifacts to hashes, versions, and platforms
5. fail closed on invalid trust data
6. prevent rollback and freeze attacks
7. design key compromise recovery and revocation
8. test interruption, replay, downgrade, and substitution
9. stage rollout with health gates
10. audit metadata and client verification.

## Guardrails
- Never embed signing keys in clients or source repositories.
- Never install unverified artifacts or silently downgrade.

## Output
A threat model, metadata and key-role design, client verification requirements, update state machine, adversarial tests, and recovery plan.
