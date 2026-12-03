---
name: executable-format-forensics
description: Examine ELF, PE, and Mach-O executable structures, metadata, linking information, and anomalies for authorized binary analysis.
license: CC-BY-4.0
metadata:
  id: executable-format-forensics
  version: "0.1.0"
---

# Executable Format Forensics

## Purpose
Establish a reliable structural understanding of an executable before deeper static or dynamic analysis.

## Workflow
1. Preserve the original and record hashes, provenance, size, and acquisition context.
2. Identify ELF, PE, or Mach-O format, architecture, byte order, ABI, and container variants.
3. Parse headers, sections, segments, imports, exports, symbols, relocations, and debug metadata.
4. Inspect entry points, load commands, dynamic-linker information, signing metadata, and section permissions.
5. Compare declared structure with loader expectations and identify malformed or overlapping ranges.
6. Cross-check results with independent parsers for high-impact conclusions.
7. Preserve offsets and parser versions for reproducibility.

## Deliverables
Format identification, structural maps, suspicious anomalies, evidence offsets, and parser limitations.

## Safety boundaries
Treat malformed binaries as hostile input. Use updated parsers in a sandbox; never load unknown executables on a production workstation.
