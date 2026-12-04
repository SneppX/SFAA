---
name: fuzz-testing-campaigns
description: Plan reproducible, coverage-guided fuzzing campaigns for parsers, protocol handlers, file formats, and untrusted input boundaries.
license: CC-BY-4.0
metadata:
  id: fuzz-testing-campaigns
  version: "1.0.0"
---

# Fuzz Testing Campaigns

## Workflow

1. Define the parser or interface boundary, threat model, and safe execution limits.
2. Build a minimal deterministic harness with explicit ownership and cleanup.
3. Seed corpora with valid, malformed, boundary, and historical regression inputs.
4. Choose coverage feedback, mutation strategy, dictionaries, and resource budgets.
5. Run workers in isolated sandboxes with memory, CPU, and time limits.
6. Deduplicate crashes by stack and minimized input, then classify security impact.
7. Convert every confirmed defect into a regression fixture and document campaign coverage.

## Failure modes and controls

- Never fuzz production endpoints or systems without explicit authorization.
- Do not treat time spent fuzzing as evidence of absence of vulnerabilities.

## Deliverables

- Threat model and harness
- Seed corpus and campaign configuration
- Deduplicated crash report and regression corpus

## Quality gate

The work is complete only when the deliverables are reproducible, scoped to the stated contract, and independently reviewable. Record assumptions and untested conditions explicitly.
