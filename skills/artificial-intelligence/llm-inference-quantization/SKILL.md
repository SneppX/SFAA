---
name: llm-inference-quantization
description: Evaluate quantization quality, memory, prefill/decode latency, batching, KV cache, and hardware kernels.
license: CC-BY-4.0
metadata:
  id: llm-inference-quantization
  version: "1.1.0"
---

# LLM Inference Quantization

## Purpose
Evaluate quantization quality, memory, prefill/decode latency, batching, KV cache, and hardware kernels.

## Workflow
1. Fix model, tokenizer, calibration provenance, target hardware/runtime, precision baseline, and prompt/output distributions.
2. Choose candidate weight/activation/KV formats; document group size, scales, outliers, calibration, and kernel support.
3. Measure task quality on general and domain evaluations; inspect per-domain regressions and long-context behavior.
4. Benchmark prefill/decode separately across batch and sequence lengths; record tokens/sec, p50/p99, memory, and energy if available.
5. Profile kernel utilization, bandwidth, KV-cache growth, allocator fragmentation, and concurrency under serving limits.
6. Select quality/latency/memory tradeoff and define fallback precision, canary thresholds, and artifact metadata.

## Validation checklist
- Verify quantization format and calibration strategy.
- Verify task quality and domain-specific regression.
- Verify prefill/decode, batching, and KV-cache benchmarks.
- Verify kernel, bandwidth, memory, and concurrency profiling.
- Verify fallback precision and deployment gates.

## Guardrails
- No quality-parity claims from tiny evaluations or incomparable hardware.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
