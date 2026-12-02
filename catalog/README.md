# Catalog

`categories.json` is the curated category taxonomy. `targets.json` records long-term category allocations and must total 1,000 skills and 1,020 agents. `index.json` is generated locally by `python -m skills_for_all catalog` and should be committed only when maintainers intentionally publish an updated index.

The generated index contains stable IDs, display names, descriptions, and repository-relative paths. Do not edit generated index data by hand.

## Current milestone

The current catalog contains 150 skills and 150 specialist agents, with 65 evaluation cases. All entries remain experimental until representative host-specific behavioral evaluations and human review justify promotion. All entries remain experimental pending task-level evaluation and review.


## Human-readable inventories

- [Complete skills inventory](../skills/README.md)
- [Complete specialist agents inventory](../docs/agents-catalog.md)
