---
name: protocol-design
description: Design reliable application protocols with explicit framing, versioning, validation, error handling, and security properties.
license: CC-BY-4.0
metadata:
  id: protocol-design
  version: "1.0.0"
---

# Application Protocol Design

## Workflow

1. Define actors, trust boundaries, transport assumptions, and threat model.
2. Specify message framing, encoding, schema, and maximum sizes.
3. Define version negotiation and backward-compatibility rules.
4. Specify authentication, authorization, replay protection, and integrity requirements.
5. Define timeouts, retries, idempotency, and error semantics.
6. Reject malformed, oversized, or unsupported messages safely.
7. Create conformance tests and fuzz parsers with bounded resources.
8. Document state machines and interoperability examples.

## Safety

Do not design custom cryptography. Prefer established, reviewed protocols and libraries.
