---
name: ai-model-risk-assessment
description: Assess AI system risks across intended use, data, model behavior, human oversight, security, and deployment context.
license: CC-BY-4.0
metadata:
  id: ai-model-risk-assessment
  version: "1.0.0"
---

# AI Model Risk Assessment

## Workflow
1. Define system purpose, users, affected parties, deployment context, and prohibited uses.
2. Inventory models, datasets, prompts, tools, retrieval sources, and external dependencies.
3. Identify failure modes across correctness, robustness, privacy, security, fairness, misuse, and human factors.
4. Estimate severity, likelihood, exposure, detectability, and reversibility for each risk.
5. Define mitigations such as access boundaries, evaluations, human review, rate limits, monitoring, and fallback behavior.
6. Test representative, boundary, adversarial, and misuse scenarios.
7. Document residual risks, assumptions, limitations, and accountable owners.
8. Establish deployment gates and triggers for reassessment after model or data changes.

## Guardrails
- Do not claim a model is safe based on a single benchmark.
- Avoid unsupported legal or regulatory compliance claims.
- Distinguish measured results from qualitative judgment.

## Output
Provide system inventory, risk register, evaluation plan, mitigations, residual risks, and release gates.
