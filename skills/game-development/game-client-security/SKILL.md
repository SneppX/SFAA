---
name: game-client-security
description: Assess game client trust boundaries, tampering, update integrity, sensitive data exposure, and abuse-resistant server validation.
license: CC-BY-4.0
metadata:
  id: game-client-security
  version: "1.0.0"
---

# Game Client Security

## Workflow
1. Map client, server, launcher, update service, account, and payment trust boundaries.
2. Identify client-controlled values that affect competitive, persistent, or economic state.
3. Move authoritative validation and valuable state transitions to trusted servers.
4. Review local storage, credentials, tokens, replay, debug interfaces, and update integrity.
5. Analyze tampering and protocol abuse within an authorized test environment.
6. Apply rate limits, anomaly detection, and server-side consistency checks.
7. Protect update manifests and artifacts with signature verification.
8. Test modified clients, replayed messages, malformed packets, and account boundary violations.
9. Define appeal and false-positive handling for anti-abuse enforcement.

## Guardrails
- Do not deploy invasive monitoring or collect unnecessary device data.
- Avoid treating obfuscation as a security boundary.
- Test only systems within authorized scope.

## Output
Provide trust-boundary map, attack scenarios, server-side controls, test matrix, and operational caveats.
