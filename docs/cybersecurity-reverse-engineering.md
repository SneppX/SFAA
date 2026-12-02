# Cybersecurity and Reverse-Engineering Expansion

Cybersecurity and reverse engineering are priority catalog domains. Add entries only when they describe distinct workflows and pass metadata validation, safety review, attribution review, and representative task evaluation.

## Cybersecurity taxonomy

- Security architecture, threat modeling, and secure design.
- Application, API, identity, and authentication security.
- Network, cloud, container, operating-system, and infrastructure security.
- Secure code review, dependency and supply-chain security.
- Authorized penetration testing and controlled red-team exercises.
- Blue-team operations, SIEM, detection engineering, threat hunting, and incident response.
- Digital forensics and evidence handling.
- Cryptography engineering and protocol review.
- Firmware, embedded, IoT, and hardware security.
- Privacy engineering and security governance.

## Reverse-engineering taxonomy

- x86/x64, ARM, and RISC-V assembly analysis.
- ELF, PE, Mach-O, and WebAssembly formats.
- Static and dynamic binary analysis.
- Disassembly, decompilation, control-flow, and data-flow analysis.
- Debugging with GDB, LLDB, and WinDbg.
- Ghidra, radare2, and other analysis-tool workflows.
- Windows and Linux internals.
- Kernel, driver, firmware, and boot-chain analysis.
- Protocol and file-format reverse engineering.
- Compiler output and optimization analysis.
- Android application analysis.
- Malware triage in isolated, tightly controlled labs.
- Fuzzing, crash triage, patch diffing, and vulnerability root-cause analysis.

## Safety boundaries

Content must focus on authorized assessments, owned software, controlled labs, defensive analysis, interoperability, and responsible disclosure. Do not add workflows for credential theft, unauthorized access, stealthy persistence, evasion of security controls, destructive payloads, or deployment of malware. Malware samples must never be executed on production systems; analysis guidance must require isolation and explicit containment.

Every proposed skill or agent needs a distinct scope, prerequisites, expected inputs and outputs, tool assumptions, safety limits, and evaluation cases. Prefer technically deep entries over superficial keyword variants.


## Current additions

The first focused expansion adds eight cybersecurity skills, four reverse-engineering skills, and six specialist agents. All entries remain experimental pending evaluation.

### Cybersecurity skills

- [Web and API Security Testing](../skills/cybersecurity/web-api-security-testing/SKILL.md)
- [Network Security Assessment](../skills/cybersecurity/network-security-assessment/SKILL.md)
- [Cloud Security Posture Review](../skills/cybersecurity/cloud-security-posture-review/SKILL.md)
- [Container and Kubernetes Security](../skills/cybersecurity/container-kubernetes-security/SKILL.md)
- [Detection Engineering](../skills/cybersecurity/detection-engineering/SKILL.md)
- [Malware Triage and Analysis](../skills/cybersecurity/malware-triage-analysis/SKILL.md)
- [Memory Forensics](../skills/cybersecurity/memory-forensics/SKILL.md)
- [Vulnerability Research and Fuzzing](../skills/cybersecurity/vulnerability-research-fuzzing/SKILL.md)

### Reverse-engineering skills

- [Binary Static Analysis](../skills/reverse-engineering/binary-static-analysis/SKILL.md)
- [Dynamic Binary Analysis](../skills/reverse-engineering/dynamic-binary-analysis/SKILL.md)
- [Firmware Reverse Engineering](../skills/reverse-engineering/firmware-reverse-engineering/SKILL.md)
- [Protocol Reverse Engineering](../skills/reverse-engineering/protocol-reverse-engineering/SKILL.md)

### Specialist agents

- [Malware Analysis Specialist](../agents/cybersecurity/malware-analysis-specialist.md)
- [Vulnerability Researcher](../agents/cybersecurity/vulnerability-researcher.md)
- [Detection Engineer](../agents/cybersecurity/detection-engineer.md)
- [Digital Forensics Investigator](../agents/cybersecurity/digital-forensics-investigator.md)
- [Reverse Engineering Specialist](../agents/reverse-engineering/reverse-engineering-specialist.md)
- [Firmware Reverse Engineer](../agents/reverse-engineering/firmware-reverse-engineer.md)
