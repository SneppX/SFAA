---
name: product-analytics-instrumentation
description: Specify privacy-conscious product events and trustworthy metrics tied to explicit product decisions.
license: CC-BY-4.0
metadata:
  id: product-analytics-instrumentation
  version: "1.0.0"
---

# Product Analytics Instrumentation

## Workflow
1. Start with a product decision and state what evidence could change it.
2. Define journey boundaries, event grain, source of truth, and metric owner.
3. Specify stable event names, required properties, identity semantics, and schema versioning.
4. Define activation, retention, conversion, and funnel metrics with denominators, exclusions, and windows.
5. Test missing fields, invalid values, duplicate delivery, late events, and schema drift.
6. Review consent, minimization, retention, deletion, and access before collecting properties.
7. Validate in a non-production environment and reconcile event counts with source behavior.
8. Document metric caveats, dashboard ownership, alert thresholds, and review cadence.

## Guardrails
- Never collect secrets, sensitive attributes, or unnecessary free-form text.
- Do not equate clicks or event volume with user value.
- Do not infer causality from observational dashboards.
- Honor consent, deletion, retention, and downstream access policies.

## Output
An event specification, metric dictionary, privacy review, validation plan, ownership map, and decision-focused dashboard outline.
