# Skills for All AI — Reusable AI Skills and Agent Definitions

Skills for All AI is a curated library of reusable AI skills and specialist agent definitions for coding assistants, LLM-powered workflows, and developer tools. It organizes practical, task-focused guidance across software engineering, systems programming, operating systems, compilers, artificial intelligence, machine learning, cybersecurity, databases, cloud infrastructure, and more. Browse, adapt, validate, and contribute portable resources while checking each host's actual format and tool support.

[![Quality](https://github.com/ammar49-cyber/Skills-for-all-AI/actions/workflows/quality.yml/badge.svg?branch=main)](https://github.com/ammar49-cyber/Skills-for-all-AI/actions/workflows/quality.yml)

## Project status

The starter library contains **161 skills and 164 specialist agents**. The long-term targets are 1,000+ skills and 1,000+ agents, with quality taking priority over count. Every current entry is experimental until representative task evaluations and human review justify stable status.

> **Release status:** The repository is public. Search-engine indexing and external discovery depend on crawler access and cannot be guaranteed. Repository metadata is configured. The current catalog's content-origin assessment is documented in [the provenance audit](docs/provenance-audit.md).

- Skills follow the open [Agent Skills](https://agentskills.io/) folder convention: one directory per skill, with a `SKILL.md` file and optional supporting resources.
- Agents are portable role definitions with explicit responsibilities, required skills, tool boundaries, and completion criteria.
- Agents reference skills by stable IDs instead of copying entire skill instructions.
- Platform-specific exports live in adapters. Compatibility is described separately as format-compatible, import-tested, or behavior-tested.
- A dedicated website is intentionally deferred until the repository and catalog are established.

## Browse AI skills and specialist agents

- **[AI skills library](skills/)** — browse all 161 reusable workflows by technical category, with direct links to each skill definition.
- **[Specialist AI agents](agents/)** — browse all 164 role definitions by engineering specialty, with direct links to each agent.
- **[Skills catalog](skills/README.md)** and **[agents catalog](docs/agents-catalog.md)** — complete, categorized inventories.
- **[Catalog and category taxonomy](catalog/)** — machine-readable category definitions and long-term coverage targets.
- **[Catalog coverage report](docs/catalog-coverage.md)** — current distribution and underrepresented specialties.
- **[Documentation index](docs/index.md)** — getting started, authoring, quality, compatibility, security, licensing, and roadmap guides.
- **[Frequently asked questions](docs/faq.md)** — skill and agent concepts, compatibility, safety, licensing, and evaluation.
- **[llms.txt](llms.txt)** — concise navigation for AI crawlers and assistants (not a substitute for search-engine indexing).

### Skill categories

| Category | Browse |
|---|---|
| Business | [Business skills](skills/business/) |
| Artificial intelligence | [AI skills](skills/artificial-intelligence/) |
| Cloud computing | [Cloud skills](skills/cloud-computing/) |
| Compiler engineering | [Compiler skills](skills/compiler-engineering/) |
| Cybersecurity | [Security skills](skills/cybersecurity/) |
| Data science | [Data science skills](skills/data-science/) |
| Databases | [Database skills](skills/databases/) |
| DevOps | [DevOps skills](skills/devops/) |
| Game development | [Game development skills](skills/game-development/) |
| Machine learning | [Machine learning skills](skills/machine-learning/) |
| Mathematics | [Mathematics skills](skills/mathematics/) |
| Mobile development | [Mobile skills](skills/mobile-development/) |
| Networking | [Networking skills](skills/networking/) |
| Operating systems | [Operating system skills](skills/operating-systems/) |
| Programming languages | [Programming language skills](skills/programming-languages/) |
| Research | [Research skills](skills/research/) |
| Software engineering | [Software engineering skills](skills/software-engineering/) |
| Systems programming | [Systems programming skills](skills/systems-programming/) |
| Web development | [Web development skills](skills/web-development/) |

## Repository layout

```text
skills/          Reusable AI skills and engineering workflows
agents/          Specialized AI agent role definitions
schemas/         Machine-readable metadata schemas
catalog/         Category taxonomy, targets, and generated indexes
templates/       Skill and agent authoring templates
integrations/    Platform-specific adapters and compatibility guidance
skills_for_all/  Python validator and catalog CLI
tests/           Automated validator and repository tests
docs/            Usage, authoring, quality, security, and governance guides
evaluations/     Representative task cases and evaluation records
```

## Quick start

1. Browse [skills](skills/) and [agents](agents/).
2. Read the [getting-started guide](docs/getting-started.md).
3. Follow the [skill authoring guide](docs/skill-authoring.md) or [agent authoring guide](docs/agent-authoring.md).
4. Validate the repository locally:

```bash
python -m pip install -e ".[dev]"
python -m skills_for_all validate
python -m skills_for_all validate --json
python -m skills_for_all validate --strict
python -m pytest
python -m skills_for_all catalog
```

The validator uses PyYAML's safe YAML loader. JSON Schema checks run in the development test suite. See [quality standards](docs/quality-standards.md) for the human-review and task-evaluation requirements.

## Quality, safety, and compatibility

Every contribution must be useful, specific, technically sound, safe, maintainable, and attributable. Static validation checks metadata, YAML, IDs, skill dependencies, symlinks, compatibility evidence, evaluation references, and exact normalized body duplicates. It does not replace semantic review or representative task evaluation.

- [Quality standards](docs/quality-standards.md)
- [Compatibility policy](docs/compatibility.md)
- [Security policy](SECURITY.md)
- [Contribution guidelines](CONTRIBUTING.md)
- [Governance](GOVERNANCE.md)

A Markdown agent definition does not automatically run in every AI product. Host applications control supported formats, tools, permissions, and execution behavior.

## Licensing

Unless a file says otherwise, written skill and agent content is licensed under [Creative Commons Attribution 4.0 International](LICENSE-CONTENT). Original software, scripts, and tooling are licensed under [Apache License 2.0](LICENSE). Third-party material retains its original license and attribution; see the [licensing guide](docs/licensing.md).

## Contributing

Contributions are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md), review the [Code of Conduct](CODE_OF_CONDUCT.md), and never submit secrets, malware, unauthorized exploitation instructions, or unlicensed third-party content.

## Disclaimer

This repository is an independent community project. Inclusion does not imply endorsement by OpenAI, Anthropic, GitHub, Microsoft, or any other platform. Skills and agents do not grant capabilities or permissions that a host application does not provide.
