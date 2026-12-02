---
name: api-idempotency-design
description: Define key scope, principal binding, request fingerprints, concurrent duplicates, atomic results, and retry semantics.
license: CC-BY-4.0
metadata:
  id: api-idempotency-design
  version: "1.1.0"
---

# API Idempotency Design

## Purpose
Define key scope, principal binding, request fingerprints, concurrent duplicates, atomic results, and retry semantics.

## Workflow
1. Define operation scope, principal/tenant binding, retention, key entropy, and operations safe to deduplicate.
2. Canonicalize request semantics and fingerprint method, resource, relevant headers, and normalized body; exclude volatile fields.
3. Model in-progress, completed, failed/retryable, and expired states; define concurrent same-key behavior.
4. Persist key, principal, fingerprint, status, and result atomically with the business side effect or transactional outbox.
5. Specify mismatch response for same key/different payload, response replay, expiration, storage growth, and failure recovery.
6. Test duplicate races, timeout after commit, process crash, cross-tenant reuse, and partial failure retries.

## Validation checklist
- Verify key scope, principal binding, and retention.
- Verify canonical request fingerprints and mismatch behavior.
- Verify concurrent duplicate/in-progress semantics.
- Verify atomic business side effect and idempotency record.
- Verify retry, crash, and tenant-isolation tests.

## Guardrails
- Idempotency keys are not authorization; never return stored responses across principals or changed request semantics.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
