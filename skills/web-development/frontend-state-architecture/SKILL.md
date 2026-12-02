---
name: frontend-state-architecture
description: Separate server cache, UI, URL, form, and offline state with explicit invalidation and race handling.
license: CC-BY-4.0
metadata:
  id: frontend-state-architecture
  version: "1.1.0"
---

# Frontend State Architecture

## Purpose
Separate server cache, UI, URL, form, and offline state with explicit invalidation and race handling.

## Workflow
1. Inventory state by owner/lifetime: server entities, derived cache, ephemeral UI, URL, forms, and offline mutations.
2. Define source of truth, cache keys, identity, freshness, invalidation, optimistic updates, and rollback semantics.
3. Specify cancellation, stale-response protection, deduplication, pagination, and race handling for concurrent requests.
4. Keep shareable filters/navigation in URL; isolate form drafts and transient UI state from server cache.
5. Design offline mutation queue, conflict policy, retry/idempotency, and reconciliation if offline behavior is required.
6. Test state transitions/failures and measure rerenders, cache hit rate, stale display, and memory growth.

## Validation checklist
- Verify state ownership and lifetime.
- Verify cache keys, invalidation, optimistic updates, and rollback.
- Verify races, cancellation, stale responses, and deduplication.
- Verify URL, form, UI, and offline state separation.
- Verify consistency and rendering performance.

## Guardrails
- Do not duplicate server state without synchronization or persist credentials/secrets in browser storage.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
