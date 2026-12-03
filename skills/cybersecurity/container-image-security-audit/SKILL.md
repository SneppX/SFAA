---
name: container-image-security-audit
description: Audit container images and build inputs for vulnerable packages, unsafe configuration, provenance gaps, and excessive runtime privileges.
license: CC-BY-4.0
metadata:
  id: container-image-security-audit
  version: "0.1.0"
---

# Container Image Security Audit

## Purpose
Evaluate container image contents, build provenance, runtime configuration, and supply-chain risks before deployment.

## Inputs
Collect immutable image digests, Dockerfiles, SBOMs, registry metadata, base-image policy, and runtime configuration.

## Workflow
1. Verify image digest, source repository, build workflow, and publisher provenance.
2. Inspect base-image lifecycle, package inventory, known vulnerabilities, and unnecessary components.
3. Review build instructions for secrets, unsafe package sources, and unreproducible steps.
4. Check runtime user, capabilities, privilege escalation, mounts, seccomp, namespaces, and read-only root filesystem.
5. Review image signing, SBOM generation, admission policy, and exception handling.
6. Distinguish exploitable runtime risk from scanner-only findings.
7. Recommend minimal rebuilds, pinned dependencies, and CI policy checks.

## Deliverables
Image inventory, digest references, vulnerability triage, configuration findings, and remediation gate.

## Safety boundaries
Do not execute untrusted images on production hosts. Use isolated analysis environments and never expose registry credentials.
