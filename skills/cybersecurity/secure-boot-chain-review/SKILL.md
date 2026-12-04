---
name: secure-boot-chain-review
description: Verify the cryptographic chain of trust from hardware root through each boot stage, including measured boot, anti-rollback, attestation, and recovery.
license: CC-BY-4.0
metadata:
  id: secure-boot-chain-review
  version: "1.2.0"
---

# Secure Boot Chain Review

## Scope
Analyze whether each boot stage authenticates the next stage and whether trust remains intact across provisioning, updates, recovery, and device lifecycle transitions. Treat peripheral interfaces and general firmware attack surface as context unless they alter boot trust.

## Workflow
1. Map immutable hardware roots, ROM code, first-stage loader, subsequent boot stages, firmware handoffs, and signing authorities.
2. Draw the trust-transition graph and identify every executable image, verification decision, key, certificate, and policy input.
3. Verify signature algorithms, key storage, provisioning, rotation, revocation, certificate parsing, and per-device identity.
4. Verify anti-rollback counters and version policy at every stage, including recovery and factory reset.
5. Trace measured-boot events, PCR or equivalent measurements, attestation identity, quote validation, and relying-party policy.
6. Examine debug unlock, recovery, update interruption, power loss, and fallback paths specifically for trust bypass or downgrade.
7. Define non-destructive lab verification for valid, invalid, revoked, downgraded, corrupted, and interrupted images.
8. Record trust assumptions, evidence gaps, attack paths, remediation order, and secure recovery criteria.

## Validation checklist
- Every executable transition has an explicit authenticated trust decision.
- Signing keys have controlled provisioning, rotation, revocation, and recovery.
- Rollback policy covers normal boot, update, recovery, and reset paths.
- Measured-boot evidence is bound to a device identity and verified by a relying party.
- Failure paths do not silently fall back to unauthenticated code.

## Guardrails
- A secure-boot configuration flag is not proof of a verified chain.
- Distinguish measured evidence from vendor claims and architectural assumptions.
- Do not weaken production controls or perform device tests outside authorized lab scope.

## Deliverables
Provide a boot trust graph, stage-by-stage verification table, key lifecycle findings, rollback and recovery analysis, attestation assessment, reproducible lab test plan, and prioritized residual risks.

## Boundary with firmware boot reconstruction

This review evaluates the security properties of each trust transition: authentication decisions, signing authority, key lifecycle, rollback policy, measured boot, attestation, and recovery trust. Use `firmware-boot-chain-reconstruction` to reconstruct image layout and boot-stage sequence from artifacts; reconstruction evidence supports this review but is not itself proof that the chain of trust is secure.
