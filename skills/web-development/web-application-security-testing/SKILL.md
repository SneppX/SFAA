---
name: web-application-security-testing
description: Plan authorized application-layer security tests for authentication, authorization, input handling, session boundaries, and business logic.
license: CC-BY-4.0
metadata:
  id: web-application-security-testing
  version: "1.0.0"
---

# Web Application Security Testing

## Workflow

1. Confirm written scope, test accounts, allowed methods, and prohibited targets.
2. Map entry points, trust boundaries, roles, sensitive objects, and state transitions.
3. Test authentication, session lifecycle, and object/function authorization with synthetic data.
4. Probe input validation, output encoding, deserialization, file handling, and SSRF boundaries within scope.
5. Test CSRF, CORS, clickjacking, cache isolation, and security-header behavior.
6. Verify findings with minimal reproducible requests and assess exploit preconditions.
7. Provide severity, remediation, regression tests, and retest evidence.

## Failure modes and controls

- Do not test systems outside explicit authorization or access real customer data.
- Avoid destructive payloads and preserve evidence without collecting secrets.

## Deliverables

- Scope and test plan
- Reproducible findings with safe evidence
- Remediation and regression checklist

## Quality gate

The work is complete only when assumptions, scope, evidence, and limitations are explicit and another reviewer can reproduce the key conclusions.
