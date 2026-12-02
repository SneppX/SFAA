# Manual Semantic-Overlap Review

Review date: 2026-12-02.

## Automated triage snapshot

The deterministic TF-IDF cosine audit scanned 161 skills and 164 agents. It compared 12,880 skill pairs and 13,366 agent pairs at a 0.24 review threshold.

- Skill pairs above threshold: 1.
- Agent pairs above threshold: 0.
- The highest skill score was 0.2501 for `compiler-frontends` and `language-parser-engineering`.
- The highest agent score was 0.2335 for `cryptographic-protocol-reviewer` and `api-idempotency-architect`, below the review threshold. No agent pair currently crosses the 0.24 threshold. The previously flagged firmware/secure-boot pair fell below threshold after its responsibility boundary was tightened.

Scores are ranking signals only. They are not proof of duplication or equivalence.

## Reviewed skill pairs

| Pair | Similarity | Decision | Boundary |
|---|---:|---|---|
| `compiler-frontends` / `language-parser-engineering` | 0.2501 | Keep both | Compiler front-end covers the source-to-semantic-representation pipeline, including AST design, name resolution, diagnostics, and phase handoff. Parser engineering specializes in grammar ambiguity, parser strategy, bounded recovery, complexity, and adversarial input. The skill descriptions explicitly cross-reference the other workflow. |
| `frontend-accessibility` / `web-accessibility-testing` | 0.2274 | Keep both | The first implements accessible components and interaction behavior; the second audits conformance and produces repeatable automated/manual defect evidence. |
| `database-query-plan-analysis` / `sql-query-optimization` | 0.2123 | Keep both | The first diagnoses existing execution plans and isolates bottlenecks; the second changes SQL/access patterns and validates semantic equivalence and workload effects. |
| `model-serving` / `model-serving-reliability` | 0.2067 | Keep both | The first owns model packaging, runtime integration, and inference API behavior; the second owns SLOs, capacity envelopes, overload protection, observability, resilience, and recovery. |

## Reviewed agent boundaries

| Pair | Similarity | Decision | Boundary |
|---|---:|---|---|
| `firmware-security-engineer` / `secure-boot-security-engineer` | Previously 0.2795; now below 0.24 | Keep both; boundary refined | Firmware security owns runtime attack surfaces, exposed interfaces, debug/manufacturing paths, memory isolation, DMA, and update-client integration. Secure-boot review owns the hardware root of trust, boot-stage verification, signing authorities, key lifecycle, measured boot, attestation, and anti-rollback policy. The firmware agent now explicitly excludes those boot-chain responsibilities and delegates them. |
| `cryptographic-protocol-reviewer` / `api-idempotency-architect` | 0.2335 | Keep both | Protocol review analyzes cryptographic roles, states, message binding, replay, downgrade, and key derivation. API idempotency designs request identity, duplicate execution, atomic effects, and retry semantics. |
| `numa-performance-engineer` / `virtual-memory-engineer` | 0.2318 | Keep both | NUMA analysis addresses CPU/memory locality and remote access; virtual-memory analysis addresses reclaim, page faults, pressure stalls, swap, and working-set behavior. |

## Remediation from review

The `accessibility-engineer` agent previously described itself as an accessibility evaluator while requiring the implementation-oriented `frontend-accessibility` skill. Its role, responsibilities, outputs, and optional testing dependency are now aligned with implementation. Formal audits remain the responsibility of `web-accessibility-test-engineer`. A dedicated implementation evaluation case was added. Focused cases now also cover parser recovery, database plan diagnosis, semantic-preserving SQL optimization, inference-service implementation, serving reliability, and manual accessibility testing, exercising the highest-overlap boundaries.

No entries were merged or deleted: the reviewed pairs have complementary task boundaries. All entries remain experimental pending host-specific behavioral evaluations and human approval.

## Repeat the audit

```sh
python -m skills_for_all.semantic_audit --root . --threshold 0.24 --top 30
```
