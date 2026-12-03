---
name: windows-event-log-forensics
description: Preserves, parses, correlates, and reports authorized Windows event-log evidence for incident triage and timeline reconstruction.
license: CC-BY-4.0
metadata:
  id: windows-event-log-forensics
  version: "0.1.0"
---

# Windows Event Log Forensics

## Purpose and scope

Use this workflow to examine Windows Event Log evidence from systems the requester owns or is explicitly authorized to investigate. It focuses on evidence integrity, event correlation, and defensible timelines—not on altering logs or accessing unrelated systems.

## Prerequisites

- Written scope and an identified evidence owner.
- Original EVTX files or approved read-only collection output.
- Host, user, timezone, and collection-time context where available.
- A controlled analysis environment and trusted EVTX parsing tools.

## Inputs

- EVTX files and cryptographic hashes.
- Host inventory and operating-system build.
- Known incident window and relevant account or process identifiers.
- Collection method, tool versions, and chain-of-custody notes.

## Workflow

1. **Preserve evidence.** Work from verified copies, record hashes, and retain original files unchanged.
2. **Validate collection.** Record host identity, source channels, collection method, parser version, and missing or truncated logs.
3. **Normalize time.** Convert timestamps consistently while retaining original values and timezone assumptions.
4. **Build event context.** Group relevant authentication, process, service, scheduled-task, PowerShell, security, and system events without treating event IDs as proof by themselves.
5. **Correlate.** Compare account, logon session, process, parent process, host, and network evidence across independent sources.
6. **Construct a timeline.** Separate observed events, inferred sequences, and unverified hypotheses.
7. **Validate findings.** Check alternative explanations, event-provider versions, clock skew, audit-policy changes, and collection gaps.

## Safety and evidence handling

- Do not clear, alter, or generate events in production logs.
- Do not collect unrelated users' data or expose credentials and personal information.
- Redact secrets and unnecessary personal identifiers from reports.
- Do not infer compromise from a single event ID or isolated anomaly.

## Deliverables

- Evidence manifest and hashes.
- Timeline with source channel, event record ID, timestamp, and confidence.
- Correlation notes, collection gaps, and alternative explanations.
- Prioritized findings and recommended containment or remediation steps.

## Quality checks

A finding must be traceable to preserved evidence, parser/tool versions, and a reproducible interpretation. Explicitly distinguish event observations from attribution and intent hypotheses.
