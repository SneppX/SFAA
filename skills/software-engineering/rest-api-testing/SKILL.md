---
name: rest-api-testing
description: Test REST APIs for contract correctness, authorization, validation, pagination, and failure behavior.
license: CC-BY-4.0
metadata:
  id: rest-api-testing
  version: "1.0.0"
---

# REST API Testing

1. Derive tests from API contracts and authorization rules.
2. Cover valid, invalid, boundary, and malformed requests.
3. Verify status codes, response schemas, headers, and error stability.
4. Test authentication and object-level authorization across roles.
5. Check pagination, filtering, sorting, idempotency, and rate limits.
6. Exercise timeouts, retries, concurrency, and partial failure.
7. Keep test data isolated and avoid production customer data.
8. Run contract tests against every supported API version.

A successful HTTP response is not proof of correct authorization or business behavior.
