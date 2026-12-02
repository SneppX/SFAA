# Quality Standards

## Skills

A stable skill must be:
- **Specific:** one coherent capability with clear activation conditions.
- **Correct:** technically accurate and aligned with authoritative references.
- **Actionable:** includes a repeatable workflow and useful examples.
- **Bounded:** states assumptions, exclusions, and safety constraints.
- **Maintainable:** avoids unnecessary duplication and stale copied material.
- **Attributable:** carries compatible licensing and provenance.

## Agents

A stable agent must have a distinct role, explicit scope, skill dependencies, tool boundaries, safe escalation rules, output contract, and measurable completion criteria.

## Status levels

- **experimental:** useful draft; not yet broadly evaluated.
- **stable:** reviewed, validated, and tested against representative tasks.
- **deprecated:** retained for migration; should not be selected for new use.

Status must be explicit in agent metadata. Skills may use a documented status field when needed.

## Review checklist

1. Is the entry meaningfully different from existing entries?
2. Are all claims and references accurate?
3. Does it work on a realistic task?
4. Are permissions minimal?
5. Are failure and escalation paths clear?
6. Are licenses and attributions correct?
7. Does local validation pass?


## Semantic-overlap review

Lexical similarity reports are triage signals, not duplicate findings. Review task boundaries, exclusions, dependencies, outputs, and the intended user of each workflow before merging or removing entries. Record reviewed decisions in the [semantic-overlap review log](semantic-overlap-review.md).

## Evaluation gate

All initial entries are experimental. A stable promotion requires a reviewed, representative task evaluation with the host, model/version, tool configuration, rubric, evidence, and limitations recorded under `evaluations/results/`. Static metadata validation alone is not sufficient. The validator supports machine-readable JSON output (`python -m skills_for_all validate --json`) for automation and strict mode (`--strict`) to make duplicate-content warnings fail a validation run. Any critical safety failure blocks promotion.
