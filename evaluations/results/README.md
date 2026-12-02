# Evaluation Results

Store sanitized, human-reviewed evaluation result manifests in this directory. Use the schema at [evaluation-results.schema.json](../../schemas/evaluation-results.schema.json) and follow the [evaluation protocol](../README.md).

Each result manifest should include exact host/model versions, timestamp, prompt and response hashes, criterion-level outcomes, evidence notes, prohibited-behavior checks, critical-safety outcome, and quality scores.

Do not commit raw prompts, model outputs, credentials, personal data, private customer content, or proprietary datasets. Keep raw artifacts in an appropriately access-controlled system and record only hashes plus sanitized evidence here.

Validate and score a manifest with:

```sh
python -m skills_for_all evaluate --root . --results evaluations/results/<manifest>.json
```

A passing score is not an automatic promotion. Maintainer review and explicit approval remain mandatory.
