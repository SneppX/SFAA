---
name: language-runtime-design
description: Design language runtimes with clear execution models, memory management, error semantics, and stable interfaces.
license: CC-BY-4.0
metadata:
  id: language-runtime-design
  version: "1.0.0"
---

# Language Runtime Design

## Workflow
1. Define the language execution model and observable semantics.
2. Specify value representation, calling convention, stack frames, and exceptions.
3. Choose interpreter, bytecode VM, JIT, or native execution based on requirements.
4. Define allocation, garbage collection, and foreign-function boundaries.
5. Keep runtime APIs versioned and document ABI assumptions.
6. Add conformance tests for language-visible behavior.
7. Profile startup, steady-state throughput, and memory overhead.

## Quality bar
Runtime behavior must match the language specification across supported targets.
