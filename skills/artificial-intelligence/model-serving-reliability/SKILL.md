---
name: model-serving-reliability
description: Engineer reliable model-serving systems with capacity planning, latency budgets, batching, health checks, and graceful degradation.
license: CC-BY-4.0
metadata:
  id: model-serving-reliability
  version: "1.0.0"
---

# Model Serving Reliability

## Workflow
1. Define model, request profile, SLOs, latency percentiles, throughput, availability, and hardware constraints.
2. Establish baseline load and resource utilization across CPU, GPU, memory, network, and storage.
3. Profile preprocessing, tokenization, queueing, inference, postprocessing, and network overhead separately.
4. Evaluate batching, concurrency, caching, quantization, and model parallelism against quality and latency constraints.
5. Bound queues, request sizes, context lengths, and per-tenant resource consumption.
6. Design readiness, liveness, overload rejection, timeout, cancellation, and graceful shutdown behavior.
7. Test cold starts, traffic spikes, dependency failures, hardware saturation, and model reloads.
8. Monitor latency distributions, queue depth, token throughput, errors, saturation, and model version.
9. Define safe fallback and rollback behavior before changing serving configuration.

## Guardrails
- Do not claim throughput from synthetic tests without workload context.
- Do not silently degrade model quality or security controls to meet latency targets.
- Protect prompts, outputs, and model artifacts according to data classification.

## Output
Provide capacity model, performance profile, SLOs, overload policy, failure tests, dashboards, and rollback plan.
