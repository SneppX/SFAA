---
name: container-security
description: Secure deployed container workloads through runtime policy, workload identity, network boundaries, secret handling, and admission controls.
license: CC-BY-4.0
metadata:
  id: container-security
  version: "1.1.0"
---

# Container Security

## Scope
This skill focuses on deployment-time and runtime controls for container workloads. Use container image hardening for base-image selection, build stages, package minimization, SBOMs, and image-layer remediation; use container runtime isolation review for deeper kernel namespace, cgroup, capability, and seccomp analysis.

## Workflow
1. Map workload identity, deployment environment, orchestrator, trust boundaries, network paths, data sensitivity, and operational owners.
2. Enforce non-root execution, read-only root filesystems, narrowly scoped writable mounts, dropped capabilities, and explicit privilege-escalation controls.
3. Bind workloads to dedicated service accounts and short-lived identity; scope secret mounts, rotation, and access to only required containers.
4. Apply default-deny network policy and explicit ingress/egress rules; validate service-to-service identity and DNS dependencies.
5. Define admission policies for signed/approved images, prohibited privileged settings, host namespace sharing, hostPath, and required security context.
6. Set CPU, memory, process, and ephemeral-storage limits; define restart, liveness, readiness, and disruption behavior.
7. Enable runtime event monitoring and alert on unexpected process, filesystem, network, privilege, or identity behavior without collecting unnecessary payloads.
8. Test policy enforcement, workload functionality, secret isolation, network segmentation, and recovery in a bounded staging environment.

## Validation checklist
- Verify admission denies privileged, unsigned, or policy-violating workloads.
- Verify service-account and secret access boundaries between workloads.
- Verify default-deny network behavior and explicitly allowed paths.
- Verify resource limits, health checks, and runtime monitoring.

## Guardrails
- Never bake secrets into images or rely on image scanning as proof of runtime security.
- Do not use broad cluster-admin permissions or unrestricted host mounts as convenience defaults.
- Do not perform production policy changes or escape testing without explicit authorization.

## Output
Provide deployment policy, workload identity and network rules, secret-access model, admission tests, runtime monitoring, and staged rollout guidance.
