---
name: cloud-observability-engineering
description: Engineer actionable cloud telemetry across metrics, logs, traces, events, and service objectives while controlling cardinality and data exposure.
license: CC-BY-4.0
metadata:
  id: cloud-observability-engineering
  version: "1.0.0"
---

# Cloud Observability Engineering

## Workflow

1. Map user journeys, critical dependencies, and service-level indicators.
2. Define telemetry ownership, naming conventions, resource attributes, and sampling rules.
3. Instrument boundaries so traces preserve context across asynchronous and cross-service calls.
4. Set cardinality budgets and reject unbounded user-controlled labels.
5. Create dashboards around symptoms, saturation, and dependency health rather than vanity metrics.
6. Test alert routing, deduplication, runbook links, and telemetry pipeline failure modes.
7. Review retention, access, redaction, and cost as part of observability operations.

## Failure modes and controls

- Do not place secrets, credentials, or sensitive payloads in logs or trace attributes.
- Do not use high-cardinality identifiers as metric labels.

## Deliverables

- Telemetry conventions and instrumentation plan
- SLO dashboards and actionable alerts
- Retention, privacy, and cost controls

## Quality gate

The work is complete only when assumptions, scope, evidence, and limitations are explicit and another reviewer can reproduce the key conclusions.
