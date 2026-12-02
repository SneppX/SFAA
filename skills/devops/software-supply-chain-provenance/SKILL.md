---
name: software-supply-chain-provenance
description: Establish traceable software build provenance, dependency integrity, SBOMs, signing, and release verification.
license: CC-BY-4.0
metadata:
  id: software-supply-chain-provenance
  version: "1.0.0"
---

# Software Supply Chain Provenance

## Workflow
1. Map source repositories, dependency sources, build runners, artifact stores, signing identities, and release destinations.
2. Pin workflow actions and critical build dependencies to immutable versions or digests.
3. Apply least-privilege permissions and avoid exposing write credentials to untrusted pull-request code.
4. Produce an SBOM and record source revision, build environment, dependencies, and artifact digests.
5. Generate signed provenance using a documented standard supported by the release platform.
6. Verify signatures and provenance at artifact promotion or deployment boundaries.
7. Separate build permission from release authorization; require explicit approval for publication.
8. Retain evidence and define revocation and incident response for compromised dependencies or signing identities.

## Guardrails
- Do not claim reproducible builds without independent verification.
- Do not treat a signature as proof that source code is trustworthy.
- Never store signing keys in source control or print credentials in logs.

## Output
Provide threat model, pinned dependency inventory, permissions review, SBOM, provenance verification steps, and release policy.
