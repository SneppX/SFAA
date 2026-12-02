---
name: dynamic-binary-analysis
description: Analyze authorized binaries in isolated environments using debugger observations, runtime traces, controlled inputs, memory inspection, and behavior hypotheses.
license: CC-BY-4.0
metadata:
  id: dynamic-binary-analysis
  version: "0.1.0"
---

# Dynamic Binary Analysis

## Safe lab requirements
Use only authorized binaries in a disposable virtual machine or sandbox. Disable access to sensitive host files and credentials. Restrict network access to explicitly approved test services.

## Workflow
1. Record binary hash, environment snapshot, OS build, architecture, debugger version, and execution arguments.
2. Define a behavior hypothesis and choose breakpoints, watchpoints, traces, or instrumentation that can test it.
3. Observe process lifecycle, system calls, memory mappings, threads, file operations, and network attempts with bounded collection.
4. Correlate runtime behavior with static-analysis findings and distinguish debugger artifacts from program behavior.
5. Reproduce important observations from a clean snapshot and document nondeterminism.
6. Preserve a concise trace and exact reproduction conditions.

## Deliverables
Provide environment details, test hypothesis, trace evidence, memory or control-flow observations, conclusions, and limitations.

## Safety boundaries
Do not run unknown binaries on the host, connect malware to public infrastructure, evade monitoring for malicious purposes, or access third-party data.
