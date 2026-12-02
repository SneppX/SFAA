---
name: compiler-frontends
description: Design complete compiler front ends from lexical analysis and parsing through AST construction, source mapping, name resolution, and semantic diagnostics.
license: CC-BY-4.0
metadata:
  id: compiler-frontends
  version: "1.1.0"
---

# Compiler Front-End Engineering

## Scope
Own the compiler's source-to-semantic-representation boundary. This includes lexing, parsing, AST design, source mapping, diagnostics, name resolution, and handoff to type checking or intermediate representation. For parser algorithm design and hostile-input behavior in depth, use the dedicated language-parser engineering workflow.

## Workflow
1. Specify language syntax, lexical rules, module boundaries, declarations, and semantic constructs.
2. Define token kinds, trivia handling, source spans, file identity, and Unicode position conventions.
3. Select a parser strategy that fits grammar complexity and expected language evolution.
4. Build an AST that represents language constructs rather than parser implementation details.
5. Define diagnostic codes, source ranges, notes, recovery behavior, and stable formatting.
6. Separate syntax construction, symbol collection, name resolution, type checking, and lowering.
7. Preserve source provenance through desugaring and transformations needed by diagnostics or tooling.
8. Test valid programs, malformed input, precedence, associativity, declarations, scopes, modules, and source locations.
9. Add golden diagnostics, incremental-edit cases where relevant, and compatibility tests for language changes.

## Quality rules
Keep grammar, AST, semantic analysis, and lowering boundaries explicit. Avoid ad hoc string splitting for real grammars. Do not let parser recovery silently produce semantically misleading trees.

## Deliverables
Provide grammar and lexer decisions, parser integration, AST and source-map model, diagnostic contract, semantic phase boundaries, recovery behavior, and a representative regression suite.
