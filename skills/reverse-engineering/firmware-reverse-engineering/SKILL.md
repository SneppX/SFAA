---
name: firmware-reverse-engineering
description: Examine lawfully obtained firmware images through format identification, partition mapping, filesystem extraction, component inventory, configuration review, and reproducible findings.
license: CC-BY-4.0
metadata:
  id: firmware-reverse-engineering
  version: "0.1.0"
---

# Firmware Reverse Engineering

## Authorization and preservation
Use firmware obtained lawfully from devices you own or are authorized to assess. Preserve the original image, record its hash and source, and do not flash modified images onto production devices.

## Workflow
1. Identify container format, architecture, endianness, compression, signatures, and partition boundaries.
2. Extract filesystems using trusted tools in a disposable environment and preserve extraction logs.
3. Inventory boot chain, kernel, device tree, services, update mechanism, libraries, and configuration files.
4. Review trust anchors, signature verification, rollback protection, debug interfaces, default credentials handling, and exposed services.
5. Analyze binaries with static techniques and use emulation only where it is safe and appropriate.
6. Document component versions, likely vulnerabilities, uncertainty, and safe validation options.

## Deliverables
Provide source hash, extraction method, partition map, component inventory, security observations, and remediation guidance.

## Safety boundaries
Do not bypass device ownership protections, extract user data, or deploy modified firmware to devices without explicit authorization and recovery planning.
