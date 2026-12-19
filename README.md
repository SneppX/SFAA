<p align="center">
  <img src="https://raw.githubusercontent.com/SneppX/Brandings/main/assets/logos/sfaa/raster/sfaa-horizontal-black-transparent.png#gh-light-mode-only" alt="Skills for All AI logo" width="260">
  <img src="https://raw.githubusercontent.com/SneppX/Brandings/main/assets/logos/sfaa/raster/sfaa-horizontal-white-transparent.png#gh-dark-mode-only" alt="Skills for All AI logo" width="260">
</p>

# Skills for All AI

Skills for All AI (SFAA) is an open catalog of reusable engineering skill definitions and specialist agent profiles. The repository also provides an offline Python SDK, command-line interface, static catalog website, and read-only Model Context Protocol (MCP) server.

[![Quality](https://github.com/SneppX/SFAA/actions/workflows/quality.yml/badge.svg?branch=main)](https://github.com/SneppX/SFAA/actions/workflows/quality.yml)
[![PyPI](https://img.shields.io/pypi/v/sfaa)](https://pypi.org/project/sfaa/)
[![Pages](https://github.com/SneppX/SFAA/actions/workflows/deploy-pages.yml/badge.svg?branch=main)](https://github.com/SneppX/SFAA/actions/workflows/deploy-pages.yml)

## Project status

The catalog currently contains **220 skills and 220 specialist agent definitions** across 21 categories. All entries remain experimental until representative task evaluations and human review justify promotion. Quality takes priority over catalog size.

## Install

Python 3.10 or newer:

```bash
python -m pip install sfaa
```

Optional MCP server (Python 3.11 or newer):

```bash
python -m pip install "sfaa[mcp]"
sfaa mcp serve
```

Container image:

```bash
docker pull ghcr.io/sneppx/sfaa:latest
docker run --rm ghcr.io/sneppx/sfaa:latest --version
```

See the [installation guide](https://sneppx.github.io/SFAA/install.html).

## Python quick start

```python
from sfaa import SFAA

catalog = SFAA()
for entry in catalog.skills.search("reverse engineering", limit=10):
    print(entry.id, entry.name)
```

## CLI

```bash
sfaa --version
sfaa list skills --category cybersecurity
sfaa search agents "malware analysis"
sfaa categories
sfaa stats
sfaa list skills --json
sfaa show skill <skill-id>
sfaa export skill binary-static-analysis --output ./agent-context
sfaa export agent reverse-engineering-specialist --include-skills --output ./agent-context
sfaa update
sfaa doctor
sfaa doctor --json
sfaa completion bash
sfaa dependencies <agent-id> --json
```

The CLI retrieves and exports instructions; it does not execute agents or grant host permissions.

## Explore

- [Official website](https://sneppx.github.io/SFAA/)
- [Searchable catalog](https://sneppx.github.io/SFAA/catalog.html)
- [Installation guide](https://sneppx.github.io/SFAA/install.html)
- [MCP integration](https://sneppx.github.io/SFAA/mcp.html)
- [Release history](https://github.com/SneppX/SFAA/releases)
- [GitHub Container Registry](https://github.com/orgs/SneppX/packages/container/sfaa)
- [Python SDK documentation](docs/python-sdk.md)
- [Quality standards](docs/quality-standards.md)
- [Licensing and provenance](docs/licensing.md)

## Repository layout

```text
skills/          Canonical skill definitions
agents/          Canonical specialist-agent definitions
sfaa/            Public Python SDK, CLI, MCP server, and updater
skills_for_all/  Repository validation and audit tooling
catalog/         Category taxonomy and metadata
schemas/         Machine-readable schemas
evaluations/     Evaluation cases and results
integrations/    Host integration notes and adapters
website/         Static website source
docs/            Architecture, authoring, and usage documentation
tests/           Automated tests
```

## Quality and safety

Static validation checks structure and metadata; it does not establish that an entry performs well on a real task. Stable promotion requires representative evaluations with the target host, model version, tool configuration, rubric, evidence, limitations, and human review recorded in the repository. Security content is intended for authorized testing, defensive engineering, controlled research, and responsible disclosure.

## Licensing

Original software and tooling use Apache-2.0. Original written skill and agent content uses CC BY 4.0 unless a file states otherwise. Third-party material retains its original license and attribution. See [licensing guidance](docs/licensing.md).
