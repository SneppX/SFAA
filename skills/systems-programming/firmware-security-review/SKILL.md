---
name: firmware-security-review
description: Assess embedded boot, debug, key storage, update authenticity, rollback, interfaces, and recovery.
license: CC-BY-4.0
metadata:
  id: firmware-security-review
  version: "1.1.0"
---

# Firmware Security Review

## Purpose
Assess embedded boot, debug, key storage, update authenticity, rollback, interfaces, and recovery.

## Workflow
1. Inventory hardware revision, boot chain, firmware components, debug interfaces, update transport, recovery mode, and lifecycle.
2. Map trust boundaries, privileged tasks, memory protection, DMA, secure storage, and external interfaces.
3. Verify update authenticity, signing key lifecycle, manifest validation, anti-rollback counters, and atomic update behavior.
4. Assess JTAG/UART lockdown, manufacturing credentials, service modes, secure boot, and per-device key isolation.
5. Review fault handling, power loss, recovery images, downgrade paths, and field update failure containment.
6. Define lab-only tests, firmware provenance evidence, vulnerability severity, and safe remediation/rollback.

## Validation checklist
- Verify firmware attack surface and embedded trust boundaries.
- Verify update signing, manifest validation, anti-rollback, and recovery.
- Verify debug ports, manufacturing credentials, and key isolation.
- Verify memory protection, DMA, and exposed interfaces.
- Verify authorized lab verification and provenance.

## Guardrails
- No unauthorized secret extraction, destructive production-device testing, or firmware modification outside authorized lab scope.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
