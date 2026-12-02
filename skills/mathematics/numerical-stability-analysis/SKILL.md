---
name: numerical-stability-analysis
description: Analyze floating-point algorithms for conditioning, rounding error, cancellation, overflow, underflow, and stable alternatives.
license: CC-BY-4.0
metadata:
  id: numerical-stability-analysis
  version: "1.0.0"
---

# Numerical Stability Analysis

## Workflow
1. State the mathematical problem, input domain, precision, and required error tolerance.
2. Distinguish conditioning of the problem from stability of the chosen algorithm.
3. Identify cancellation, overflow, underflow, loss of significance, and accumulation error.
4. Derive or estimate error bounds where feasible; otherwise design empirical stress cases.
5. Compare stable formulations and precision choices on representative and adversarial inputs.
6. Use higher-precision or exact arithmetic as a reference when practical.
7. Test boundary values, scaling, ill-conditioned cases, and invariants.
8. Measure runtime and memory trade-offs alongside numerical error.
9. Document domain limits and failure behavior.

## Guardrails
- Do not infer numerical accuracy from a few ordinary inputs.
- Avoid arbitrary epsilon constants without a scale-aware rationale.
- Do not hide instability by silently clamping outputs.

## Output
Provide conditioning analysis, error sources, candidate algorithms, test vectors, measured error, and precision trade-offs.
