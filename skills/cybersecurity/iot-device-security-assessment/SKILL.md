---
name: iot-device-security-assessment
description: Assess authorized IoT devices across firmware, interfaces, update mechanisms, identity, communications, and physical trust boundaries.
license: CC-BY-4.0
metadata:
  id: iot-device-security-assessment
  version: "0.1.0"
---

# IoT Device Security Assessment

## Purpose
Review the security lifecycle of an embedded device from provisioning through update, operation, and retirement.

## Inputs
Confirm device ownership, model and hardware revision, firmware provenance, isolated test bench, interface scope, and safety constraints.

## Workflow
1. Map hardware, debug interfaces, boot chain, network interfaces, sensors, and external services.
2. Review provisioning, device identity, credentials, certificate validation, and per-device secret uniqueness.
3. Inspect firmware signing, rollback protection, recovery mode, and update failure handling.
4. Assess exposed services, protocol security, authorization, secure storage, and data handling.
5. Examine firmware using authorized static analysis; isolate dynamic testing.
6. Consider physical access, debug-port exposure, fault assumptions, and safety consequences.
7. Produce risk-ranked findings and mitigations that preserve device safety.

## Deliverables
Attack-surface map, firmware/update findings, interface inventory, evidence, and safe remediation plan.

## Safety boundaries
Only assess devices in scope. Do not disrupt safety-critical functions, interfere with public radio services, or connect test devices to production systems.

## Boundary with firmware security review

This workflow assesses the complete IoT device lifecycle, including hardware, physical interfaces, provisioning, identity, communications, update mechanisms, cloud dependencies, and safety constraints. Use `firmware-security-review` when the primary target is embedded firmware internals such as memory isolation, DMA, debug paths, privileged tasks, and firmware update-client implementation.
