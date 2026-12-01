---
name: linux-kernel-triage
description: Triage Linux kernel bugs using reproducible reports, kernel logs, subsystem ownership, minimal test cases, and regression analysis.
license: CC-BY-4.0
metadata:
  id: linux-kernel-triage
  version: "1.0.0"
---

# Linux Kernel Bug Triage

## Workflow

1. Capture kernel version, configuration, architecture, hardware, modules, and reproduction steps.
2. Preserve relevant logs and identify the first failure, not only the final panic.
3. Determine whether the issue is reproducible on a supported baseline.
4. Minimize the reproducer and isolate the suspected subsystem.
5. Check recent changes, known regressions, locking, lifetime, memory ordering, and error paths.
6. Use appropriate debugging facilities in a disposable or authorized test environment.
7. Propose a minimal patch and a regression test where feasible.
8. Report confidence and any hardware-specific uncertainty.

## Safety

Do not test unstable kernels on critical production systems. Preserve data and recovery options before experiments.
