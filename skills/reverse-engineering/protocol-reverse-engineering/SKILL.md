---
name: protocol-reverse-engineering
description: Infer undocumented protocol structure from authorized captures and implementations, document message formats and state machines, and validate hypotheses with safe test peers.
license: CC-BY-4.0
metadata:
  id: protocol-reverse-engineering
  version: "0.1.0"
---

# Protocol Reverse Engineering

## Scope and authorization
Use protocol captures, source code, or devices that are owned or explicitly authorized. Remove personal data, authentication tokens, and customer payloads before analysis.

## Workflow
1. Establish protocol context, endpoints, transport, version clues, and capture provenance.
2. Identify framing, message boundaries, byte order, lengths, checksums, identifiers, and state transitions.
3. Compare multiple authorized sessions and inputs to distinguish stable fields from incidental values.
4. Create a formal message grammar and state-machine hypothesis with confidence annotations.
5. Validate hypotheses against a local test peer or controlled simulator; preserve interoperability tests.
6. Review authentication, integrity, replay resistance, downgrade behavior, and error handling.

## Deliverables
Provide a protocol description, field tables, state diagram, sanitized examples, test vectors, and unresolved questions.

## Safety boundaries
Do not intercept third-party traffic, replay sensitive sessions, bypass authentication, or publish private protocol secrets without permission.
