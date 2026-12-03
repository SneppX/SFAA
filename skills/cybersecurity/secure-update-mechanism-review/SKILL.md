---
name: secure-update-mechanism-review
description: Evaluate software update systems for authenticity, integrity, rollback resistance, staged rollout safety, and recovery behavior.
license: CC-BY-4.0
metadata:
  id: secure-update-mechanism-review
  version: "0.1.0"
---

# Secure Update Mechanism Review

## Purpose
Determine whether an updater installs authorized releases and recovers safely from interruption, compromise, or incompatibility.

## Inputs
Gather updater source, metadata format, signing trust model, package-manager behavior, installation context, and rollback design. Never request private signing keys.

## Workflow
1. Trace trust from discovery through parsing, artifact selection, download, verification, installation, and restart.
2. Review publisher identity, signatures or attestations, hash binding, TLS, and metadata freshness.
3. Check version ordering, downgrade policy, yanked releases, platform compatibility, and dependency constraints.
4. Assess privilege boundaries, package-manager detection, install scope, and command construction.
5. Review atomicity, backup strategy, interrupted-update recovery, and post-install verification.
6. Test malformed metadata, oversized responses, unavailable endpoints, and tampered fixtures.
7. Recommend trust-root lifecycle and release validation gates.

## Deliverables
Trust-flow diagram, attack scenarios, verified controls, gaps, and prioritized remediation.

## Safety boundaries
Use synthetic artifacts and test environments. Never replace production metadata, publish packages, or access signing secrets during review.
