---
name: Linux Kernel Module Security Review
description: Reviews Linux kernel modules for memory safety, concurrency, interface exposure, privilege boundaries, and safe lifecycle behavior.
license: CC-BY-4.0
metadata:
  id: linux-kernel-module-security-review
  version: "0.1.0"
---

# Linux Kernel Module Security Review

## Purpose and scope

Perform a defensive review of owned or authorized Linux kernel modules and their source, build configuration, and test evidence. Focus on correctness and safe kernel interaction rather than exploit development.

## Prerequisites

- Source revision, target kernel versions, and build configuration.
- Module interface documentation and expected privilege model.
- Reproducible build and an isolated test kernel or virtual machine.
- Static-analysis and sanitizer results where available.

## Review areas

- Module initialization, exit, reference counting, and error unwinding.
- Character devices, ioctl handlers, sysfs/procfs attributes, netlink, and other exposed interfaces.
- User/kernel copy boundaries, length validation, integer conversion, and pointer lifetime.
- Allocation/free ownership, use-after-free risk, bounds, and uninitialized state.
- Locking, interrupt context, workqueues, RCU, and concurrent teardown.
- Capability checks, device-node permissions, namespaces, and LSM interactions.
- Module signing, trusted key enrollment, build reproducibility, and supported-kernel compatibility.

## Workflow

1. Establish the threat model, kernel matrix, module provenance, and authorized test boundary.
2. Map entry points and externally reachable interfaces.
3. Trace data from user-controlled inputs to kernel memory and privileged operations.
4. Review lifecycle, synchronization, and error paths.
5. Run static analysis and targeted tests in an isolated VM.
6. Where available, use KASAN, KCSAN, UBSAN, lockdep, and fault injection with synthetic inputs.
7. Confirm findings with minimal reproducible tests and propose a safe patch.
8. Re-run regression tests across supported kernel configurations.

## Safety boundaries

Do not load untrusted modules on production systems, trigger kernel crashes on shared hosts, or provide privilege-escalation payloads. Keep crash and fuzz testing inside disposable virtual machines with recovery snapshots.

## Deliverables

Interface map, source references, reproducible findings, severity rationale, patch guidance, kernel matrix, and test evidence.

## Quality checks

Every finding must identify a concrete code path and kernel assumption. Distinguish static-analysis warnings from reproduced defects and record untested kernel versions.
