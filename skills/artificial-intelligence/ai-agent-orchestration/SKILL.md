---
name: ai-agent-orchestration
description: Design multi-agent workflows with bounded delegation, explicit state, tool permissions, and measurable completion criteria.
license: CC-BY-4.0
metadata:
  id: ai-agent-orchestration
  version: "1.0.0"
---

# AI Agent Orchestration

## Workflow
1. Decide whether delegation is justified; prefer one agent for simple tasks.
2. Define task contracts, inputs, outputs, and ownership boundaries.
3. Limit delegation depth, fan-out, retries, and total execution budget.
4. Pass only necessary context and validate returned artifacts.
5. Enforce tool permissions outside agent prompts.
6. Define cancellation, timeout, partial failure, and human escalation.
7. Evaluate end-to-end task success, cost, latency, and error propagation.

## Quality rules
Avoid recursive delegation and duplicated ownership. Every subtask must have a verifiable output.
