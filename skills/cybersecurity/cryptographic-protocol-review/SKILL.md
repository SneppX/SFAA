---
name: cryptographic-protocol-review
description: Review authentication, nonce use, transcript binding, replay, downgrade, and protocol state transitions.
license: CC-BY-4.0
metadata:
  id: cryptographic-protocol-review
  version: "1.1.0"
---

# Cryptographic Protocol Review

## Purpose
Review authentication, nonce use, transcript binding, replay, downgrade, and protocol state transitions.

## Workflow
1. Specify roles, assets, adversary capabilities, trust assumptions, channel properties, and security goals per state.
2. Draw message flows and state transitions; label identities, nonces, keys, transcript inputs, negotiation, and failures.
3. Check authentication binding, key confirmation, nonce uniqueness, replay resistance, downgrade resistance, and context binding.
4. Review key derivation, domain separation, randomness, rotation, forward secrecy, and compromise recovery against standards.
5. Construct adversarial traces for reordering, duplication, truncation, reflection, retry, identity confusion, and legacy negotiation.
6. Recommend established protocols/libraries, precise mitigations, test vectors, and independent review where required.

## Validation checklist
- Verify protocol roles, states, assets, and attacker capabilities.
- Verify identity binding, transcript integrity, and nonce uniqueness.
- Verify replay, downgrade, reflection, and retry behavior.
- Verify key derivation, domain separation, and lifecycle.
- Verify adversarial traces and assurance limits.

## Guardrails
- Do not invent cryptographic primitives or claim formal assurance from informal inspection.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
