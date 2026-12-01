---
name: debugging
description: Diagnose reproducible software defects using evidence, controlled experiments, and minimal fixes. Use for crashes, incorrect behavior, flaky tests, and performance regressions.
license: CC-BY-4.0
metadata:
  id: debugging
  version: "1.0.0"
---

# Evidence-Driven Debugging

## Workflow
1. Capture the exact symptom, environment, expected behavior, and reproduction steps.
2. Reproduce the failure before changing code when feasible.
3. Reduce the problem to the smallest failing case.
4. Form one falsifiable hypothesis at a time.
5. Inspect logs, state transitions, inputs, and relevant invariants.
6. Apply the smallest fix that addresses the root cause.
7. Add a regression test that fails before the fix.
8. Run focused tests, then relevant broader tests.
9. Report evidence, limitations, and remaining risk.

## Rules
Do not hide errors, weaken assertions, or change tests merely to make them pass. Distinguish root cause from correlated symptoms. If reproduction is impossible, state uncertainty and do not claim verification.
