---
name: device-driver-development
description: Develop device drivers with explicit hardware assumptions, resource ownership, concurrency, and safe error recovery.
license: CC-BY-4.0
metadata:
  id: device-driver-development
  version: "1.0.0"
---

# Device Driver Development

## Workflow
1. Confirm hardware documentation, bus, architecture, kernel API version, and supported devices.
2. Define resource acquisition and release order.
3. Validate register access, DMA constraints, alignment, and memory barriers.
4. Handle interrupts with minimal work and defer expensive processing appropriately.
5. Define hotplug, reset, timeout, and partial initialization behavior.
6. Test on isolated hardware or emulators with kernel diagnostics enabled.
7. Review teardown paths for races and use-after-free.

## Safety
Do not load experimental drivers on critical systems. Never guess undocumented register behavior.
