---
name: kernel-driver-reverse-engineering
description: Reconstructs authorized kernel-driver interfaces, control flow, data structures, and lifecycle behavior from binaries and symbols.
license: CC-BY-4.0
metadata:
  id: kernel-driver-reverse-engineering
  version: "0.1.0"
---

# Kernel Driver Reverse Engineering

## Purpose and scope

Analyze drivers that the requester owns or is authorized to inspect. The workflow explains interfaces and implementation behavior for interoperability, debugging, hardening, and vulnerability root-cause analysis. It does not authorize exploitation or unauthorized access.

## Prerequisites

- Driver binary, version, hash, target OS/kernel build, and architecture.
- Symbols, headers, interface documentation, or matching source when available.
- Isolated VM or emulator for any runtime observation.
- Disassembler/debugger versions and a reproducible analysis environment.

## Inputs

- PE/ELF/Mach-O or platform-specific driver artifacts.
- Import/export tables, symbols, relocation data, and build metadata.
- Device interface identifiers and documented IOCTL or request contracts.
- Sanitized traces from owned test systems.

## Workflow

1. Verify artifact identity, provenance, architecture, and OS build.
2. Identify initialization, unload, dispatch, callback, and registration paths.
3. Reconstruct device objects, request structures, IOCTL dispatch, and user/kernel boundaries.
4. Trace memory ownership, reference lifetimes, synchronization, and asynchronous work.
5. Compare decompiler output with disassembly and ABI conventions.
6. Correlate static findings with isolated debugger observations where authorized.
7. Document interface semantics and uncertainty without assuming undocumented behavior.
8. Recommend defensive fixes or compatibility notes supported by evidence.

## Safety boundaries

Treat binaries as hostile input and do not load them on production hosts. Do not develop privilege-escalation chains, bypass access controls, extract secrets, or attach to unrelated processes. Runtime testing must use disposable isolated systems.

## Deliverables

Driver identity, interface map, annotated control-flow paths, data-structure hypotheses, evidence offsets, confidence, and defensive recommendations.

## Quality checks

Validate important conclusions with at least two independent evidence sources where possible. Mark inferred structures and undocumented semantics explicitly as hypotheses.
