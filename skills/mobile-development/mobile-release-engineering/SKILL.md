---
name: mobile-release-engineering
description: Plan reproducible mobile releases across signing, build variants, store delivery, staged rollout, and rollback.
license: CC-BY-4.0
metadata:
  id: mobile-release-engineering
  version: "1.0.0"
---

# Mobile Release Engineering

## Workflow
1. Identify platforms, application IDs, supported OS versions, release channels, and distribution constraints.
2. Make builds reproducible by pinning toolchains and dependencies and recording source revision.
3. Separate debug, internal, beta, and production configuration; exclude test credentials from release artifacts.
4. Protect signing keys and provisioning credentials with least-privilege storage and documented rotation.
5. Validate version codes, entitlements, permissions, privacy disclosures, symbols, and package metadata.
6. Run unit, integration, UI, accessibility, startup, upgrade, and offline tests as appropriate.
7. Inspect artifacts for secrets, unexpected permissions, debug flags, and dependency risks.
8. Use staged distribution with health signals and explicit promotion gates.
9. Define rollback, disablement, hotfix, and user-data migration procedures before rollout.
10. Archive signed artifacts, checksums, provenance, release notes, and test evidence.

## Guardrails
- Never commit signing keys, certificates, passwords, or store credentials.
- Do not claim reproducibility without an independent rebuild or equivalent evidence.
- Treat data migrations as compatibility-sensitive changes.

## Output
Provide release checklist, build provenance, artifact inventory, rollout gates, monitoring signals, and rollback plan.
