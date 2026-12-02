---
name: language-parser-engineering
description: Engineer parser algorithms, grammar ambiguity handling, bounded error recovery, source spans, and robustness against malformed or adversarial input.
license: CC-BY-4.0
metadata:
  id: language-parser-engineering
  version: "1.1.0"
---

# Language Parser Engineering

## Scope
Specialize in parser implementation and grammar behavior. Focus on grammar formalization, parsing strategy, ambiguity, precedence, associativity, recovery, complexity, and adversarial input. Do not expand this workflow into the complete compiler front end, symbol resolution, or type-checking architecture.

## Workflow
1. Formalize grammar productions, precedence, associativity, ambiguity, and desired error behavior.
2. Separate tokenization from parsing unless language constraints justify a combined scanner/parser.
3. Choose recursive descent, Pratt, LR-family, PEG, or another strategy based on grammar, diagnostics, and maintenance trade-offs.
4. Preserve source offsets, line/column mapping, and source identity through parser nodes and errors.
5. Define parser invariants, lookahead requirements, ambiguity resolution, and bounded recursion or stack behavior.
6. Implement synchronization points and recovery that limit cascaded diagnostics without silently accepting invalid input.
7. Handle deeply nested, oversized, truncated, malformed, and adversarial inputs with explicit resource limits.
8. Test precedence, associativity, ambiguity, Unicode, truncation, malformed tokens, and recovery boundaries.
9. Fuzz parser entry points, minimize failures, and preserve every discovered defect as a regression case.

## Guardrails
- Do not use ad hoc string splitting as a parser for nested grammars.
- Avoid silently accepting malformed input unless error-tolerant behavior is part of the language specification.
- Keep parser complexity and resource consumption bounded.

## Output
Provide formal grammar, parser strategy, ambiguity policy, recovery algorithm, complexity bounds, diagnostic examples, fuzzing corpus, and regression evidence.
