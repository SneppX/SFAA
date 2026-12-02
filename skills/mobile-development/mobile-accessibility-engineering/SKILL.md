---
name: mobile-accessibility-engineering
description: Test mobile semantics, screen readers, switch access, text scaling, announcements, localization, and gesture alternatives.
license: CC-BY-4.0
metadata:
  id: mobile-accessibility-engineering
  version: "1.1.0"
---

# Mobile Accessibility Engineering

## Purpose
Test mobile semantics, screen readers, switch access, text scaling, announcements, localization, and gesture alternatives.

## Workflow
1. Inventory platform, supported OS versions, component library, navigation model, languages, and accessibility requirements.
2. Verify semantic roles, accessible names/labels/hints, grouping, focus order, and meaningful reading order.
3. Test VoiceOver/TalkBack announcements, dynamic updates, error summaries, modal focus, and navigation landmarks.
4. Validate text scaling, display zoom, contrast, reduced motion, localization expansion, and layout reflow.
5. Test switch access, keyboard/external input, gesture alternatives, touch targets, and reachable controls.
6. Run manual assistive-technology sessions and automated checks; record reproducible failures by task impact.

## Validation checklist
- Verify semantics, accessible names, grouping, and focus order.
- Verify screen-reader navigation and dynamic announcements.
- Verify text scaling, contrast, reduced motion, and localization.
- Verify switch/keyboard access and gesture alternatives.
- Verify manual assistive-technology evidence.

## Guardrails
- Automated scans alone do not prove accessibility; do not rely on color, gestures, or visual position alone.
- Separate measured evidence from assumptions and compatibility claims.
- Do not perform production or third-party actions without explicit authorization.

## Deliverables
- Scope, assumptions, system boundaries, and measurable success criteria.
- Domain-specific analysis/design with evidence, alternatives, and tradeoffs.
- Reproducible validation plan, measurements, and failure analysis.
- Residual risks, ownership, and rollback/recovery guidance.
