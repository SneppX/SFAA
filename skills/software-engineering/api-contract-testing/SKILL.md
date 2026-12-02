---
name: api-contract-testing
description: Verify API compatibility across producers and consumers with explicit schemas, consumer expectations, and versioned regression tests.
license: CC-BY-4.0
metadata:
  id: api-contract-testing
  version: "1.0.0"
---

# API Contract Testing

## Workflow
1. Identify API producers, consumers, versions, and compatibility expectations.
2. Capture request, response, error, authentication, and pagination contracts.
3. Define schemas and behavioral invariants, including optional fields and null semantics.
4. Add provider validation and consumer-driven expectations where appropriate.
5. Test backward and forward compatibility for additive, breaking, and ambiguous changes.
6. Verify error codes, rate-limit behavior, idempotency, and authorization boundaries.
7. Run contracts in CI against representative provider implementations.
8. Version contracts and define deprecation and migration windows.
9. Investigate failures with a minimal reproducible request and response.

## Guardrails
- A schema match does not prove behavioral compatibility.
- Do not publish breaking changes without a migration plan.
- Never embed production credentials or customer payloads in fixtures.

## Output
Provide contract files, compatibility matrix, CI strategy, migration policy, and failing-case examples.
