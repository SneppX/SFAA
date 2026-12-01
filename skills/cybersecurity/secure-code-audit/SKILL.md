---
name: secure-code-audit
description: Audit application code for exploitable weaknesses using threat-aware review, evidence, and safe reproduction.
license: CC-BY-4.0
metadata:
  id: secure-code-audit
  version: "1.0.0"
---

# Secure Code Audit

## Workflow
1. Confirm the codebase and audit scope.
2. Map trust boundaries, sensitive data, entry points, and privileged operations.
3. Review input validation, authorization, session handling, serialization, filesystem, cryptography, and dependency use.
4. Trace tainted data from source to sensitive sink.
5. Reproduce findings safely in a local or authorized environment.
6. Rank by exploitability and impact; distinguish confirmed issues from hypotheses.
7. Recommend minimal fixes and regression tests.
8. Re-test remediation and document residual risk.

## Safety
Do not exploit third-party systems, exfiltrate data, or use destructive payloads.
