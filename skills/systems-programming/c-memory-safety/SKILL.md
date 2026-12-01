---
name: c-memory-safety
description: Analyze and implement memory-safe C code using explicit ownership, bounds checks, lifetime discipline, and sanitizer-backed verification. Use when writing or reviewing C systems code.
license: CC-BY-4.0
metadata:
  id: c-memory-safety
  version: "1.0.0"
---

# C Memory Safety

## Workflow
1. Define ownership and lifetime for every allocated object.
2. Validate lengths, offsets, integer conversions, and allocation-size arithmetic before use.
3. Check allocation and I/O results; define cleanup behavior for partial initialization.
4. Prefer bounded APIs and explicit buffer capacities.
5. Avoid use-after-free, double-free, uninitialized reads, invalid pointer arithmetic, and data races.
6. Keep cleanup paths simple and auditable.
7. Where available, test with compiler warnings and AddressSanitizer/UndefinedBehaviorSanitizer.
8. Exercise boundary cases, allocation failures, and malformed input.

## Rules
Do not assume sanitizers prove safety. Do not suppress warnings without documenting why. Treat external input as untrusted and avoid unsafe parsing shortcuts.
