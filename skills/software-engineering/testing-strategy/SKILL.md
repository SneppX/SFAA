---
name: testing-strategy
description: Design a proportionate test strategy for software changes, from unit tests through integration and end-to-end coverage. Use when planning or reviewing verification.
license: CC-BY-4.0
metadata:
  id: testing-strategy
  version: "1.0.0"
---

# Testing Strategy

## Workflow
1. Identify the behavior contract and critical invariants.
2. Partition inputs into normal, boundary, invalid, and adversarial cases.
3. Choose the lowest-cost test level that provides reliable evidence.
4. Use unit tests for deterministic logic, integration tests for boundaries, and end-to-end tests for critical journeys.
5. Test failure paths, retries, timeouts, cleanup, and partial state.
6. Avoid brittle assertions tied to implementation details.
7. Ensure tests fail when behavior is broken.
8. Record commands, environment, results, and skipped coverage.

## Quality bar
Tests should be deterministic, isolated, maintainable, and proportionate to risk. A green suite is evidence, not proof that all behavior is correct.
