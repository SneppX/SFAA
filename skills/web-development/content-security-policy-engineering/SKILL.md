---
name: content-security-policy-engineering
description: Deploy CSP with source inventory, nonces/hashes, report-only analysis, staged enforcement, and exception expiry.
license: CC-BY-4.0
metadata:
  id: content-security-policy-engineering
  version: "1.1.0"
---

# Content Security Policy Engineering

## Purpose
Deploy CSP with source inventory, nonces/hashes, report-only analysis, staged enforcement, and exception expiry.

## Workflow
1. Inventory script/style/image/font/connect/frame/worker/form sources, including inline and dynamic code.
2. Choose nonce/hash script authorization; ensure nonces are unpredictable, unique per response, and safe with caching.
3. Start report-only and collect sanitized violations; classify legitimate dependencies, extensions, and exploit attempts.
4. Define strict directives including object-src, base-uri, frame-ancestors, form-action, and trusted-types where appropriate.
5. Stage enforcement by route/cohort; monitor breakage and keep exceptions narrow, owned, and expiry-dated.
6. Add regression tests for headers, nonce propagation, third-party changes, bypasses, and incident rollback.

## Validation checklist
- Verify executable/resource source inventory.
- Verify nonce/hash authorization and cache correctness.
- Verify report-only violation analysis.
- Verify strict directives and expiring exceptions.
- Verify route-level regression and staged enforcement.

## Guardrails
- Avoid permanent wildcard and unsafe-inline shortcuts; CSP complements secure coding.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
