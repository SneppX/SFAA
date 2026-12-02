# Skills for All AI (SFAA)

Skills for All AI is an open catalog of reusable AI skills and specialist agent definitions, with an installable Python SDK and command-line interface. It covers software engineering, systems programming, compilers, AI, cybersecurity, reverse engineering, digital forensics, cloud infrastructure, and more.

[![Quality](https://github.com/ammar49-cyber/Skills-for-all-AI/actions/workflows/quality.yml/badge.svg?branch=main)](https://github.com/ammar49-cyber/Skills-for-all-AI/actions/workflows/quality.yml)

## Project status

The current source catalog contains **173 skills and 170 specialist agents**. Entries are experimental until representative task evaluations and human review justify stable status. Quality and distinct usefulness take priority over arbitrary catalog targets.

The project is preparing its 0.1.0 platform release. The repository includes the Python SDK, CLI, website source, update manager foundations, evaluation tooling, and portable skill and agent definitions. MCP server functionality and additional host integrations are planned as subsequent implementation work; their availability will be documented only after protocol tests pass.

## Install

~~~bash
python -m pip install sfaa
~~~

The package build is designed to bundle the full catalog for offline access. See the [Python SDK documentation](docs/python-sdk.md).

## Quick start

~~~bash
sfaa --version
sfaa catalog
sfaa search skills "reverse engineering"
sfaa search agents "malware analysis"
sfaa show skill binary-static-analysis
sfaa update --check
~~~

Legacy repository tooling remains available:

~~~bash
python -m pip install -e ".[dev]"
skills-for-all validate
python -m pytest
~~~

## Python API

~~~python
from sfaa import SFAA

catalog = SFAA()
skills = catalog.search("kernel development")
agent = catalog.get("reverse-engineering-specialist", kind="agents")
~~~

The SDK is read-only: it retrieves definitions and metadata; it does not execute agent instructions or run arbitrary tools.

## Explore

- [AI skills library](skills/)
- [Specialist AI agents](agents/)
- [Skill category taxonomy](catalog/categories.json)
- [Documentation index](docs/index.md)
- [Python SDK](docs/python-sdk.md)
- [CLI and update manager](docs/update-manager.md)
- [Official website source](website/)
- [Security policy](SECURITY.md)
- [Contribution guidelines](CONTRIBUTING.md)
- [Licensing guide](docs/licensing.md)

## Initial category coverage

Cybersecurity and reverse engineering are first-class catalog categories. Current coverage includes authorized web/API assessment, network and cloud security review, container hardening, detection engineering, malware triage, memory forensics, fuzzing-based vulnerability research, binary analysis, dynamic analysis, firmware analysis, and protocol analysis.

## Repository layout

~~~text
skills/          Reusable skill definitions
agents/          Specialist agent role definitions
schemas/         Machine-readable metadata schemas
catalog/         Category taxonomy and generated indexes
templates/       Skill and agent authoring templates
integrations/    Platform-specific adapters and compatibility guidance
skills_for_all/  Legacy validator and catalog tooling
sfaa/            Public Python SDK, CLI, and updater
website/         Static catalog website
scripts/         Catalog generation and distribution verification
tests/           Automated tests
docs/            User, developer, quality, and governance guides
evaluations/     Representative task cases and evaluation records
~~~

## Quality, safety, and compatibility

Static validation checks metadata, YAML, IDs, dependencies, symlinks, compatibility evidence, evaluation references, and duplicate content. It does not replace semantic review or representative task evaluation.

Cybersecurity and reverse-engineering workflows require authorization and controlled environments. Entries must not direct users to steal credentials, persist unauthorized access, evade detection, disrupt services, exfiltrate data, or target systems outside an approved scope.

A Markdown agent definition does not automatically run in every AI product. Host applications control supported formats, tools, permissions, and execution behavior.

## Licensing

Unless a file says otherwise, written skill and agent content is licensed under [Creative Commons Attribution 4.0 International](LICENSE-CONTENT). Original software, scripts, and tooling are licensed under [Apache License 2.0](LICENSE). Third-party material retains its original license and attribution; see the [licensing guide](docs/licensing.md).

## Contributing

Contributions are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md), review the [Code of Conduct](CODE_OF_CONDUCT.md), and never submit secrets, malware, unauthorized exploitation instructions, or unlicensed third-party content.
