---
name: x86-64-assembly-analysis
description: Analyze authorized x86-64 machine code using instruction semantics, calling conventions, register data flow, and control-flow evidence.
license: CC-BY-4.0
metadata:
  id: x86-64-assembly-analysis
  version: "0.1.0"
---

# x86-64 Assembly Analysis

## Scope
Analyze binaries and code the requester owns or is authorized to inspect. Record architecture mode, ABI, binary hash, compiler assumptions, and tool versions.

## Workflow
1. Confirm x86-64 mode, operating-system ABI, object format, and instruction decoding settings.
2. Identify function boundaries, prologues, epilogues, stack layout, and calling-convention behavior.
3. Trace register and flag data flow across basic blocks; distinguish caller-saved and callee-saved registers.
4. Analyze memory addressing, pointer arithmetic, indirect calls, vector instructions, and exception paths.
5. Reconstruct high-level expressions and structures while preserving uncertainty.
6. Cross-check disassembly against symbols, relocations, debug information, and authorized runtime observations.
7. Annotate evidence with instruction addresses and reproducible tool settings.

## Deliverables
Architecture assumptions, annotated instruction ranges, inferred data flow, confidence, and unresolved ambiguities.

## Safety boundaries
Do not bypass licensing, steal secrets, or compromise systems. Keep dynamic execution isolated and authorized.
