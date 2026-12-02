---
name: numerical-stability-analysis
description: Analyze finite-precision algorithms for rounding error, cancellation, overflow, underflow, error propagation, and stable reformulations.
license: CC-BY-4.0
metadata:
  id: numerical-stability-analysis
  version: "1.1.0"
---

# Numerical Stability Analysis

## Scope
Analyze how finite-precision arithmetic affects a specified algorithm and input domain. Distinguish problem conditioning from algorithmic stability, derive or estimate error propagation, and identify safer formulations. This is a focused numerical reliability workflow, not a general method-selection guide for every numerical problem class.

## Workflow
1. State the mathematical operation, input domain, floating-point format, precision, and required error tolerance.
2. Estimate problem conditioning separately from the stability of the implemented algorithm.
3. Trace rounding error, cancellation, overflow, underflow, loss of significance, and accumulation through the computation.
4. Derive forward or backward error bounds where feasible; otherwise construct scale-aware empirical stress tests.
5. Compare algebraically equivalent formulations, summation strategies, factorizations, and precision choices.
6. Use exact arithmetic, interval methods, or higher precision as an independent reference when practical.
7. Test boundary values, extreme scaling, cancellation-heavy inputs, ill-conditioned cases, and invariants.
8. Measure runtime and memory costs of candidate stable formulations.
9. Document domain limits, error budgets, and failure behavior.

## Guardrails
- Do not infer accuracy from a small set of ordinary inputs.
- Avoid arbitrary epsilon constants without a scale-aware derivation.
- Do not hide instability by silently clamping or discarding exceptional values.

## Output
Provide conditioning analysis, error propagation, algorithmic stability assessment, candidate reformulations, test vectors, measured error, and precision/performance trade-offs.
