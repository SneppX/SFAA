---
name: wasm-binary-analysis
description: Inspect authorized WebAssembly modules, sections, imports, exports, memory declarations, and execution constraints.
license: CC-BY-4.0
metadata:
  id: wasm-binary-analysis
  version: "0.1.0"
---

# WebAssembly Binary Analysis

## Purpose
Understand a WebAssembly module's binary structure, host dependencies, execution model, and security-relevant boundaries.

## Workflow
1. Record module hash, format version, producer metadata, target runtime, and tool versions.
2. Parse type, import, function, table, memory, global, export, element, code, data, and custom sections.
3. Map imported host functions and identify capabilities granted by the embedding runtime.
4. Inspect linear-memory use, bounds checks, indirect calls, tables, and start functions.
5. Review WASI or browser APIs, filesystem/network access, resource limits, and sandbox assumptions.
6. Compare disassembly and decompiler views; validate control flow and signatures.
7. Test malformed inputs only in a disposable runtime with resource limits.

## Deliverables
Module inventory, import/export map, memory model, capability assessment, and reproducible offsets.

## Safety boundaries
Only inspect authorized modules. Do not escape runtime sandboxes, access host secrets, or deploy untrusted modules to production.
