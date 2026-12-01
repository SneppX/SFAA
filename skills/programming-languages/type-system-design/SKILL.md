---
name: type-system-design
description: Design type systems with explicit typing judgments, soundness goals, inference rules, and useful diagnostics.
license: CC-BY-4.0
metadata:
  id: type-system-design
  version: "1.0.0"
---

# Type System Design

## Workflow
1. Specify values, types, expressions, and typing judgments.
2. Define subtyping, coercion, polymorphism, and inference rules explicitly.
3. State soundness goals and identify where dynamic checks are required.
4. Separate type checking from parsing and code generation.
5. Design diagnostics that identify source spans and actionable causes.
6. Prove or test key invariants with small formal examples.
7. Add positive, negative, and interaction tests for language features.

## Quality bar
Avoid implicit rules that are impossible to explain. Every accepted program should have a well-defined runtime interpretation.
