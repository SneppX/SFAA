---
name: api-versioning-governance
description: Govern API evolution, compatibility windows, deprecation communication, and consumer migration using explicit evidence.
license: CC-BY-4.0
metadata:
  id: api-versioning-governance
  version: "1.0.0"
---

# API Versioning Governance

## Workflow
1. Inventory consumers, versions, ownership, and compatibility promises
2. classify additive, behavioral, and breaking changes
3. define versioning semantics consistently
4. test representative old and new clients
5. establish notice periods and support windows
6. publish migration guides
7. measure version usage with privacy-safe aggregates
8. provide adapters or parallel operation when justified
9. define objective removal gates and rollback
10. record owners and decisions.

## Guardrails
- Do not remove versions based only on assumed lack of use.
- Schema compatibility alone does not prove behavioral compatibility.

## Output
A version policy, consumer inventory, compatibility matrix, deprecation schedule, migration guide, and removal criteria.
