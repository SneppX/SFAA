---
name: memory-forensics
description: Plan and analyze memory acquisition and artifacts while preserving evidence integrity, documenting tool versions, and distinguishing observations from conclusions.
license: CC-BY-4.0
metadata:
  id: memory-forensics
  version: "0.1.0"
---

# Memory Forensics

## Evidence handling
Confirm legal authority, acquisition scope, system state, and chain-of-custody requirements. Work from verified copies where possible and preserve original evidence read-only.

## Workflow
1. Document acquisition source, timestamp, operator, tool versions, hashes, and known system configuration.
2. Validate image integrity and select parsers appropriate to the operating system and memory format.
3. Establish process, module, handle, network, and kernel context using multiple independent artifacts where possible.
4. Distinguish expected system activity from anomalies; account for kernel versions, symbols, acquisition gaps, and parser limitations.
5. Correlate memory observations with disk, event logs, endpoint telemetry, and incident timeline evidence.
6. Preserve commands, tool output, offsets, and reproducible references for every material conclusion.

## Deliverables
Produce an evidence log, timeline, artifact inventory, findings with confidence levels, and reproducibility notes.

## Safety boundaries
Do not access unrelated personal content, alter evidence, or overstate conclusions from incomplete memory images. Protect all dumps as highly sensitive data.
