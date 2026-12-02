---
name: observability-engineering
description: Design telemetry and operational diagnostics that connect service behavior to user impact while controlling cost and sensitive-data exposure.
license: CC-BY-4.0
metadata:
  id: observability-engineering
  version: "1.0.0"
---

# Observability Engineering

## Workflow
1. Identify user journeys, service boundaries, critical dependencies, and operational decisions.
2. Define service-level indicators for availability, latency, correctness, and saturation.
3. Instrument structured logs, metrics, and traces with consistent correlation and resource attributes.
4. Establish cardinality budgets and sampling policies before high-volume telemetry is enabled.
5. Propagate trace context across process and service boundaries without leaking secrets.
6. Build dashboards around symptoms and service objectives, not only infrastructure internals.
7. Define actionable alerts with owner, severity, runbook, and expected response.
8. Test telemetry during failures, overload, deploys, and dependency degradation.
9. Review retention, access, and redaction for personal or confidential data.

## Guardrails
- Never place credentials, tokens, or unnecessary personal data in telemetry.
- Avoid high-cardinality labels that create unbounded cost.
- Do not treat instrumentation volume as operational insight.

## Output
Provide signal definitions, instrumentation plan, cardinality controls, dashboards, alert rules, runbooks, and privacy constraints.
