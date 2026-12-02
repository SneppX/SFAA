---
name: frontend-performance-budgeting
description: Set and enforce user-centered frontend performance budgets using field metrics, bundle analysis, and regression controls.
license: CC-BY-4.0
metadata:
  id: frontend-performance-budgeting
  version: "1.0.0"
---

# Frontend Performance Budgeting

## Workflow
1. Identify key user journeys, device classes, network conditions, and business-critical interactions.
2. Establish field baselines for Core Web Vitals and application-specific interaction metrics.
3. Define budgets for JavaScript, CSS, images, fonts, requests, hydration, and route transitions.
4. Analyze bundle composition, code splitting, caching, render-blocking resources, and third-party scripts.
5. Optimize the largest measured bottlenecks before micro-optimizing small code paths.
6. Validate performance on representative low-end devices and constrained networks.
7. Add automated budgets to CI and monitor field data after release.
8. Track regressions by route, device, release, and third-party dependency.

## Guardrails
- Do not use a single synthetic Lighthouse score as the sole performance measure.
- Preserve accessibility, correctness, and security while optimizing.
- Do not remove required functionality solely to satisfy a budget without product approval.

## Output
Provide baseline, budgets, bottleneck evidence, prioritized changes, lab and field validation, and regression thresholds.
