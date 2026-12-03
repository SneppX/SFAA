---
name: arm64-assembly-analysis
description: Interpret AArch64 instructions, procedure-call conventions, register use, memory ordering, and control flow in authorized binaries.
license: CC-BY-4.0
metadata:
  id: arm64-assembly-analysis
  version: "0.1.0"
---

# ARM64 Assembly Analysis

## Scope
Analyze authorized AArch64 code and record platform ABI, architecture features, and target runtime.

## Workflow
1. Identify architecture features, endianness, ABI, object format, and available symbols.
2. Decode scalar, SIMD/NEON, and system-register operations.
3. Reconstruct procedure calls, argument passing, stack frames, link-register handling, and callee-saved state.
4. Track register, flag, and memory data flow through basic blocks.
5. Review atomic operations, barriers, exception-level transitions, and pointer-authentication instructions where present.
6. Cross-check inferred behavior with relocation, symbol, compiler, and authorized debugger evidence.
7. Record address ranges, tool versions, assumptions, and confidence.

## Deliverables
Annotated functions, calling-convention notes, control-flow summaries, and uncertainties.

## Safety boundaries
Only inspect authorized code. Do not bypass device ownership protections, extract secrets, or perform unauthorized runtime access.
