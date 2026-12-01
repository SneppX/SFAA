---
name: compiler-frontends
description: Design compiler front ends including lexical analysis, parsing, diagnostics, AST construction, and source location tracking.
license: CC-BY-4.0
metadata:
  id: compiler-frontends
  version: "1.0.0"
---

# Compiler Front-End Engineering

## Workflow

1. Specify the language grammar and lexical rules.
2. Define token kinds and preserve source spans for diagnostics.
3. Choose a parser strategy appropriate to grammar complexity.
4. Build an AST that represents semantic constructs rather than parser implementation details.
5. Design error recovery so one malformed construct does not hide all later diagnostics.
6. Separate parsing from name resolution and type checking.
7. Test valid programs, malformed input, precedence, associativity, and ambiguous constructs.
8. Add golden tests for diagnostics and source locations.

## Quality rules

Avoid ad hoc string splitting for real grammars. Keep grammar, parser, AST, and semantic analysis boundaries explicit.
