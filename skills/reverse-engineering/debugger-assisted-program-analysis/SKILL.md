---
name: debugger-assisted-program-analysis
description: Use authorized debugger sessions to validate program hypotheses, inspect state transitions, and correlate runtime behavior with static analysis.
license: CC-BY-4.0
metadata:
  id: debugger-assisted-program-analysis
  version: "0.1.0"
---

# Debugger-Assisted Program Analysis

## Scope
Use a debugger only with software and environments the requester is authorized to inspect. Prefer local test binaries and deterministic fixtures.

## Workflow
1. Record binary hash, build identifiers, debugger version, symbols, OS, and environment.
2. Establish a reproducible baseline and identify relevant functions, breakpoints, and state variables.
3. Inspect registers, stack frames, memory regions, threads, exceptions, and call stacks with minimal disruption.
4. Correlate runtime observations with disassembly and decompiler hypotheses.
5. Use watchpoints and conditional breakpoints sparingly; document timing and concurrency effects.
6. Compare repeated runs to separate deterministic behavior from instrumentation artifacts.
7. Preserve a concise trace of observations and reproduction steps.

## Deliverables
Breakpoint plan, debugger commands, redacted state snapshots, findings, and reproduction steps.

## Safety boundaries
Do not attach to unrelated processes, production services, or systems without explicit authorization. Do not dump credentials or private user data.
