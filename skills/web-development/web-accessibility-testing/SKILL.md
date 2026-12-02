---
name: web-accessibility-testing
description: Evaluate web interfaces against accessibility requirements using automated checks and manual keyboard and assistive-technology testing.
license: CC-BY-4.0
metadata:
  id: web-accessibility-testing
  version: "1.0.0"
---

# Web Accessibility Testing

## Workflow
1. Identify target standards, supported browsers, assistive technologies, and critical user journeys.
2. Run automated checks for semantic structure, names, contrast, labels, and common violations.
3. Test complete keyboard navigation, focus order, visible focus, and modal behavior.
4. Inspect screen-reader announcements, headings, landmarks, forms, errors, and dynamic updates.
5. Verify zoom, reflow, text spacing, reduced motion, and high-contrast behavior.
6. Test touch target size and interaction alternatives.
7. Record reproducible failures with affected element, expected behavior, and user impact.
8. Retest fixes manually and add regression checks.
9. Document any known limitation and supported environment.

## Guardrails
- Automated scanners do not prove accessibility conformance.
- Do not remove semantic controls to silence scanner findings.
- Include disabled users in validation where possible.

## Output
Provide standards scope, automated results, manual test matrix, defects, fixes, and residual limitations.
