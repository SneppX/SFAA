---
name: dns-resilience-architecture
description: Design authoritative and recursive redundancy, caching, DNSSEC rollover, recovery, and failure observability.
license: CC-BY-4.0
metadata:
  id: dns-resilience-architecture
  version: "1.1.0"
---

# DNS Resilience Architecture

## Purpose
Design authoritative and recursive redundancy, caching, DNSSEC rollover, recovery, and failure observability.

## Workflow
1. Map registrar, registry, authoritative providers, recursive resolvers, delegation, DNSSEC DS/DNSKEY, and owners.
2. Identify single points across accounts, regions, networks, APIs, nameservers, and recovery contacts.
3. Set TTL/caching by record criticality; account for negative caching, stale answers, resolver diversity, and propagation.
4. Design DNSSEC signing-key rollover and DS update with prepublication, validation, and emergency recovery.
5. Monitor authoritative reachability, resolution success, SERVFAIL, DNSSEC validation, latency, and delegation integrity.
6. Exercise provider outage, registrar lockout, key rollover failure, and resolver inconsistency; measure recovery.

## Validation checklist
- Verify registrar/delegation/authoritative/recursive dependencies.
- Verify provider and account-level redundancy.
- Verify TTL, negative caching, and resolver behavior.
- Verify DNSSEC rollover and emergency recovery.
- Verify multi-resolver monitoring and outage exercises.

## Guardrails
- Do not assume instant DNS propagation or disable DNSSEC validation as a blanket workaround.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
