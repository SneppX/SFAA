---
name: game-anti-cheat-threat-modeling
description: Model tampering and automation; prioritize server authority, privacy, explainability, and fair appeals.
license: CC-BY-4.0
metadata:
  id: game-anti-cheat-threat-modeling
  version: "1.1.0"
---

# Game Anti-Cheat Threat Modeling

## Purpose
Model tampering and automation; prioritize server authority, privacy, explainability, and fair appeals.

## Workflow
1. Map client/server trust boundaries, game economy, authoritative state, competitive assets, and attacker capabilities.
2. Identify client-trusted inputs such as damage, movement, inventory, cooldowns, matchmaking, and economy transactions.
3. Move critical validation server-side; define rate, physics, sequence, and transaction invariants with bounded tolerance.
4. Assess tampering, automation, replay, packet manipulation, memory modification, and collusion without building cheat tooling.
5. Design telemetry minimization, retention, access, false-positive review, appeals, and player transparency.
6. Validate detection on labeled benign/adversarial sets and stage enforcement with human review and rollback.

## Validation checklist
- Verify client/server trust boundaries and attacker capabilities.
- Verify server-side gameplay and economy invariants.
- Verify tampering, automation, replay, and packet manipulation.
- Verify privacy-safe telemetry and appeal process.
- Verify false-positive validation and human review.

## Guardrails
- No invasive surveillance, cheat distribution, or punitive action based solely on unreviewed probabilistic signals.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
