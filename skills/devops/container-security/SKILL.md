---
name: container-security
description: Build and run containers with minimal images, controlled privileges, provenance, and reproducible configuration.
license: CC-BY-4.0
metadata:
  id: container-security
  version: "1.0.0"
---

# Container Security

1. Inspect base image provenance, maintenance status, and supported architecture.
2. Use multi-stage builds and remove unnecessary packages and build tools.
3. Run as non-root and drop capabilities not required by the workload.
4. Use read-only filesystems and resource limits where feasible.
5. Scan dependencies and image layers for vulnerabilities and secrets.
6. Pin important image references and produce SBOM/provenance where supported.
7. Validate runtime policy, network exposure, and mounted secrets.
8. Rebuild regularly and document remediation exceptions.

Never bake secrets into images. Image scanning does not replace runtime isolation.
