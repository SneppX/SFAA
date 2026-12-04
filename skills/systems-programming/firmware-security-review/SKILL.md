---
name: firmware-security-review
description: Assess embedded firmware attack surfaces across interfaces, debug, memory isolation, DMA, update mechanisms, manufacturing, and device lifecycle.
license: CC-BY-4.0
metadata:
  id: firmware-security-review
  version: "1.2.0"
---

# Firmware Security Review

## Scope
Review firmware as an embedded software and device attack surface. Cover privileged tasks, exposed interfaces, memory protection, DMA, debug, manufacturing, update transport, and lifecycle. Treat secure boot as one control in the wider firmware security posture; use a dedicated boot-chain review when stage-by-stage trust is the primary question.

## Workflow
1. Inventory hardware revisions, firmware components, privileged tasks, interfaces, update transports, service modes, and supported lifecycle states.
2. Map trust boundaries between firmware components, operating systems, peripherals, DMA-capable devices, radios, and external hosts.
3. Assess memory safety, isolation, privilege transitions, secure storage, key access, and fault containment.
4. Inspect JTAG, SWD, UART, diagnostic commands, manufacturing credentials, service ports, and field-debug controls.
5. Review update package parsing, manifests, signing, transport authentication, atomic installation, recovery, and fleet rollout controls.
6. Assess DMA protections, peripheral configuration, boot configuration, rollback controls, and device identity as supporting security controls.
7. Define authorized lab tests for malformed inputs, interface abuse, fault handling, power loss, and update failures.
8. Document exploitability, affected revisions, firmware provenance, severity, mitigations, and safe rollback.

## Validation checklist
- Exposed interfaces and privileged commands are inventoried.
- Memory isolation, DMA, and peripheral trust boundaries are assessed.
- Debug and manufacturing paths are disabled or strongly controlled in deployed states.
- Update parsing, authenticity, atomicity, and recovery are tested.
- Findings are tied to exact hardware and firmware revisions.

## Guardrails
- No unauthorized secret extraction, destructive production-device testing, or firmware modification outside authorized lab scope.
- Do not treat secure boot alone as evidence that runtime firmware is secure.
- Separate measured evidence from assumptions and vendor assertions.

## Deliverables
Provide an attack-surface inventory, trust-boundary diagram, interface and update findings, revision-specific evidence, lab test plan, remediation priorities, and residual risks.

## Boundary with IoT device security assessment

This workflow focuses on firmware software and its execution environment: privileged tasks, memory safety, isolation, DMA, debug/manufacturing interfaces, update parsing, and firmware lifecycle controls. It does not replace a whole-device assessment of provisioning, radios, external services, physical exposure, and product safety; use `iot-device-security-assessment` for that broader device-level review.
