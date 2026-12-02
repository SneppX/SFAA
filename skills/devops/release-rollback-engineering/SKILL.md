---
name: release-rollback-engineering
description: Design safe release rollback and forward-fix procedures that account for schema, state, compatibility, and partial deployment.
license: CC-BY-4.0
metadata:
  id: release-rollback-engineering
  version: "1.0.0"
---

# Release Rollback Engineering

## Workflow
1. Identify release artifacts, deployment stages, stateful dependencies, and rollback authority.
2. Classify changes as stateless, additive, destructive, or externally irreversible.
3. Define rollback compatibility across code, schema, messages, caches, and clients.
4. Prefer expand-migrate-contract patterns for data changes.
5. Establish health gates, abort thresholds, and automatic pause conditions.
6. Test rollback and forward-fix paths in representative environments.
7. Preserve prior artifacts and deployment metadata.
8. Define handling for partial rollouts, queued jobs, and mixed-version fleets.
9. Record recovery time and residual data reconciliation work.

## Guardrails
- Do not assume reverting code reverses data migrations or external side effects.
- Require explicit approval for irreversible operations.
- Do not publish a rollback plan that has never been exercised.

## Output
Provide change classification, compatibility matrix, rollback steps, forward-fix criteria, tests, and decision authority.
