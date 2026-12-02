---
name: api-authentication-design
description: Design secure API authentication and authorization flows with explicit trust boundaries, token lifecycle, scopes, and abuse controls.
license: CC-BY-4.0
metadata:
  id: api-authentication-design
  version: "1.0.0"
---

# API Authentication Design

## Workflow
1. Map clients, identities, resources, trust boundaries, and threat actors.
2. Distinguish authentication from authorization.
3. Select a suitable protocol and credential type for each client class; document rationale.
4. Define token issuance, audience, issuer, expiry, rotation, revocation, and key management.
5. Enforce authorization server-side on every protected operation and object access.
6. Apply least privilege through scopes, roles, resource ownership, and tenant boundaries.
7. Protect credentials in transit and at rest; redact tokens from logs, traces, URLs, and errors.
8. Add rate limits, abuse detection, replay protections, and safe error behavior.
9. Test expired, wrong-audience, wrong-issuer, revoked, malformed, over-scoped, cross-tenant, and missing credentials.
10. Document key rotation, incident response, and migration.

## Guardrails
- Do not invent cryptographic protocols or custom token formats without a compelling reviewed requirement.
- A valid token does not authorize every resource.
- Never log secrets or weaken verification to make tests pass.

## Output
Provide flow diagrams, trust boundaries, protocol choices, authorization matrix, threat analysis, tests, and operations.
