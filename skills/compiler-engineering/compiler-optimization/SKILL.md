---
name: compiler-optimization
description: Optimize compiler-generated programs using profiling, semantic preservation, and target-aware cost models.
license: CC-BY-4.0
metadata:
  id: compiler-optimization
  version: "1.0.0"
---

# Compiler Optimization

## Workflow
1. Define the language semantics and optimization legality conditions.
2. Establish representative source programs and baseline generated code.
3. Inspect IR and machine code to locate the actual cost.
4. Implement one optimization with explicit preconditions and invariants.
5. Preserve debug information and source-level diagnostics where possible.
6. Differential-test optimized and unoptimized execution.
7. Benchmark across multiple targets and prevent pathological compile-time growth.

## Rules
Never trade correctness for benchmark wins. Undefined behavior assumptions must be documented and match the language specification.
