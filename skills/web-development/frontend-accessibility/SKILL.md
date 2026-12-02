---
name: frontend-accessibility
description: Implement accessible web interfaces and reusable components using semantic HTML, keyboard behavior, focus management, accessible names, and inclusive interaction design.
license: CC-BY-4.0
metadata:
  id: frontend-accessibility
  version: "1.1.0"
---

# Frontend Accessibility

## Scope
Guide implementation of accessible UI components, layouts, and interaction states. Focus on design and engineering decisions that make interfaces usable with keyboards, screen readers, zoom, and varied input preferences. Use the dedicated accessibility-testing workflow for a formal audit matrix and defect reporting.

## Workflow
1. Identify the user task, target WCAG conformance level, supported browsers, and assistive-technology constraints.
2. Prefer native semantic HTML elements and meaningful document structure over custom ARIA widgets.
3. Implement keyboard operation, logical focus order, visible focus, focus restoration, and predictable shortcuts.
4. Provide accessible names, labels, descriptions, status messages, and actionable form errors.
5. Implement correct states and relationships for disclosure, tabs, dialogs, menus, validation, and asynchronous updates.
6. Support text resizing, reflow, contrast, reduced motion, target size, and non-color cues.
7. Use ARIA only when native semantics are insufficient; keep accessible state synchronized with actual UI state.
8. Add component-level accessibility tests and verify representative user journeys with keyboard and assistive technology.
9. Document known platform differences and ensure accessibility is retained during visual and interaction changes.

## Guardrails
- Do not use ARIA to compensate for incorrect native semantics.
- Do not remove focus indicators or trap focus outside a correctly managed modal interaction.
- Automated checks are useful but do not establish conformance.

## Deliverables
Provide component semantics, keyboard interaction model, accessible naming/state strategy, responsive behavior, implementation notes, and focused regression tests.
