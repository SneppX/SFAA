---
name: distributed-tracing-instrumentation
description: Instrument distributed request paths with context propagation, span semantics, sampling, and privacy-aware diagnostics.
license: CC-BY-4.0
metadata:
  id: distributed-tracing-instrumentation
  version: "1.0.0"
---

# Distributed Tracing Instrumentation

## Workflow
1. Map synchronous and asynchronous service boundaries
2. define span names and stable attributes
3. propagate W3C Trace Context across HTTP, RPC, and messaging
4. preserve parentage across retries and fan-out
5. choose head or tail sampling with cost and bias documented
6. bound cardinality and exclude credentials and payloads
7. test propagation, dropped spans, clock skew, and partial traces
8. correlate traces with metrics and structured logs
9. measure overhead and storage cost
10. document gaps and retention.

## Guardrails
- Never put secrets or raw request bodies in spans.
- Do not claim trace completeness when sampling or drops occur.

## Output
A service map, span contract, propagation design, sampling policy, privacy review, integration tests, and cost model.
