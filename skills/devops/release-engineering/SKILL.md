---
name: release-engineering
description: Prepare safe, reproducible software releases with versioning, provenance, artifact verification, rollback planning, and clear release notes.
license: CC-BY-4.0
metadata:
  id: release-engineering
  version: "1.0.0"
---

# Release Engineering

## Workflow

1. Confirm release scope, version policy, supported platforms, and approval authority.
2. Verify source state, tests, dependency changes, and license notices.
3. Build artifacts in a reproducible or documented environment.
4. Generate checksums and provenance where supported.
5. Verify signatures and artifacts independently before publication.
6. Prepare release notes with breaking changes and upgrade steps.
7. Publish only after explicit authorization and required checks pass.
8. Define rollback, revocation, and incident communication procedures.

## Safety

Never publish from an unreviewed working tree or expose signing keys. Do not claim artifact provenance without verifiable evidence.
