---
name: deterministic-game-simulation
description: Build fixed-step deterministic simulation with controlled inputs, RNG, serialization, replay hashes, and rollback.
license: CC-BY-4.0
metadata:
  id: deterministic-game-simulation
  version: "1.1.0"
---

# Deterministic Game Simulation

## Purpose
Build fixed-step deterministic simulation with controlled inputs, RNG, serialization, replay hashes, and rollback.

## Workflow
1. Define simulation boundary, authoritative state, tick rate, input sampling, determinism guarantees, and target platforms.
2. Use fixed-step simulation and stable entity/update ordering; isolate rendering, wall-clock time, threads, and nondeterministic APIs.
3. Control random streams with explicit seeds and per-system ownership; define numeric and floating-point constraints.
4. Serialize all simulation-relevant state canonically, including timers, RNG state, entity IDs, and schema version.
5. Generate per-tick/checkpoint state hashes and compare replay runs across machines, builds, and rollback windows.
6. Test packet delay, input reorder, frame-rate variation, save/load, rollback, and desync diagnostics.

## Validation checklist
- Verify fixed-step ticks and stable update ordering.
- Verify nondeterministic API and RNG control.
- Verify numeric representation and cross-platform limits.
- Verify canonical state serialization and replay hashes.
- Verify rollback, replay, and desync diagnostics.

## Guardrails
- Do not claim cross-platform determinism without repeatable state-hash evidence on the declared platform matrix.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
