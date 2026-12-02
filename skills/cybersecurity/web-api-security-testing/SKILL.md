---
name: web-api-security-testing
description: Assess owned web applications and APIs for authentication, authorization, input validation, session, transport, and business-logic weaknesses using non-destructive checks.
license: CC-BY-4.0
metadata:
  id: web-api-security-testing
  version: "0.1.0"
---

# Web and API Security Testing

## Scope and authorization
Work only on applications and APIs owned by the requester or explicitly covered by written authorization. Establish hosts, accounts, data boundaries, allowed test windows, rate limits, and prohibited actions. If scope is unclear, restrict work to supplied source code and documentation.

## Assessment workflow
1. Inventory routes, API versions, trust boundaries, identities, sensitive operations, and data classifications.
2. Review authentication, authorization at object and function level, session lifecycle, token validation, CORS, CSRF, input handling, serialization, error behavior, rate limiting, and audit logging.
3. Inspect OpenAPI or equivalent contracts and compare documented behavior with implementation.
4. Use safe test accounts and synthetic records. Prefer static review and low-impact checks; avoid destructive payloads and production data mutation.
5. Record reproducible evidence, preconditions, impact, confidence, and severity rationale for each finding.
6. Recommend least-privilege fixes and regression tests, then retest within the approved scope.

## Deliverables
Provide scope, assets, methods, findings, evidence references, severity rationale, remediation, retest status, and limitations. Separate confirmed issues from hypotheses.

## Safety boundaries
Never access another user's data, harvest credentials, bypass authorization on third-party systems, degrade service, or retain sensitive data. Stop when a test exceeds the approved scope.
