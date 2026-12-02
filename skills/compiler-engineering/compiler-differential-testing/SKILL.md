---
name: compiler-differential-testing
description: Find compiler correctness defects by comparing independent implementations, optimization levels, and semantics-preserving transformations.
license: CC-BY-4.0
metadata:
  id: compiler-differential-testing
  version: "1.0.0"
---

# Compiler Differential Testing

## Workflow
1. Define language subset and target
2. generate deterministic bounded programs
3. compare outputs, traps, and side effects across implementations
4. compare optimization levels
5. apply metamorphic transformations
6. record seeds, flags, and runtime versions
7. minimize failures while preserving mismatches
8. exclude undefined behavior and harness defects
9. convert confirmed failures to regression tests
10. track feature and backend coverage.

## Guardrails
- Run generated programs with resource limits and no unnecessary network or filesystem access.
- Do not call an untriaged mismatch a compiler bug.

## Output
A reproducible harness, generator constraints, differential results, minimized cases, defect classification, and regression corpus.
