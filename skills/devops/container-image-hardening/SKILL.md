---
name: container-image-hardening
description: Reduce container image attack surface through minimal bases, reproducible builds, least privilege, provenance, and vulnerability triage.
license: CC-BY-4.0
metadata:
  id: container-image-hardening
  version: "1.0.0"
---

# Container Image Hardening

## Workflow
1. Inventory base images, packages, build stages, runtime dependencies, and image consumers.
2. Prefer maintained minimal base images and pin immutable digests for release builds.
3. Use multi-stage builds to exclude compilers, package managers, and build artifacts from runtime images.
4. Run as a non-root user with a read-only filesystem and narrowly scoped capabilities where practical.
5. Remove unnecessary shells, utilities, package caches, and default credentials.
6. Generate an SBOM and scan operating-system and application dependencies.
7. Triage findings by exploitability, reachability, exposure, and available fixes.
8. Verify image signatures and provenance in deployment policy where supported.
9. Test runtime behavior, health checks, filesystem needs, and rollback before rollout.

## Guardrails
- Do not suppress vulnerabilities solely to achieve a clean report.
- Do not use unmaintained or floating base tags for production releases.
- Do not assume a scanner finding proves exploitability or that no findings proves safety.

## Output
Provide hardened Dockerfile changes, base-image rationale, SBOM, findings triage, runtime constraints, and verification evidence.
