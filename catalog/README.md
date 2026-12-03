# Catalog

`categories.json` is the curated category taxonomy. `targets.json` records long-term category allocations and must total 1,000 skills and 1,020 agents. `agent-directory-map.json` maps physical agent folders to target families. `index.json` is generated locally by `python -m skills_for_all catalog` and should be committed only when maintainers intentionally publish an updated index.

The generated index contains stable IDs, display names, descriptions, and repository-relative paths. Do not edit generated index data by hand.

## Current milestone

The current catalog contains 200 skills and 193 specialist agents, with 200 behavioral evaluation cases. Counts describe inventory and case definitions, not behavioral pass rates. All entries remain experimental until representative host-specific behavioral evaluations and human review justify promotion.


## Coverage

Run `python -m skills_for_all coverage --root .` to compare the current inventory with target allocations. See the [coverage snapshot](../docs/catalog-coverage.md) for the current gap analysis.

## Human-readable inventories

- [Complete skills inventory](../skills/README.md)
- [Complete specialist agents inventory](../docs/agents-catalog.md)
