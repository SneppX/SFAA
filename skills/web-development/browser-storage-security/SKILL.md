---
name: browser-storage-security
description: Review browser persistence and client-side state for token exposure, cross-origin boundaries, lifecycle risks, and data retention.
license: CC-BY-4.0
metadata:
  id: browser-storage-security
  version: "1.0.0"
---

# Browser Storage Security

## Workflow

1. Inventory cookies, localStorage, sessionStorage, IndexedDB, Cache API, and service-worker caches.
2. Classify each stored value by sensitivity, lifetime, origin, and required access context.
3. Prefer HttpOnly Secure SameSite cookies or short-lived in-memory tokens where appropriate.
4. Review XSS exposure, cross-tab synchronization, logout invalidation, and device-sharing scenarios.
5. Check cache partitioning, service-worker scope, and stale authenticated responses.
6. Test expiry, revocation, refresh races, and account switching with synthetic users.
7. Document retention, deletion, and incident response behavior for persisted client state.

## Failure modes and controls

- Never store long-lived bearer credentials in JavaScript-readable storage without a documented threat analysis.
- Do not assume clearing one storage API clears service-worker or HTTP caches.

## Deliverables

- Client storage inventory and data classification
- Threat analysis and mitigation matrix
- Logout, revocation, and cache-clearing test evidence

## Quality gate

The work is complete only when assumptions, scope, evidence, and limitations are explicit and another reviewer can reproduce the key conclusions.
