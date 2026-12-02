---
name: mobile-app-security
description: Review mobile application security across storage, transport, authentication, platform permissions, deep links, and build artifacts.
license: CC-BY-4.0
metadata:
  id: mobile-app-security
  version: "1.0.0"
---

# Mobile App Security

## Workflow
1. Identify platforms, app architecture, trust boundaries, sensitive data, and threat actors.
2. Review local storage, backups, logs, screenshots, clipboard, and account switching.
3. Validate transport security, certificate handling, and API authorization.
4. Inspect permissions, exported components, deep links, intents, and inter-app communication.
5. Review authentication, session lifecycle, biometric integration, and device binding assumptions.
6. Inspect build artifacts for secrets, debug settings, signing weaknesses, and dependency risks.
7. Test tampering, replay, insecure local state, and authorization failures within an authorized test environment.
8. Define secure update, revocation, and incident response procedures.
9. Document platform-specific limitations.

## Guardrails
- Test only applications and devices within authorized scope.
- Never include real credentials or personal data in reports.
- Do not rely on client-side checks as the only authorization boundary.

## Output
Provide threat model, findings with evidence, severity rationale, remediation, test cases, and limitations.
