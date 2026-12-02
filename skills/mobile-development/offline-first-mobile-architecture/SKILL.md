---
name: offline-first-mobile-architecture
description: Design mobile data flows for intermittent connectivity, local persistence, synchronization, conflict resolution, and recovery.
license: CC-BY-4.0
metadata:
  id: offline-first-mobile-architecture
  version: "1.0.0"
---

# Offline-First Mobile Architecture

## Workflow
1. Identify core user journeys that must work without connectivity.
2. Define local data ownership, persistence guarantees, and sensitive-data handling.
3. Model synchronization state, retry policy, idempotency, and conflict resolution.
4. Distinguish server-authoritative fields from client-editable state.
5. Design schema migrations for local databases and queued operations.
6. Bound queues, attachment sizes, retries, and local storage growth.
7. Handle logout, account switching, device loss, and revoked access safely.
8. Test offline startup, reconnect, duplicate delivery, clock skew, partial sync, and app upgrades.
9. Expose sync status and recoverable errors clearly to users.

## Guardrails
- Do not assume client clocks are authoritative.
- Avoid silent last-write-wins where it can destroy meaningful user edits.
- Protect cached personal data and define retention on logout.

## Output
Provide offline capability matrix, local schema, sync protocol, conflict policy, migration plan, and test matrix.
