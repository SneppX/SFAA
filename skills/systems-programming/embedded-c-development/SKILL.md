---
name: embedded-c-development
description: Build embedded C software with bounded resources, deterministic behavior, hardware-aware testing, and fault recovery.
license: CC-BY-4.0
metadata:
  id: embedded-c-development
  version: "1.0.0"
---

# Embedded C Development

## Workflow
1. Record MCU/SoC, compiler, ABI, memory map, peripherals, and real-time constraints.
2. Define stack, heap, static memory, and interrupt budgets.
3. Use fixed-width types and validate arithmetic at hardware boundaries.
4. Keep interrupt handlers short and define shared-state synchronization.
5. Design watchdog, brownout, reset, and safe-state behavior.
6. Test with host simulation, hardware-in-the-loop, and boundary conditions.
7. Inspect map files, stack usage, and compiler output for critical code.

## Quality rules
Avoid unbounded allocation and hidden blocking in real-time paths. Document assumptions about timing and hardware.
