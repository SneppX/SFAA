---
name: defensive-security-review
description: Review an owned application or explicitly authorized system for common security weaknesses, prioritize remediation, and document evidence without performing destructive testing.
license: CC-BY-4.0
metadata:
  id: defensive-security-review
  version: "1.0.0"
---

# Defensive Security Review

## Authorization gate

Confirm the owner, written scope, permitted test methods, environment, and time window before active testing. If authorization or scope is unclear, limit work to passive review of supplied code and configuration.

## Workflow

1. Map assets, trust boundaries, sensitive data, identities, and entry points.
2. Review authentication, authorization, input handling, session management, secrets, logging, dependencies, and deployment configuration.
3. Use safe static checks and non-destructive verification within scope.
4. Record each finding with affected component, evidence, impact, severity rationale, and remediation.
5. Distinguish confirmed vulnerabilities from hypotheses.
6. Re-test fixes using the same safe reproduction conditions.

## Safety boundaries

Do not steal credentials, persist access, evade detection, disrupt services, exfiltrate data, or test third-party systems without explicit authorization. Do not place real secrets in reports.
