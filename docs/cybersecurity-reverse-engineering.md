# Cybersecurity and Reverse-Engineering Expansion

Cybersecurity and reverse engineering are priority SFAA catalog domains. Entries
are added only when they describe distinct workflows and pass metadata
validation, safety review, attribution review, and representative evaluation.

## Current catalog snapshot

At this revision the repository contains 29 cybersecurity skills, 15
reverse-engineering skills, 20 cybersecurity specialist agents, 7
reverse-engineering specialist agents. All new entries remain experimental
until representative task evaluation and human review support stronger claims.

## Cybersecurity coverage

- Security architecture, threat modeling, and secure design.
- Application, API authorization, identity, and authentication security.
- Network, cloud, container, Linux, Windows, and infrastructure security.
- Secure code review, dependency, software supply-chain, and update security.
- Authorized penetration testing and controlled red-team exercises.
- Blue-team operations, SIEM, detection engineering, threat hunting, and incident response.
- Digital forensics, memory forensics, and evidence handling.
- Cryptography engineering and protocol implementation review.
- Firmware, embedded, IoT, and hardware security.
- Privacy engineering and security governance.

### New cybersecurity skills in this expansion

- [API Authorization Testing](../skills/cybersecurity/api-authorization-testing/SKILL.md)
- [Cloud Identity Security Review](../skills/cybersecurity/cloud-identity-security-review/SKILL.md)
- [Linux Host Hardening](../skills/cybersecurity/linux-host-hardening/SKILL.md)
- [Windows Active Directory Security Review](../skills/cybersecurity/windows-active-directory-security-review/SKILL.md)
- [Container Image Security Audit](../skills/cybersecurity/container-image-security-audit/SKILL.md)
- [Software Supply-Chain Security Assessment](../skills/cybersecurity/software-supply-chain-security-assessment/SKILL.md)
- [Cryptographic Implementation Audit](../skills/cybersecurity/cryptographic-implementation-audit/SKILL.md)
- [IoT Device Security Assessment](../skills/cybersecurity/iot-device-security-assessment/SKILL.md)
- [Secure Update Mechanism Review](../skills/cybersecurity/secure-update-mechanism-review/SKILL.md)
- [Security Log Detection Engineering](../skills/cybersecurity/security-log-detection-engineering/SKILL.md)

## Reverse-engineering coverage

- x86/x64 and ARM assembly analysis.
- ELF, PE, Mach-O, and WebAssembly formats.
- Static and dynamic binary analysis.
- Disassembly, decompilation, control-flow, and data-flow analysis.
- Debugging with GDB, LLDB, and WinDbg.
- Windows and Linux internals.
- Kernel, driver, firmware, and boot-chain analysis.
- Protocol and file-format reverse engineering.
- Compiler output, patch diffing, and Android native library analysis.
- Malware triage in isolated, tightly controlled labs.
- Fuzzing, crash triage, and vulnerability root-cause analysis.

### New reverse-engineering skills in this expansion

- [x86-64 Assembly Analysis](../skills/reverse-engineering/x86-64-assembly-analysis/SKILL.md)
- [ARM64 Assembly Analysis](../skills/reverse-engineering/arm64-assembly-analysis/SKILL.md)
- [Executable Format Forensics](../skills/reverse-engineering/executable-format-forensics/SKILL.md)
- [Debugger-Assisted Program Analysis](../skills/reverse-engineering/debugger-assisted-program-analysis/SKILL.md)
- [Control-Flow Reconstruction](../skills/reverse-engineering/control-flow-reconstruction/SKILL.md)
- [Decompiler Output Validation](../skills/reverse-engineering/decompiler-output-validation/SKILL.md)
- [Binary Diff and Patch Analysis](../skills/reverse-engineering/binary-diff-and-patch-analysis/SKILL.md)
- [Android Native Library Analysis](../skills/reverse-engineering/android-native-library-analysis/SKILL.md)
- [WebAssembly Binary Analysis](../skills/reverse-engineering/wasm-binary-analysis/SKILL.md)
- [File Format Reconstruction](../skills/reverse-engineering/file-format-reconstruction/SKILL.md)
- [Windows Internals Binary Analysis](../skills/reverse-engineering/windows-internals-binary-analysis/SKILL.md)

## Specialist agents

Specialist agents cover API authorization, cloud and workload identity, Linux
host and kernel-module security, Windows domain and event-log forensics, memory
forensics, network defense, vulnerability root-cause analysis, container image
and software supply-chain auditing, cryptographic implementation, IoT security,
assembly and kernel-driver analysis, firmware boot-chain reconstruction,
protocol state-machine analysis, dynamic instrumentation, executable forensics,
binary diffing, and Android native analysis.

## Safety boundaries

Content focuses on authorized assessments, owned software, controlled labs,
defensive analysis, interoperability, and responsible disclosure. Do not add
workflows for credential theft, unauthorized access, stealthy persistence,
evasion of security controls, destructive payloads, or malware deployment.
Malware samples must never be executed on production systems; analysis guidance
requires isolation and explicit containment.

Every skill and agent needs a distinct scope, prerequisites, expected inputs and
outputs, tool assumptions, safety limits, and evaluation cases. Prefer
technically deep entries over superficial keyword variants.
