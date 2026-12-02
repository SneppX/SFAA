---
name: web-accessibility-testing
description: Audit web interfaces against accessibility requirements with repeatable automated, keyboard, screen-reader, visual, and assistive-technology test evidence.
license: CC-BY-4.0
metadata:
  id: web-accessibility-testing
  version: "1.1.0"
---

# Web Accessibility Testing

## Scope
Verify accessibility behavior and produce reproducible defect evidence. Focus on test planning, conformance assessment, coverage, and regression validation rather than designing or implementing component architecture.

## Workflow
1. Define standards and conformance target, supported browsers, assistive technologies, user groups, and critical journeys.
2. Build a test matrix covering page templates, component states, forms, dialogs, navigation, and dynamic content.
3. Run automated checks for semantic structure, accessible names, labels, contrast, and common violations.
4. Execute complete keyboard journeys and record focus order, visible focus, traps, escape behavior, and restoration.
5. Inspect screen-reader output for landmarks, headings, names, form errors, live regions, and dynamic state changes.
6. Verify zoom, reflow, text spacing, high contrast, reduced motion, and touch target behavior.
7. Record each defect with reproduction steps, affected element, expected result, actual result, user impact, and evidence.
8. Retest fixes with the original test case and add durable automated or manual regression coverage.
9. State tested environments, untested combinations, and residual limitations.

## Guardrails
- Automated scanners do not prove accessibility conformance.
- Do not remove semantic controls or suppress meaningful failures to improve scanner scores.
- Do not claim full WCAG conformance from a partial sample.

## Output
Provide scope and test matrix, tool/environment versions, automated results, manual test evidence, prioritized defects, retest status, and residual coverage gaps.
