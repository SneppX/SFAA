---
name: data-contract-governance
description: Define enforceable producer-consumer contracts for schema, semantics, quality, ownership, and lifecycle.
license: CC-BY-4.0
metadata:
  id: data-contract-governance
  version: "1.0.0"
---

# Data Contract Governance

## Workflow
1. Identify producers, consumers, datasets, and owners
2. define field meaning, units, nullability, keys, freshness, and delivery guarantees
3. separate schema from semantic compatibility
4. establish versioning and change classes
5. add producer and consumer boundary tests
6. define completeness, uniqueness, validity, timeliness, and volume objectives
7. specify privacy and retention
8. publish escalation and deprecation procedures
9. monitor violations
10. review contracts when meaning changes.

## Guardrails
- Do not treat schema registry acceptance as semantic correctness.
- Never publish sensitive sample records or secrets.

## Output
A versioned data contract, ownership map, compatibility policy, quality assertions, privacy classification, and violation response plan.
