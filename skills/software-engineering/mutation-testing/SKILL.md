---
name: mutation-testing
description: Measure whether a test suite detects realistic behavioral faults using controlled source mutations and surviving-mutant analysis.
license: CC-BY-4.0
metadata:
  id: mutation-testing
  version: "1.0.0"
---

# Mutation Testing

## Workflow

1. Select critical modules and define mutation operators relevant to their logic.
2. Establish a clean baseline with deterministic tests and coverage.
3. Generate bounded mutants for conditions, boundaries, operators, and return values.
4. Run tests in isolated workers with timeouts and captured diagnostics.
5. Classify killed, survived, timed-out, and equivalent mutants separately.
6. Inspect survivors and add tests only when they represent meaningful contract gaps.
7. Track mutation score by critical module, excluding justified equivalent mutants with evidence.

## Failure modes and controls

- A high aggregate score can hide untested critical paths.
- Equivalent mutants and flaky tests must not be mislabeled as killed mutants.

## Deliverables

- Mutation operator configuration
- Survivor triage with evidence
- Critical-path mutation score and remediation plan

## Quality gate

The work is complete only when the deliverables are reproducible, scoped to the stated contract, and independently reviewable. Record assumptions and untested conditions explicitly.
