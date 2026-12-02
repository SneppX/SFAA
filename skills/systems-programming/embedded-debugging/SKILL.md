---
name: embedded-debugging
description: Diagnose embedded firmware failures across hardware, boot, peripherals, timing, memory, and toolchain boundaries.
license: CC-BY-4.0
metadata:
  id: embedded-debugging
  version: "1.0.0"
---

# Embedded Systems Debugging

## Workflow
1. Record board revision, MCU/SoC, silicon errata, toolchain, firmware revision, boot mode, and power conditions.
2. Establish a minimal reproducible failure and distinguish reset, hang, exception, peripheral, and timing symptoms.
3. Inspect startup code, linker map, memory regions, interrupt vectors, clock configuration, and stack usage.
4. Verify pin multiplexing, bus timing, electrical levels, DMA ownership, and peripheral initialization order.
5. Use JTAG/SWD, trace, logic analyzer, oscilloscope, and serial logs according to the fault domain.
6. Check watchdog behavior, race conditions, interrupt priority, buffer ownership, and low-power transitions.
7. Add assertions and bounded diagnostic telemetry without changing timing enough to mask the defect.
8. Reproduce across temperature, voltage, reset, and load conditions where relevant.
9. Turn each confirmed failure into a hardware-aware regression test.

## Guardrails
- Do not probe unknown pins or power rails without board documentation and safe limits.
- Protect flash contents and bootloaders before destructive programming.
- Avoid exposing production device identifiers or secrets in logs.

## Output
Provide hardware/software context, reproduction, measurements, root-cause evidence, fix, and regression procedure.
