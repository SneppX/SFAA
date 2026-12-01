# Skills for All AI

A curated collection of reusable AI skills and specialized agent definitions, designed for portability, safety, and practical engineering quality.

**Long-term goal:** build a curated library of 1,000+ skills and 1,000+ agents. These are growth targets, not a reason to publish low-quality or duplicated content.

## Project status

The repository now has a validated starter library of **50 skills and 50 specialist agents**. The repository is still private; public release is pending the GitHub visibility change. All entries are marked experimental until representative task evaluations and human review justify stable status.

- Skills use the open [Agent Skills](https://agentskills.io/) folder convention: one directory per skill, with a `SKILL.md` file and optional supporting resources.
- Agents are portable role definitions with explicit responsibilities, required skills, tool boundaries, and completion criteria.
- Agents reference skills by stable IDs; they do not copy entire skill instructions.
- Platform-specific exports live in adapters. Compatibility is declared only when tested.
- A dedicated website is intentionally deferred until the repository and catalog are established.

## Starter library

The 50 skills and 50 agents cover software engineering, systems programming, operating systems, compiler engineering, programming languages, AI, machine learning, cybersecurity, networking, databases, cloud, DevOps, web, mobile, game development, mathematics, data science, and research.

The long-term category allocations are tracked in [catalog/targets.json](catalog/targets.json). Counts are targets, not quality metrics.

## Repository layout

```text
skills/          Reusable task knowledge and workflows
agents/          Specialized agent role definitions
schemas/         Machine-readable catalog schemas
catalog/         Categories, targets, and generated indexes
templates/       Authoring templates
integrations/    Platform-specific adapters and guidance
skills_for_all/  Local validator and catalog CLI
tests/           Validator tests and repository checks
docs/            Authoring, compatibility, security, and governance
```

## Quick start

1. Browse [skills](skills/) and [agents](agents/).
2. Read [Getting Started](docs/getting-started.md).
3. Follow the [skill authoring guide](docs/skill-authoring.md) or [agent authoring guide](docs/agent-authoring.md).
4. Validate locally:

```bash
python -m pip install -e ".[dev]"
python -m skills_for_all validate
python -m pytest
python -m skills_for_all catalog
```

The validator uses PyYAML for safe YAML frontmatter parsing. JSON Schema checks run in the development test suite.

## Quality over quantity

Every contribution must be useful, specific, technically sound, safe, maintainable, and attributable. The validator checks metadata, YAML, IDs, skill dependencies, symlinks, compatibility evidence, and exact normalized body duplicates. It does not replace semantic review or representative task evaluation. See [Quality Standards](docs/quality-standards.md).

## License

Unless a file says otherwise, written skill and agent content is licensed under [Creative Commons Attribution 4.0 International](LICENSE-CONTENT). Original software, scripts, and tooling are licensed under [Apache License 2.0](LICENSE). Third-party material retains its original license and attribution; see [Licensing](docs/licensing.md).

## Contributing

Contributions are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md), review the [Code of Conduct](CODE_OF_CONDUCT.md), and never submit secrets, malware, unauthorized exploitation instructions, or unlicensed third-party content.

## Disclaimer

This repository is an independent community project. Inclusion does not imply endorsement by OpenAI, Anthropic, GitHub, Microsoft, or any other platform. Skills and agents do not grant capabilities or permissions that a host application does not provide.
