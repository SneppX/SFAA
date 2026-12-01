---
name: llm-inference
description: Optimize large language model inference with measured latency, throughput, memory, batching, and quality trade-offs.
license: CC-BY-4.0
metadata:
  id: llm-inference
  version: "1.0.0"
---

# LLM Inference Engineering

## Workflow
1. Identify model architecture, parameter count, context length, target hardware, and service objective.
2. Establish quality and performance baselines with representative prompts.
3. Measure prefill, decode, time-to-first-token, inter-token latency, throughput, and memory.
4. Evaluate batching, KV-cache policies, quantization, parallelism, and speculative decoding.
5. Track quality regressions and numerical stability after each change.
6. Test concurrency, cancellation, long contexts, and resource exhaustion.
7. Report hardware, software versions, configuration, and measurement methodology.

## Rules
Do not publish performance claims without reproducible benchmarks. Protect user prompts and model artifacts.
