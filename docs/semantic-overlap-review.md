# Semantic overlap review

The semantic audit ranks same-kind skill/skill and agent/agent pairs using TF-IDF cosine similarity over filtered unigrams and adjacent bigrams. It is a deterministic lexical triage aid, not an embedding model and not a duplicate detector.

Run locally:

```sh
python -m skills_for_all.semantic_audit --root . --threshold 0.32 --top 30
```

The report lists the top pairs even when they fall below the review threshold. Each pair includes a similarity score and a `review_required` flag. The threshold is a queueing heuristic, not a quality verdict.

For every flagged pair, a maintainer should compare:
- Intended user and task boundary.
- Required inputs, constraints, and decision points.
- Workflow steps and domain-specific failure modes.
- Validation evidence and expected outputs.
- Whether one entry is a specialization of the other or a genuinely distinct capability.

Do not merge or delete entries based on score alone. Similar vocabulary can be appropriate for adjacent disciplines, while semantically overlapping tasks can use different vocabulary and escape lexical detection. Record human decisions and keep all entries experimental until host-specific behavioral evaluation supports promotion.
