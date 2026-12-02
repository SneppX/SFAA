---
name: secure-boot-chain-review
description: Assess hardware roots, boot stages, key lifecycle, debug paths, recovery, attestation, and rollback.
license: CC-BY-4.0
metadata:
  id: secure-boot-chain-review
  version: "1.1.0"
---

# Secure Boot Chain Review

## Purpose
Assess hardware roots, boot stages, key lifecycle, debug paths, recovery, attestation, and rollback.

## Workflow
1. Identify root of trust, immutable ROM, bootloader stages, firmware components, signing authorities, and trust transitions.
2. Trace signature verification, key storage, revocation, rotation, debug unlock, recovery mode, and provisioning.
3. Verify every boot stage authenticates the next and enforces version/rollback policy before execution.
4. Review recovery/update paths for unsigned images, downgrade, key compromise, interrupted writes, and power loss.
5. Assess attestation, measured-boot evidence, device identity, debug fuses, and lifecycle differences.
6. Define non-destructive verification, fault-injection scope, evidence, remediation priority, and secure recovery criteria.

## Validation checklist
- Verify hardware root of trust and boot-stage transitions.
- Verify signing key provisioning, rotation, and revocation.
- Verify debug, recovery, update authenticity, and anti-rollback.
- Verify attestation and measured-boot evidence.
- Verify non-destructive verification and remediation.

## Guardrails
- Do not claim secure boot from a configuration flag alone or weaken production device controls.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
