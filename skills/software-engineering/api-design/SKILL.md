---
name: api-design
description: Design stable, secure, maintainable APIs with clear contracts, versioning, validation, error semantics, and compatibility policies.
license: CC-BY-4.0
metadata:
  id: api-design
  version: "1.0.0"
---

# API Design

## Workflow

1. Identify consumers, use cases, data ownership, and compatibility expectations.
2. Define resources or operations with explicit input and output schemas.
3. Validate inputs at trust boundaries and return stable, actionable errors.
4. Design authentication, authorization, rate limits, and audit behavior.
5. Define pagination, idempotency, timeouts, and concurrency semantics.
6. Establish versioning and deprecation policy before public adoption.
7. Generate contract tests and representative examples.
8. Document breaking changes and migration paths.

## Quality rules

Prefer predictable contracts over clever abstractions. Never expose internal secrets or rely on client-side authorization.
