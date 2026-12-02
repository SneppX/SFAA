---
name: ebpf-observability-engineering
description: Design verifier-safe kernel probes with bounded event rates, low overhead, privacy, and kernel compatibility.
license: CC-BY-4.0
metadata:
  id: ebpf-observability-engineering
  version: "1.1.0"
---

# eBPF Observability Engineering

## Purpose
Design verifier-safe kernel probes with bounded event rates, low overhead, privacy, and kernel compatibility.

## Workflow
1. Define the diagnostic question and minimum event fields; classify sensitivity, retention, and supported kernel versions.
2. Choose the narrowest attach point and program type; document hook semantics, context lifetime, helper availability, and privileges.
3. Bound map cardinality, ring-buffer size, sampling rate, stack depth, and event frequency; define saturation behavior.
4. Prove verifier acceptance and test each supported kernel/configuration; retain verifier logs and feature detection.
5. Benchmark CPU, memory, event loss, and application tail latency with probes disabled/enabled under representative load.
6. Add unload/rollback, pinning cleanup, schema versioning, and privacy review before production deployment.

## Validation checklist
- Verify minimal hook and program-type selection.
- Verify verifier/helper and kernel compatibility.
- Verify map, ring-buffer, sampling, and overhead bounds.
- Verify privacy-safe event schema and retention.
- Verify deployment, cleanup, and rollback.

## Guardrails
- Never capture credentials, request payloads, or sensitive identifiers; do not bypass verifier or privilege controls.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
