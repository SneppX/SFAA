---
name: linker-relocation-engineering
description: Analyze object-file relocations, symbol resolution, section layout, and dynamic linking behavior across supported binary formats and ABIs.
license: CC-BY-4.0
metadata:
  id: linker-relocation-engineering
  version: "1.0.0"
---

# Linker Relocation Engineering

## Workflow

1. Identify object format, architecture, ABI, endianness, and relocation model.
2. Inventory symbol tables, binding, visibility, section indices, and relocation records.
3. Resolve relocation expressions and verify addends, place addresses, and overflow rules.
4. Check GOT, PLT, TLS, weak symbols, COMDAT, and relaxation behavior where applicable.
5. Compare static and dynamic link outputs with disassembly and relocation dumps.
6. Test unresolved symbols, duplicate definitions, overflow, and cross-object compatibility.
7. Document linker diagnostics and preserve minimal object fixtures for regressions.

## Failure modes and controls

- Do not infer relocation semantics from symbol names alone; use the format and ABI specification.
- Treat malformed object files as untrusted input and isolate parser tests.

## Deliverables

- Relocation and symbol-resolution trace
- Minimal object fixtures and regression tests
- ABI compatibility findings and linker diagnostics

## Quality gate

The work is complete only when evidence, assumptions, evaluation boundaries, and residual risks are explicit and independently reviewable.
