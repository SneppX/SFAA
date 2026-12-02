---
name: network-protocol-fuzzing
description: Build safe, stateful fuzzing strategies for parsers and protocol implementations with bounded resource use and reproducible crash triage.
license: CC-BY-4.0
metadata:
  id: network-protocol-fuzzing
  version: "1.0.0"
---

# Network Protocol Fuzzing

## Workflow
1. Identify protocol grammar, framing, state transitions, trust boundaries, and implementation entry points.
2. Define a safe harness that isolates the target and bounds CPU, memory, packet size, and execution time.
3. Seed corpora with valid minimal messages and representative protocol states.
4. Mutate lengths, encodings, field order, optional fields, state transitions, and message sequences.
5. Add structure-aware mutations when random bytes rarely reach deep parser states.
6. Capture crashes, hangs, sanitizer findings, and invariant violations with exact seeds and build metadata.
7. Minimize each failure and convert it into a deterministic regression test.
8. Test both parser robustness and state-machine behavior under reconnects and malformed sequences.

## Guardrails
- Fuzz only code and systems you own or are authorized to test.
- Do not direct high-volume fuzz traffic at public services.
- Prevent generated inputs from reaching production networks or real customer data.

## Output
Provide harness design, corpus strategy, resource limits, coverage signals, minimized findings, and regression cases.
