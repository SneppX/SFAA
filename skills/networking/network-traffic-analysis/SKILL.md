---
name: network-traffic-analysis
description: Analyze authorized network captures to diagnose protocol behavior, performance bottlenecks, and security anomalies.
license: CC-BY-4.0
metadata:
  id: network-traffic-analysis
  version: "1.0.0"
---

# Network Traffic Analysis

## Workflow
1. Confirm capture scope, authorization, interface, time range, and privacy constraints.
2. Preserve original captures and record hashes, capture filters, clock source, and collection context.
3. Identify protocols, endpoints, retransmissions, resets, DNS behavior, latency, and throughput patterns.
4. Correlate traffic with application logs and host metrics where available.
5. Distinguish normal retries and congestion from suspicious or anomalous patterns.
6. Inspect payloads only when authorized and necessary; minimize exposure of personal data.
7. Validate hypotheses with targeted captures or controlled reproduction.
8. Document capture loss, encryption limits, time skew, and blind spots.
9. Recommend safe network or application changes with measurable outcomes.

## Guardrails
- Analyze only traffic you are authorized to inspect.
- Do not attempt to decrypt traffic without authorization and appropriate keys.
- Avoid sharing raw captures containing credentials or personal information.

## Output
Provide scope, capture integrity, protocol timeline, measured findings, uncertainty, and recommended next steps.
