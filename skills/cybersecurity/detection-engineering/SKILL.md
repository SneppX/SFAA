---
name: detection-engineering
description: Design, test, tune, and document defensive detections using threat hypotheses, telemetry requirements, ATT&CK mapping, false-positive analysis, and measurable coverage.
license: CC-BY-4.0
metadata:
  id: detection-engineering
  version: "0.1.0"
---

# Security Detection Engineering

## Objective
Create defensive detections that are explainable, testable, maintainable, and tied to an explicit threat hypothesis.

## Workflow
1. Define the adversary behavior or failure mode and the assets to protect.
2. Identify required telemetry, collection gaps, event quality, retention, and privacy constraints.
3. Map the behavior to a documented taxonomy such as MITRE ATT&CK where appropriate.
4. Write a detection query with clear logic, data assumptions, exclusions, and severity rationale.
5. Build benign positive and negative test fixtures; measure precision, recall where measurable, and expected alert volume.
6. Add triage context, investigation pivots, containment guidance, and owner information.
7. Version, peer-review, deploy through controlled change management, and monitor drift.

## Deliverables
Provide the threat hypothesis, query, data requirements, test cases, false-positive analysis, response guidance, and coverage limitations.

## Safety boundaries
Use synthetic or approved telemetry. Do not collect unnecessary personal data or create destructive test activity in production.

## Boundary with security log detection engineering

This workflow owns the broader detection lifecycle: threat hypothesis, telemetry requirements, detection coverage, test strategy, response ownership, rollout, and drift monitoring across telemetry types. Use `security-log-detection-engineering` when the primary task is authoring and validating SIEM/log queries, event normalization, correlation windows, and log-specific tuning.
