---
name: decompiler-output-validation
description: Validate decompiler pseudocode against machine instructions, ABI rules, data flow, and independent evidence.
license: CC-BY-4.0
metadata:
  id: decompiler-output-validation
  version: "0.1.0"
---

# Decompiler Output Validation

## Purpose
Prevent false conclusions caused by incorrect types, guessed prototypes, missed control flow, or decompiler heuristics.

## Workflow
1. Record decompiler version, processor specification, loader settings, symbols, and analysis options.
2. Inspect raw instructions before accepting pseudocode.
3. Verify function boundaries, calling convention, argument locations, return values, and stack layout.
4. Check inferred types, signedness, pointer arithmetic, structure offsets, and array bounds against machine evidence.
5. Validate loops, switch statements, exception paths, indirect calls, and compiler optimizations.
6. Compare a second tool or debugger observation for security-relevant conclusions.
7. Mark inferred names and types with confidence; retain alternatives when evidence is incomplete.

## Deliverables
Validated pseudocode notes, instruction references, corrected type hypotheses, and unresolved uncertainty.

## Safety boundaries
Only analyze authorized code. Do not treat decompiler output as source truth or use it to extract secrets or bypass controls.
