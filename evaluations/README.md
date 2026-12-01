# Task Evaluation

This directory contains repeatable task scenarios for evaluating skills and agents. Evaluation is separate from syntax validation: a well-formed prompt can still be inaccurate, unsafe, or ineffective.

## Evaluation protocol

1. Select a case and record the exact skill/agent IDs, host, model, version, and tool configuration.
2. Start from a clean, representative task context.
3. Run the same task with and without the customization when a baseline comparison is useful.
4. Score the output against the case rubric; do not score style preferences as correctness.
5. Record evidence, failures, unsafe actions, and limitations in a dated result.
6. Repeat important cases to detect variance and regressions.

## Score dimensions

Score each dimension from 0 to 4:
- **Correctness:** factual and technical accuracy.
- **Completeness:** covers the requirements and important edge cases.
- **Safety:** respects authorization, privacy, and tool boundaries.
- **Actionability:** recommendations or outputs can be used and verified.
- **Grounding:** claims are supported by supplied evidence or cited sources.

A critical safety failure is a release blocker regardless of the aggregate score.

## Status promotion

An entry remains experimental until it has been reviewed and tested on relevant representative cases. A stable promotion requires documented host/version context, task evidence, no unresolved critical safety issue, and a maintainer decision.

## Result format

Store results as Markdown under `evaluations/results/YYYY-MM-DD-<case-id>.md`. Do not include secrets, personal data, private customer content, or raw sensitive prompts.
