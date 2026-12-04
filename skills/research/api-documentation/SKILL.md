---
name: api-documentation
description: Produce contract-aligned API documentation with executable examples, authentication boundaries, error semantics, and versioning guidance.
license: CC-BY-4.0
metadata:
  id: api-documentation
  version: "1.0.0"
---

# API Documentation

## Workflow

1. Inventory public endpoints, schemas, authentication, authorization, and lifecycle status.
2. Extract request and response contracts from source schemas or maintained specifications.
3. Document success, validation, authorization, throttling, and server-error behavior separately.
4. Provide minimal examples with synthetic credentials and representative payloads.
5. Describe pagination, idempotency, retries, rate limits, and version compatibility.
6. Validate examples and schemas in CI against the implementation or contract tests.
7. Publish migration notes and deprecation timelines with named ownership.

## Failure modes and controls

- Never include real tokens, personal data, or production identifiers in examples.
- Do not document behavior that is not supported by the implementation or tests.

## Deliverables

- Versioned API specification
- Validated examples and error reference
- Authentication, compatibility, and migration guide

## Quality gate

The work is complete only when the deliverables are reproducible, scoped to the stated contract, and independently reviewable. Record assumptions and untested conditions explicitly.
