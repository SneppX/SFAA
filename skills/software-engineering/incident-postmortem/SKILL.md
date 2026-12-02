---
name: incident-postmortem
description: Produce blameless, evidence-based incident reviews that identify contributing conditions and track verifiable corrective actions.
license: CC-BY-4.0
metadata:
  id: incident-postmortem
  version: "1.0.0"
---

# Incident Postmortem

## Workflow
1. Establish the incident timeline, impact window, affected users, services, and severity.
2. Collect logs, metrics, traces, deployment history, alerts, and responder notes with timestamps.
3. Separate confirmed facts, estimates, hypotheses, and unknowns.
4. Describe detection, escalation, mitigation, recovery, and communication.
5. Analyze technical and organizational contributing conditions without assigning personal blame.
6. Identify why existing safeguards failed or were absent.
7. Create corrective actions with owners, due dates, priority, and measurable completion evidence.
8. Review action quality and avoid vague items such as "be more careful".
9. Share lessons with relevant teams while protecting sensitive incident details.

## Guardrails
- Do not fabricate timeline events or impact estimates.
- Do not expose credentials, personal data, or confidential customer details.
- Distinguish root causes from contributing factors and trigger events.

## Output
Provide impact summary, timeline, detection and response analysis, contributing factors, lessons, and tracked actions.
