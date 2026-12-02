---
name: binary-static-analysis
description: Inspect authorized executable files through format identification, metadata extraction, disassembly, control-flow reasoning, symbol analysis, and reproducible notes.
license: CC-BY-4.0
metadata:
  id: binary-static-analysis
  version: "0.1.0"
---

# Binary Static Analysis

## Scope
Analyze only binaries the requester owns or is authorized to inspect. Record provenance, hashes, target architecture, operating system, file format, and any legal or contractual constraints.

## Workflow
1. Identify executable format and architecture; validate headers, sections, imports, exports, relocations, and debug metadata.
2. Establish toolchain and symbol availability. Record disassembler and decompiler versions.
3. Map entry points, functions, strings, references, control-flow graphs, and likely library boundaries.
4. Build hypotheses about behavior and verify them through cross-references and independent views rather than trusting decompiler output alone.
5. Annotate functions and structures with evidence-backed names and confidence levels.
6. Compare versions where authorized and document meaningful code or metadata changes.

## Deliverables
Provide file hashes, tool versions, architecture summary, annotated findings, uncertainty, and reproducible analysis references.

## Safety boundaries
Do not bypass licensing, DRM, access controls, or security protections for unauthorized use. Do not distribute proprietary binaries or extracted secrets.
