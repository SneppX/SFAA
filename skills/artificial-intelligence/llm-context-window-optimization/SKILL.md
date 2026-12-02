---
name: llm-context-window-optimization
description: Compress and select context while preserving constraints, provenance, uncertainty, and instruction hierarchy.
license: CC-BY-4.0
metadata:
  id: llm-context-window-optimization
  version: "1.1.0"
---

# LLM Context Window Optimization

## Purpose
Compress and select context while preserving constraints, provenance, uncertainty, and instruction hierarchy.

## Workflow
1. Partition context by authority/trust: policy, current user intent, durable facts, task state, and untrusted retrieved content.
2. Extract atomic facts with source, timestamp, confidence, scope, and expiry; preserve constraints and contradictions.
3. Rank context by task relevance, recency, reliability, dependency, and token cost rather than recency alone.
4. Compress repetition into structured summaries while retaining exceptions, negations, identifiers, and provenance.
5. Reserve budget for current instructions, tool results, citations, and output; never truncate high-priority constraints.
6. Evaluate adversarial/long-running tasks for constraint retention, attribution, contradiction handling, and answer quality.

## Validation checklist
- Verify trusted instruction hierarchy and untrusted retrieval.
- Verify fact provenance, confidence, scope, and freshness.
- Verify task relevance and token-budget prioritization.
- Verify lossless handling of negation and exceptions.
- Verify long-horizon retention and contradiction tests.

## Guardrails
- Never discard safety constraints, explicit user requirements, provenance, or trusted instruction hierarchy.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
