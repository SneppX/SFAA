# Manual Semantic-Overlap Review

Review date: 2026-12-04.

## Automated triage snapshot

The deterministic TF-IDF cosine audit scanned **220 skills and 220 agents** and compared **24,090 pairs in each collection** at a 0.24 review threshold.

- Four skill pairs entered the high-priority review queue.
- Twenty-seven agent pairs entered the initial high-priority queue. After six generic agent definitions were rewritten with domain-specific procedures, the current queue is **11 pairs**.
- Highest skill scores: `cloud-identity-security-review` / `cloud-workload-identity-assessment` (0.2667), `secure-boot-chain-review` / `firmware-boot-chain-reconstruction` (0.2536), `detection-engineering` / `security-log-detection-engineering` (0.2497), and `iot-device-security-assessment` / `firmware-security-review` (0.2484). The same four skill pairs remain above the threshold after their boundaries were clarified.
- Highest remaining agent score: `container-image-security-auditor` / `container-hardening-engineer` (0.3003). Their task boundary is audit/evidence versus implementation/hardening.

Scores are ranking signals, not proof of duplication. Repeated generic role boilerplate can dominate lexical similarity even when frontmatter dependencies and intended tasks differ. Every flagged pair must be reviewed for task scope, required skills, inputs, outputs, and completion criteria before any merge or deletion.

## Reviewed skill pairs

| Pair | Similarity | Decision | Boundary |
|---|---:|---|---|
| `cloud-identity-security-review` / `cloud-workload-identity-assessment` | 0.2667 | Keep both; boundaries made explicit | The first covers estate-wide IAM: human/group/service principals, role assignments, privileged access, stale identities, and break-glass controls. The second focuses on workload federation, issuer/subject/audience claims, token lifecycle, and workload-to-principal bindings. |
| `secure-boot-chain-review` / `firmware-boot-chain-reconstruction` | 0.2536 | Keep both; boundaries made explicit | Secure-boot review verifies cryptographic trust transitions, signing authority, anti-rollback, measured boot, and attestation. Reconstruction maps image layout and boot-stage sequence from artifacts; reconstruction is evidence input, not security certification. |
| `detection-engineering` / `security-log-detection-engineering` | 0.2497 | Keep both; boundaries made explicit | Detection engineering owns hypothesis, telemetry contracts, cross-source coverage, validation, rollout, and drift. Security-log detection specializes in event schemas, SIEM queries, correlation windows, and log-specific tuning. |
| `iot-device-security-assessment` / `firmware-security-review` | 0.2484 | Keep both; boundaries made explicit | IoT assessment covers the whole device lifecycle, hardware, provisioning, interfaces, communications, updates, external services, and safety. Firmware review focuses on embedded software internals, memory isolation, DMA, debug, privileged tasks, and update-client implementation. |
| `compiler-frontends` / `language-parser-engineering` | 0.2501 (prior snapshot) | Keep both | Compiler front-end covers source-to-semantic-representation phases; parser engineering specializes in grammar ambiguity, parser strategy, recovery, complexity, and adversarial inputs. |

## Reviewed agent boundaries

The initial 27-pair queue was inspected for repeated templates and task overlap. Six legacy agents used the same generic role paragraph, generic responsibilities, and generic output contract. Those definitions have been rewritten with domain-specific procedures, evidence requirements, and completion criteria. The deterministic review queue fell to 11 pairs without deleting or merging any agent:

- `detection-engineer`: defensive detection lifecycle and telemetry-quality validation.
- `reverse-engineering-specialist`: binary format, control-flow, data-flow, and controlled dynamic reconstruction.
- `malware-analysis-specialist`: isolated malware triage, static analysis, sandbox behavior, and defensive indicators.
- `vulnerability-researcher`: bounded fuzzing, crash minimization, root-cause analysis, and responsible disclosure.
- `firmware-reverse-engineer`: firmware image, partition, filesystem, and component reconstruction.
- `digital-forensics-investigator`: acquisition integrity, chain of custody, timeline reconstruction, and evidence reporting.

Other high-scoring pairs were retained because their scopes are complementary rather than duplicates:

| Pair | Decision | Boundary |
|---|---|---|
| `container-image-security-auditor` / `container-hardening-engineer` | Keep both | Audit and risk evidence versus implementation of image and runtime hardening. |
| `cloud-workload-identity-specialist` / `cloud-identity-federation-engineer` | Keep both | Read-only identity assessment versus staged federation implementation and negative token-exchange testing. |
| `linux-kernel-module-security-reviewer` / `linux-kernel-engineer` | Keep both | Security review of module boundaries versus kernel implementation and regression engineering. |
| `compiler-conformance-engineer` / `compiler-validation-engineer` | Keep both; boundary refined | Normative language and diagnostic conformance versus metamorphic and translation validation of compiler transformations and optimization passes. |
| `cryptographic-implementation-reviewer` / `cryptography-integration-engineer` | Keep both | Reviewing cryptographic implementation assumptions versus integrating established libraries and protocols. |
| `cloud-network-security-architect` / `cloud-network-resilience-engineer` | Keep both | Segmentation and least-privilege traffic policy versus routing, DNS, failure-domain, and recovery behavior. |
| `numa-performance-engineer` / `virtual-memory-engineer` | Keep both | CPU/memory locality and remote access versus reclaim, page faults, pressure stalls, swap, and working-set behavior. |
| `cryptographic-protocol-reviewer` / `api-idempotency-architect` | Keep both | Protocol state, replay, downgrade, and key derivation versus request identity, duplicate execution, atomic effects, and retry semantics. |

## Validator hardening

The repository validator now rejects the known generic agent-role placeholder phrase. This prevents the same generic boilerplate from being reintroduced as a new specialist definition. The regression test verifies that a generic role is rejected while domain-specific agent bodies remain valid. The compiler conformance and compiler transformation-validation agents also received an explicit boundary: normative language-specification coverage versus metamorphic and translation validation of optimization/lowering passes.

No catalog entries were merged or deleted. All entries remain experimental pending representative host-specific behavioral evaluations and human review.

## Repeat the audit

```sh
python -m skills_for_all.semantic_audit --root . --threshold 0.24 --top 30
```
