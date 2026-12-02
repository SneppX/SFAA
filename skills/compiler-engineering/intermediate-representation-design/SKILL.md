---
name: intermediate-representation-design
description: Design compiler intermediate representations with explicit invariants, control flow, typing, effects, and lowering boundaries.
license: CC-BY-4.0
metadata:
  id: intermediate-representation-design
  version: "1.0.0"
---

# Intermediate Representation Design

## Workflow
1. Define language semantics and compiler stages the IR must connect.
2. Choose representation goals: construction, analysis, optimization, lowering, debugging, and serialization.
3. Specify value identity, types, basic blocks, terminators, operands, and control-flow edges.
4. Decide how memory, side effects, exceptions, calls, and undefined states are represented.
5. State verifier invariants and implement a verifier before complex transformations.
6. Define dominance, use-def chains, data layout, calling convention, and source-location preservation where relevant.
7. Give each pass explicit preconditions and postconditions.
8. Add round-trip, malformed-IR, verifier, and pass-regression tests.
9. Measure compile time, memory use, and optimization quality on representative programs.

## Guardrails
- Do not introduce implicit semantics that passes cannot inspect.
- Avoid hidden pass-order assumptions and mutable global compiler state.
- Preserve diagnostics and debug provenance through transformations.
- Prefer a small coherent IR over an abstraction with unclear invariants.

## Output
Document IR structures, semantic invariants, verifier rules, pass contracts, lowering strategy, and measured trade-offs.
