---
name: file-format-reconstruction
description: Infer undocumented file structures through controlled samples, differential analysis, parser validation, and documented field hypotheses.
license: CC-BY-4.0
metadata:
  id: file-format-reconstruction
  version: "0.1.0"
---

# File Format Reconstruction

## Purpose
Develop a reproducible specification for a file format when authoritative documentation is absent or incomplete.

## Inputs
Use samples obtained lawfully, provenance details, known producer versions, and expected behavior. Preserve originals and hashes.

## Workflow
1. Inventory samples and group them by producer version, feature set, and behavior.
2. Compare byte-level structure, lengths, magic values, offsets, checksums, and repeated records.
3. Form field hypotheses using multiple samples; distinguish confirmed fields from guesses.
4. Change one input feature at a time in a controlled producer to identify byte differences.
5. Build a minimal parser with strict bounds checking and explicit malformed-input handling.
6. Validate against known samples, fuzz parser boundaries, and compare with the original application where authorized.
7. Document endianness, alignment, versioning, optional fields, and unresolved ambiguities.

## Deliverables
Format map, field table, sample hashes, parser tests, and confidence annotations.

## Safety boundaries
Treat samples as untrusted. Do not exploit parser defects in third-party services or redistribute protected content.
