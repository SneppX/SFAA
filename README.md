# Skills for All AI (SFAA)

Skills for All AI is an open catalog and developer toolkit for reusable AI skills and specialist agent definitions. It helps developers discover, retrieve, validate, compose, and export task-focused instructions for coding assistants and MCP-compatible applications.

[![Quality](https://github.com/ammar49-cyber/Skills-for-all-AI/actions/workflows/quality.yml/badge.svg?branch=main)](https://github.com/ammar49-cyber/Skills-for-all-AI/actions/workflows/quality.yml)

## Project status

The current repository catalog contains **200 skills and 193 specialist agents**. Entries remain experimental until representative task evaluations and human review justify a stronger status. Quality takes priority over catalog size.

## Install the Python package

```bash
python -m pip install sfaa
```

The `sfaa` distribution bundles the catalog for offline access after installation. Portable Markdown exports let you move selected skills, agents, or composed context into your own agent workspace without automatic host changes. The existing `skills-for-all` command and `skills_for_all` Python tooling remain available as compatibility interfaces.

## Quick start

```python
from sfaa import SFAA

catalog = SFAA()
matches = catalog.skills.search("reverse engineering")
agent = catalog.agents.get("systems-engineer")
print(agent.content)
```

```bash
sfaa --version
sfaa list skills --category cybersecurity
sfaa search agents "malware analysis"
sfaa show skill <skill-id>
sfaa export skill binary-static-analysis --output ./agent-context
sfaa export agent reverse-engineering-specialist --include-skills --output ./agent-context
sfaa update
```

See [Python SDK and CLI documentation](docs/python-sdk.md) and [update manager design](docs/update-manager.md).

## Explore the catalog

- [Skills library](skills/) — reusable task workflows.
- [Specialist agents](agents/) — focused role definitions.
- [Cybersecurity catalog](skills/cybersecurity/).
- [Reverse-engineering catalog](skills/reverse-engineering/).
- [Cybersecurity and reverse-engineering expansion](docs/cybersecurity-reverse-engineering.md).
- [Machine-readable categories](catalog/categories.json).
- [Evaluation cases](evaluations/cases.json).

## Website

The official static website source lives in [website/](website/), with a searchable [catalog explorer](website/catalog.html) and [release history](website/releases.html). It is designed as a static, zero-backend project and can be deployed to a free static host after repository Pages or hosting settings are configured. Deployment is not claimed until the public site is verified.

## Repository layout

```text
skills/          Canonical reusable skill definitions
agents/          Canonical specialist-agent definitions
sfaa/            Public Python SDK, catalog API and updater
skills_for_all/  Existing validator and repository tooling
catalog/         Category taxonomy and catalog metadata
schemas/         Machine-readable validation schemas
evaluations/     Behavioral evaluation cases and results
integrations/    Host integration notes and adapters
website/         Official static website source
docs/            Architecture, authoring and usage documentation
tests/           Automated tests
```

## Quality and safety

Static validation does not prove that a skill or agent performs well. Behavioral evaluation and human review remain separate quality gates. Security content is intended for authorized testing, defensive engineering, controlled research environments, and responsible disclosure. Skills and agents do not grant permissions or capabilities that a host does not provide.

## Licensing

Unless a file says otherwise, original software and tooling use Apache-2.0. Original written skill and agent content uses CC BY 4.0. Third-party material retains its original license and attribution. See [licensing guidance](docs/licensing.md).

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), [quality standards](docs/quality-standards.md), and [SECURITY.md](SECURITY.md) before contributing.


## MCP integration

Install the optional MCP SDK on Python 3.11 or newer:

~~~bash
python -m pip install "sfaa[mcp]"
sfaa mcp serve
~~~

SFAA exposes read-only catalog search, skill and agent retrieval, dependency resolution, context composition, resources, and prompts. The local HTTP transport is restricted to loopback; remote hosting is not enabled without authentication. See the [MCP guide](docs/mcp.md).
