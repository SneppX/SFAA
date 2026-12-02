---
name: language-parser-engineering
description: Build maintainable language parsers with explicit grammars, source spans, diagnostics, recovery, and adversarial input handling.
license: CC-BY-4.0
metadata:
  id: language-parser-engineering
  version: "1.0.0"
---

# Language Parser Engineering

## Workflow
1. Define lexical rules, grammar, precedence, associativity, and ambiguity policy.
2. Separate tokenization from parsing unless language requirements justify coupling.
3. Preserve source offsets, line/column mapping, and source identity for diagnostics.
4. Choose recursive descent, Pratt, LR-family, PEG, or another approach based on grammar and maintenance constraints.
5. Define AST invariants and distinguish syntax errors from semantic validation.
6. Implement bounded recovery with synchronization points; prevent cascaded diagnostics.
7. Handle malformed, deeply nested, oversized, and adversarial inputs without unbounded recursion or resource use.
8. Test valid syntax, precedence, ambiguous constructs, Unicode, truncation, malformed tokens, and recovery.
9. Fuzz parser entry points and minimize failures into regression tests.

## Guardrails
- Do not use ad hoc string splitting as a complete parser for nested grammars.
- Avoid silently accepting malformed input unless error-tolerant behavior is specified.
- Keep grammar and implementation behavior aligned.

## Output
Provide grammar, parser strategy, AST model, diagnostic format, recovery policy, complexity limits, and regression corpus.
