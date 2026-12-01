---
name: vector-search
description: Build vector search systems with measured recall, filtering correctness, freshness, and operational cost.
license: CC-BY-4.0
metadata:
  id: vector-search
  version: "1.0.0"
---

# Vector Search Engineering

## Workflow
1. Define query types, corpus size, update rate, access-control requirements, and recall targets.
2. Select embeddings based on task-specific evaluation and licensing.
3. Choose index and distance metric using measured recall/latency trade-offs.
4. Preserve document IDs, source provenance, and metadata filters.
5. Test filtering before and after retrieval to prevent unauthorized leakage.
6. Evaluate recall@k, precision, latency, index build time, and update consistency.
7. Monitor embedding drift and re-indexing requirements.

## Rules
Vector similarity is not authorization. Enforce access control independently of nearest-neighbor ranking.
