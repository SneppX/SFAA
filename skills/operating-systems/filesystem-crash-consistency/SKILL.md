---
name: filesystem-crash-consistency
description: Analyze filesystem update ordering and crash recovery to preserve metadata and data invariants across power loss.
license: CC-BY-4.0
metadata:
  id: filesystem-crash-consistency
  version: "1.0.0"
---

# Filesystem Crash Consistency

## Workflow
1. Define filesystem model, storage assumptions, write barriers, journaling or copy-on-write behavior, and failure model.
2. Enumerate metadata and data invariants that must hold after recovery.
3. Map every multi-step update and persistence boundary.
4. Analyze reorderings, partial writes, torn sectors, cache flushes, and device behavior.
5. Define journaling, logging, checksumming, or copy-on-write rules for each invariant.
6. Build crash-point tests that interrupt operations at each persistence boundary.
7. Verify recovery is idempotent and does not expose dangling references or leaked allocations.
8. Test corruption detection and degraded recovery behavior.
9. Document hardware assumptions and limitations.

## Guardrails
- Do not assume a successful write call means data is durable.
- Never run destructive crash tests on valuable production data.
- Do not claim power-loss safety without a defined failure model and tests.

## Output
Provide invariants, write-order model, crash matrix, recovery logic, test evidence, and storage assumptions.
