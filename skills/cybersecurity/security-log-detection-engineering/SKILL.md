---
name: security-log-detection-engineering
description: Design and validate defensive detections from documented telemetry, threat behaviors, data quality, and measurable false-positive constraints.
license: CC-BY-4.0
metadata:
  id: security-log-detection-engineering
  version: "0.1.0"
---

# Security Log Detection Engineering

## Purpose
Translate security-relevant behaviors into maintainable detections with explicit telemetry requirements and testable outcomes.

## Inputs
Define monitored assets, data sources, event schemas, retention, query language, response owner, and acceptable alert volume.

## Workflow
1. Describe the behavior and threat hypothesis before writing a detection.
2. Identify required event sources, fields, normalization, identity context, and blind spots.
3. Map behavior to a framework such as MITRE ATT&CK where appropriate; mapping is not proof.
4. Write a focused query or rule with explicit windows, thresholds, and entity correlation.
5. Build positive, negative, and edge-case fixtures using sanitized events.
6. Measure coverage, false positives, latency, and data-source health.
7. Document tuning, ownership, severity, triage, and regression tests.

## Deliverables
Rule source, telemetry contract, test fixtures, coverage rationale, tuning guidance, and limitations.

## Safety boundaries
Use defensive telemetry and authorized datasets. Do not create rules intended to conceal activity or disable monitoring.

## Boundary with detection engineering

This workflow specializes in log-derived detection rules: event schemas, field normalization, query logic, time windows, entity correlation, and positive/negative fixtures. It does not own the full detection program, threat coverage roadmap, or response operating model; use `detection-engineering` for that end-to-end lifecycle.
