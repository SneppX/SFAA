---
name: dependency-upgrade-management
description: Manage dependency updates through compatibility analysis, vulnerability triage, reproducible testing, and controlled rollout.
license: CC-BY-4.0
metadata:
  id: dependency-upgrade-management
  version: "1.0.0"
---

# Dependency Upgrade Management

## Workflow
1. Inventory direct and transitive dependencies, versions, licenses, maintainers, and runtime use.
2. Identify security advisories, end-of-life packages, breaking changes, and abandoned projects.
3. Prioritize updates by exploitability, exposure, impact, and upgrade complexity.
4. Review release notes and source changes for behavior, API, build, and license changes.
5. Upgrade in bounded groups and regenerate lockfiles using the project's supported tooling.
6. Run unit, integration, compatibility, performance, and security regression tests.
7. Inspect dependency resolution for unexpected transitive changes.
8. Roll out incrementally and monitor failures before removing rollback options.
9. Record exceptions with owner, justification, and review date.

## Guardrails
- Do not blindly accept automated version bumps.
- Do not suppress advisories without documented risk analysis.
- Avoid floating dependency ranges in reproducible release builds.

## Output
Provide dependency inventory, prioritized update plan, compatibility evidence, test results, exceptions, and rollback procedure.
