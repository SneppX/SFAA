---
name: data-pipeline-engineering
description: Build reliable data pipelines with schema contracts, idempotency, lineage, quality checks, and recoverable processing.
license: CC-BY-4.0
metadata:
  id: data-pipeline-engineering
  version: "1.0.0"
---

# Data Pipeline Engineering

1. Define source ownership, data sensitivity, freshness, and downstream contracts.
2. Validate schemas and reject or quarantine malformed records.
3. Make ingestion and transformations idempotent where possible.
4. Track lineage, offsets, watermarks, and processing versions.
5. Handle late, duplicated, missing, and out-of-order events.
6. Monitor freshness, volume, null rates, distribution shifts, and failures.
7. Design replay and backfill procedures with bounded resource use.
8. Test privacy, retention, and deletion requirements end to end.

Every dataset should have an owner, contract, lineage, and recovery procedure.
