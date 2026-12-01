---
name: code-review
description: Review source code changes for correctness, security, maintainability, performance, and regression risk. Use when inspecting a diff, pull request, patch, or proposed implementation.
license: CC-BY-4.0
metadata:
  id: code-review
  version: "1.0.0"
---

# Code Review

## Purpose
Find actionable defects in a proposed change before it is integrated.

## Workflow
1. Read the change and enough surrounding code to understand its contract.
2. Identify intended behavior, supported inputs, invariants, and compatibility requirements.
3. Trace changed paths for correctness, error handling, resource ownership, concurrency, and security.
4. Check tests for meaningful coverage; test presence is not proof of correctness.
5. Prioritize findings by severity and likelihood. Cite exact files and lines when available.
6. Separate confirmed defects from questions and suggestions.
7. Report residual risks and tests that were not run.

## Review priorities
Memory safety, injection, authorization, data exposure, destructive behavior, edge cases, compatibility, resource leaks, races, recovery, performance, and maintainability.

## Output
For each finding include severity, location, impact, reproduction or reasoning, and a concrete fix. If no findings are found, state the scope reviewed and remaining verification limits.

## Safety
Do not execute untrusted code merely to review it. Do not access systems or data outside the authorized scope.
