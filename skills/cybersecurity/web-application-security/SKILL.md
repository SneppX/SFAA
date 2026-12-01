---
name: web-application-security
description: Assess web application security across identity, sessions, input handling, browser boundaries, and deployment controls.
license: CC-BY-4.0
metadata:
  id: web-application-security
  version: "1.0.0"
---

# Web Application Security

## Workflow
1. Map routes, roles, data sensitivity, and trust boundaries.
2. Test authentication and authorization independently for every protected action.
3. Review CSRF, XSS, injection, SSRF, file upload, path traversal, and deserialization risks.
4. Check cookies, CORS, CSP, TLS, security headers, and session lifecycle.
5. Review secrets, dependency health, error disclosure, and audit logging.
6. Use safe tests only within explicitly authorized environments.
7. Prioritize findings by impact and verify fixes with regression tests.

## Rules
Do not treat client-side checks as authorization. Do not test systems outside the approved scope.
