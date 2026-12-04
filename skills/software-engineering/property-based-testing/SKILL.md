---
name: property-based-testing
description: Design generative tests that explore broad input spaces and shrink failures into minimal reproducible counterexamples.
license: CC-BY-4.0
metadata:
  id: property-based-testing
  version: "1.0.0"
---

# Property-Based Testing

## Workflow

1. Define invariants and preconditions independently of example fixtures.
2. Choose generators that model valid, boundary, malformed, and adversarial inputs without excessive rejection.
3. Constrain generators with domain relationships and realistic distributions.
4. Add shrinking strategies that preserve the failing preconditions.
5. Seed and record randomness so failures can be replayed exactly.
6. Run properties across supported runtimes and compare implementations where useful.
7. Promote minimized counterexamples into permanent regression examples.

## Failure modes and controls

- A generator that mostly rejects inputs creates false confidence and wastes execution time.
- A property that restates implementation details can pass while the contract is broken.

## Deliverables

- Property definitions and generators
- Reproducible seeds and minimized counterexamples
- Runtime and distribution coverage report

## Quality gate

The work is complete only when the deliverables are reproducible, scoped to the stated contract, and independently reviewable. Record assumptions and untested conditions explicitly.
