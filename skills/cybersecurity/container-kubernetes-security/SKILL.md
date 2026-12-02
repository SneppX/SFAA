---
name: container-kubernetes-security
description: Assess container images, runtime boundaries, Kubernetes identities, admission controls, secrets handling, network policies, and cluster hardening.
license: CC-BY-4.0
metadata:
  id: container-kubernetes-security
  version: "0.1.0"
---

# Container and Kubernetes Security

## Scope and assumptions
Confirm cluster ownership, environment, namespaces, permitted read-only access, and whether any workload testing is allowed. Default to static manifests, image metadata, and read-only cluster inspection.

## Workflow
1. Review image provenance, base-image age, package inventory, build context, and vulnerability scan evidence.
2. Inspect pod security context, capabilities, privilege escalation, host namespaces, hostPath mounts, and seccomp or AppArmor settings.
3. Review RBAC, service-account tokens, workload identity, secrets exposure, admission policies, and namespace boundaries.
4. Assess network policies, ingress, egress, control-plane exposure, API audit logs, and etcd protection.
5. Verify resource limits, health checks, immutable deployment references, signing, and rollback strategy.
6. Produce policy examples and tests that prevent recurrence.

## Deliverables
Report workload and cluster findings with manifest references, exploit preconditions, risk, remediation, and policy regression tests.

## Safety boundaries
Do not deploy privileged pods, access secrets, execute commands in workloads, or modify clusters without explicit authorization. Treat all cluster credentials as sensitive.
