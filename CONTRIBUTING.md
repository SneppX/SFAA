# Contributing

Thank you for helping build a useful, trustworthy library.

## Before contributing

- Search the catalog and repository for an existing entry with the same purpose.
- Read [Quality Standards](docs/quality-standards.md), [Security](docs/security.md), and [Licensing](docs/licensing.md).
- Open an issue for large or cross-cutting proposals before investing in a large submission.

## Skill contributions

Create `skills/<category>/<skill-id>/SKILL.md`. Use the skill template. Keep the skill focused on one coherent capability, include concrete workflows, state assumptions, and link supporting references rather than copying large external works.

## Agent contributions

Create `agents/<category>/<agent-id>.md`. Use the agent template. Define the role, operating boundaries, expected inputs and outputs, required skills by stable ID, escalation rules, and measurable completion criteria.

## Validation

Run:

```bash
python -m pip install -e ".[dev]"
python -m skills_for_all validate
python -m pytest
```

Do not add a CI workflow until the repository has enough stable functionality to validate meaningfully. When CI is introduced, all required checks must pass before merging.

## Pull requests

- Keep changes focused and explain the problem solved.
- Include examples or tests for behavior changes.
- Do not bundle unrelated formatting or generated-file churn.
- Never commit credentials, personal data, malware, or unlicensed material.
- Clearly disclose AI-assisted contributions and verify all generated claims and references.

Maintainers may request changes, reject unsafe or low-quality work, or split broad submissions.
