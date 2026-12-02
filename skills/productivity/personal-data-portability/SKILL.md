---
name: personal-data-portability
description: Plan reliable export and migration of personal data across applications while preserving semantics, attachments, and provenance.
license: CC-BY-4.0
metadata:
  id: personal-data-portability
  version: "1.0.0"
---

# Plan Personal Data Portability

## Scope
Make data migration verifiable and explicit about fields that cannot be represented losslessly.

## Workflow
1. Inventory data types, source applications, export APIs, formats, and access limitations.
2. Identify identifiers, relationships, timestamps, attachments, and application-specific fields.
3. Define a neutral interchange representation and explicit field mappings.
4. Export a read-only snapshot and compute integrity hashes for files and manifests.
5. Transform records with reversible mapping notes and preserved source identifiers.
6. Import into a test destination and compare counts, relationships, timestamps, and attachments.
7. Document unsupported fields, lossy conversions, and a rollback or re-import strategy.

## Guardrails
Do not bypass access controls or claim lossless migration when source formats omit information.

## Deliverables
Provide source inventory, mapping specification, export/import plan, integrity report, and limitations.
