---
name: web-caching-strategy
description: Design safe HTTP, application, and CDN caching policies that improve latency while preserving freshness, privacy, and authorization boundaries.
license: CC-BY-4.0
metadata:
  id: web-caching-strategy
  version: "1.0.0"
---

# Web Caching Strategy

## Workflow
1. Map request paths, response classes, authentication state, data sensitivity, and freshness requirements.
2. Identify browser, service worker, reverse proxy, application, and CDN cache layers.
3. Define cache keys using every response-varying dimension, including locale and content negotiation.
4. Set explicit freshness and revalidation behavior with HTTP cache directives and validators.
5. Keep personalized, authenticated, and sensitive responses private unless isolation is proven.
6. Design invalidation and versioning for deploys, content changes, and emergency revocation.
7. Test hits, misses, revalidation, stale responses, concurrent fills, and purge propagation.
8. Assess cache poisoning, key confusion, and cross-user leakage.
9. Measure hit ratio, origin load, tail latency, and staleness against user objectives.
10. Document ownership, purge controls, incident response, and rollback behavior.

## Guardrails
- Never cache authorization decisions or private responses across users without proven isolation.
- Do not assume CDN configuration safely overrides origin headers.
- Treat untrusted headers and query parameters as cache-key attack inputs.
- Do not optimize hit ratio at the expense of correctness or freshness.

## Output
A cache-layer map, key design, HTTP policy, invalidation plan, security test matrix, and performance measurement plan.
