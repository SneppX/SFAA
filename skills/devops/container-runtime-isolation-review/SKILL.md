---
name: container-runtime-isolation-review
description: Assess namespaces, cgroups, capabilities, seccomp, mounts, rootless operation, and host exposure.
license: CC-BY-4.0
metadata:
  id: container-runtime-isolation-review
  version: "1.1.0"
---

# Container Runtime Isolation Review

## Purpose
Assess namespaces, cgroups, capabilities, seccomp, mounts, rootless operation, and host exposure.

## Workflow
1. Inventory runtime, kernel, user namespaces, privileges, capabilities, seccomp/LSM, and host configuration.
2. Map PID, mount, network, IPC, UTS, and user namespace boundaries and host namespace sharing.
3. Review mounts, devices, sockets, proc/sys exposure, writable paths, secrets mounts, and propagation.
4. Inspect capabilities, no-new-privileges, seccomp, LSM, cgroup limits, and rootless/userns behavior.
5. Threat-model kernel surface, runtime socket compromise, breakout, and cross-workload access.
6. Validate with static policy checks and isolated negative tests; document residual shared-kernel risk.

## Validation checklist
- Verify namespace and host-sharing boundaries.
- Verify capabilities, seccomp, LSM, and privilege escalation.
- Verify mounts, devices, sockets, and host exposure.
- Verify rootless operation and cgroup limits.
- Verify authorized isolated validation and residual risk.

## Guardrails
- No unauthorized container-escape testing; containers are not hardware-isolated virtual machines.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
