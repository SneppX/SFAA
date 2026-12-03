---
name: control-flow-reconstruction
description: Reconstruct function boundaries, basic blocks, branches, indirect calls, and interprocedural relationships from authorized machine code.
license: CC-BY-4.0
metadata:
  id: control-flow-reconstruction
  version: "0.1.0"
---

# Control-Flow Reconstruction

## Purpose
Build an evidence-backed control-flow model when symbols or source code are incomplete.

## Workflow
1. Identify entry points, executable ranges, symbols, and relocation targets.
2. Decode instructions with correct architecture and mode settings.
3. Partition sequences into basic blocks using branch targets and fall-through rules.
4. Resolve direct calls and branches; record unresolved indirect branches separately.
5. Analyze jump tables, exception edges, tail calls, callbacks, and compiler-generated thunks.
6. Compare control-flow graphs from independent tools and investigate disagreement.
7. Annotate each inferred edge with evidence and confidence; retain uncertain boundaries.

## Deliverables
Function maps, basic-block graphs, unresolved edges, assumptions, and reproducible offsets.

## Safety boundaries
Use authorized binaries and isolated tools. Avoid modifying executable behavior or bypassing access controls.
