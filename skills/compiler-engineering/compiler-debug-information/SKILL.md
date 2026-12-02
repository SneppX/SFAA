---
name: compiler-debug-information
description: Design and validate source-level debug information across optimization, code generation, and runtime inspection.
license: CC-BY-4.0
metadata:
  id: compiler-debug-information
  version: "1.0.0"
---

# Compiler Debug Information

## Workflow
1. Define supported debug consumers, formats, source languages, and optimization modes.
2. Map source entities to IR values, scopes, types, locations, and generated machine instructions.
3. Preserve source locations and variable identity through transformations.
4. Represent inlined functions, lexical scopes, parameter locations, and optimized-out values accurately.
5. Validate line tables, type metadata, unwind information, and symbol references.
6. Test stepping, breakpoints, variable inspection, stack traces, and inline frames.
7. Compare debug behavior across optimization levels and target architectures.
8. Minimize metadata size without breaking consumer expectations.
9. Document unsupported constructs and known precision limits.

## Guardrails
- Do not claim source-level fidelity when optimization removes or merges values.
- Avoid stale metadata references after IR transformations.
- Preserve privacy and path-remapping requirements in distributed builds.

## Output
Provide mapping model, format constraints, pass invariants, debugger test matrix, and known limitations.
