---
name: numerical-analysis
description: Select and assess numerical methods for linear systems, approximation, integration, differential equations, optimization, convergence, and error.
license: CC-BY-4.0
metadata:
  id: numerical-analysis
  version: "1.1.0"
---

# Numerical Analysis

## Scope
Choose and assess numerical methods for mathematical and scientific computing problems. Cover approximation, linear algebra, interpolation, numerical integration, differential equations, optimization, iterative solvers, convergence, conditioning, and error estimates. Use a dedicated numerical-stability analysis when the primary question is floating-point error propagation and stable reformulation of a specific algorithm.

## Workflow
1. State the mathematical problem, domain, boundary or initial conditions, required accuracy, and computational constraints.
2. Select a method suited to the problem class: direct or iterative linear solver, interpolation, quadrature, ODE/PDE method, root finding, or optimization.
3. Establish convergence assumptions, conditioning, discretization error, and relevant stability properties.
4. Choose discretization, stopping criteria, tolerances, and precision based on problem scale.
5. Compare candidate methods for accuracy, convergence rate, memory, and computational cost.
6. Validate against analytical solutions, manufactured solutions, conservation laws, or independent high-precision references where feasible.
7. Test boundary cases, ill-conditioned systems, stiffness, mesh refinement, and parameter sensitivity.
8. Report error estimates, convergence evidence, assumptions, and limits of applicability.

## Quality rules
Do not confuse convergence, conditioning, discretization error, and floating-point stability. Do not infer accuracy from a few ordinary inputs or select tolerances without scale-aware reasoning.

## Deliverables
Provide problem classification, method selection rationale, assumptions, convergence and error analysis, reference comparisons, reproducible tests, and computational trade-offs.
