# Getting Started

## Use a skill

A skill is a focused package of reusable instructions. Read its `SKILL.md` and referenced files. Automatic loading requires host support for the Agent Skills convention; otherwise use the host's documented import process.

## Use an agent

An agent definition describes a specialist role. Adapt it to the format supported by your host. Check current official documentation for supported metadata, tools, and invocation behavior.

## Compatibility

- **Format-compatible:** follows a documented format.
- **Import-tested:** successfully loaded by a named host and version.
- **Behavior-tested:** evaluated on representative tasks in that host.

A Markdown file is not automatically executable by every AI product. See [compatibility policy](compatibility.md).

## Local validation

Install Python 3.10 or newer and run:

```bash
python -m pip install -e ".[dev]"
python -m skills_for_all validate
python -m pytest
```

The validator parses frontmatter using PyYAML's safe loader. The development extra installs pytest and jsonschema for automated tests.
